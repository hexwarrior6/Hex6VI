"""Trace the user's supplied glyph sheet into editable, normalized contours.

This reads the original sketch without modifying it. Glyph rows are explicitly
mapped to characters; no OCR or outlines from another typeface are used.
"""
from pathlib import Path
import json
import math
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'assets/reference/hex6-sans-sketch.png'
OUT=ROOT/'assets/fonts/hex6-sans/outlines.json'
image=Image.open(SOURCE).convert('L')
pixels=image.load()


def area(points):
    return sum(x*y2-x2*y for (x,y),(x2,y2) in zip(points,points[1:]+points[:1]))/2


def distance(point,a,b):
    x,y=point;ax,ay=a;bx,by=b
    if a==b:return math.hypot(x-ax,y-ay)
    t=max(0,min(1,((x-ax)*(bx-ax)+(y-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)))
    return math.hypot(x-ax-t*(bx-ax),y-ay-t*(by-ay))


def rdp(points,epsilon=1.05):
    if len(points)<3:return points
    values=[distance(p,points[0],points[-1]) for p in points[1:-1]]
    furthest=max(values,default=0)
    if furthest<=epsilon:return [points[0],points[-1]]
    index=values.index(furthest)+1
    return rdp(points[:index+1],epsilon)[:-1]+rdp(points[index:],epsilon)


def simplify_closed(points):
    # Split the closed polygon at distant vertices before RDP simplification.
    start=min(range(len(points)),key=lambda i:(points[i][1],points[i][0]))
    points=points[start:]+points[:start]
    other=max(range(len(points)),key=lambda i:(points[i][0]-points[0][0])**2+(points[i][1]-points[0][1])**2)
    simplified=rdp(points[:other+1])[:-1]+rdp(points[other:]+points[:1])[:-1]
    # Remove one-pixel raster wobble on intended straight edges, while keeping
    # genuinely oblique strokes such as the H crossbar at their drawn angle.
    count=len(simplified);equations=[];targets=[]
    for i,(x,y) in enumerate(simplified):
        for axis,value in [(0,x),(1,y)]:
            row=np.zeros(count*2);row[i*2+axis]=1
            equations.append(row);targets.append(value)
    for i,(x,y) in enumerate(simplified):
        j=(i+1)%count;nx,ny=simplified[j];dx,dy=nx-x,ny-y
        row=np.zeros(count*2);weight=100
        if abs(dy)<=1.25 and abs(dx)>3:
            row[i*2+1]=weight;row[j*2+1]=-weight
        elif abs(dx)<=1.25 and abs(dy)>3:
            row[i*2]=weight;row[j*2]=-weight
        elif abs(abs(dx)-abs(dy))<=.75 and math.hypot(dx,dy)>3:
            sign=1 if dx*dy>0 else -1
            row[i*2]=weight;row[j*2]=-weight
            row[i*2+1]=-sign*weight;row[j*2+1]=sign*weight
        else:continue
        equations.append(row);targets.append(0)
    result=np.linalg.lstsq(np.array(equations),np.array(targets),rcond=None)[0]
    return [(round(result[i*2],4),round(result[i*2+1],4)) for i in range(count)]


def contours(mask):
    edges={}
    def edge(a,b):edges.setdefault(a,[]).append(b)
    for x,y in mask:
        if (x,y-1) not in mask:edge((x,y),(x+1,y))
        if (x+1,y) not in mask:edge((x+1,y),(x+1,y+1))
        if (x,y+1) not in mask:edge((x+1,y+1),(x,y+1))
        if (x-1,y) not in mask:edge((x,y+1),(x,y))
    rings=[]
    directions={(1,0):0,(0,1):1,(-1,0):2,(0,-1):3}
    priority={1:3,0:2,3:1,2:0}
    while edges:
        start=min(edges);point=start;ring=[];previous=None
        while True:
            ring.append(point);options=edges[point]
            if previous is None:next_point=options[0]
            else:
                direction=directions[(point[0]-previous[0],point[1]-previous[1])]
                next_point=max(options,key=lambda q:priority[(directions[(q[0]-point[0],q[1]-point[1])]-direction)%4])
            options.remove(next_point)
            if not options:del edges[point]
            previous,point=point,next_point
            if point==start:break
        if abs(area(ring))>=2:
            reduced=simplify_closed(ring)
            if len(reduced)>=3:rings.append(reduced)
    return rings


def segments(bounds):
    x0,y0,x1,y1=bounds
    occupied=[any(pixels[x,y]<110 for y in range(y0,y1)) for x in range(x0,x1)]
    result=[];start=None
    for i,occupied in enumerate(occupied+[False]):
        if occupied and start is None:start=i+x0
        if not occupied and start is not None:
            result.append((start,i+x0));start=None
    return result


rows=[
    ('ABCDEFGHIJKLM',(45,301,745,344),'cap',None),
    ('NOPQRSTUVWXYZ',(45,352,745,394),'cap',None),
    ('abcdefghijklm',(855,303,1490,355),'lower',341),
    ('nopqrstuvwxyz',(855,360,1490,405),'lower',389),
    ('0123456789',(45,460,560,503),'digit',495),
    ('!?.,:;-_()[]{}/\\@#%&+=<>',(650,460,1490,505),'symbol',492),
]
glyphs={}
for characters,bounds,kind,baseline in rows:
    runs=segments(bounds)
    assert len(runs)==len(characters),(characters,len(runs))
    _,y0,_,y1=bounds
    for char,(x0,x1) in zip(characters,runs):
        mask={(x-x0,y) for x in range(x0,x1) for y in range(y0,y1) if pixels[x,y]<110}
        top=min(y for x,y in mask);bottom=max(y for x,y in mask)+1
        if kind=='cap':
            # Retain the Q tail; other caps share an optically aligned baseline.
            base=bottom-4 if char=='Q' else bottom
            scale=700/(base-top)
        elif kind=='lower':
            base=baseline;scale=500/(24 if baseline==341 else 22)
        elif kind=='digit':
            base=baseline;scale=700/29
        else:
            base=baseline;scale=700/23
        traced=contours(mask)
        normalized=[[[round(x*scale,3),round(700+(y-base)*scale,3)] for x,y in ring] for ring in traced]
        glyphs[char]={'width':round((x1-x0)*scale,3),'contours':normalized,'sourceBox':[x0,top,x1,bottom],'source':'sketch-grid'}


def polygon(points):return [[float(x),float(y)] for x,y in points]
def box(x,y,w,h):return polygon([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def add(char,width,*rings):glyphs[char]={'width':width,'contours':list(rings),'source':'supplementary-construction'}

# The sketch labels its symbols as partial; complete printable ASCII explicitly.
add(' ',270)
add('"',210,box(0,30,65,210),box(145,30,65,210))
add("'",65,box(0,30,65,210))
add('`',180,polygon([(0,20),(80,20),(180,180),(110,180)]))
add('|',65,box(0,-45,65,795))
add('^',450,polygon([(0,240),(225,20),(450,240),(390,295),(225,135),(60,295)]))
add('~',530,polygon([(0,340),(100,240),(210,240),(350,345),(395,345),(470,270),(530,330),(425,435),(320,435),(185,330),(140,330),(60,410)]))
add('*',420,box(175,30,70,430),polygon([(5,150),(40,90),(415,315),(380,375)]),polygon([(5,315),(380,90),(415,150),(40,375)]))
add('$',glyphs['S']['width'],*glyphs['S']['contours'],box(glyphs['S']['width']/2-35,-60,70,820))
extras={'\u00a0':' ','–':'-','—':'-','‘':"'",'’':"'",'“':'"','”':'"','·':'.','•':'.'}
for char,base in extras.items():
    glyphs[char]=json.loads(json.dumps(glyphs[base]))
    glyphs[char]['source']='supplementary-construction'
    if char in ['–','—']:
        width=600 if char=='–' else 900
        glyphs[char].update(width=width,contours=[box(0,350,width,65)])
    if char in ['·','•']:glyphs[char].update(width=90,contours=[box(0,330,90,90)])

ordered={c:glyphs[c] for c in map(chr,range(32,127))}
ordered.update({c:glyphs[c] for c in extras})
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps({'family':'Hex6 Sans','version':'1.0.0','reference':'assets/reference/hex6-sans-sketch.png','capHeight':700,'xHeight':500,'unitsPerEm':1000,'tracing':'Explicit row mapping, luminance threshold 110, closed-contour simplification 1.05 source pixels, straight-edge regularization. Glyph heights and baselines normalized for typesetting.','glyphs':ordered},ensure_ascii=False,indent=2)+'\n')
print(f'Traced {sum(g["source"]=="sketch-grid" for g in ordered.values())} sketch glyphs; {len(ordered)} total characters → {OUT}')
