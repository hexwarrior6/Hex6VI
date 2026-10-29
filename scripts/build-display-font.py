"""Compile Hex6 Sans from normalized contours traced from the user's sketch.

The fixed brand wordmark remains independent. Regular follows the glyph sheet;
other weights are optical outline expansions/contractions of that same master.
"""
from pathlib import Path
import json
import math
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection
from shapely.ops import unary_union
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/fonts/hex6-sans'
source=json.loads((OUT/'outlines.json').read_text())
WEIGHTS=[('Light',300,-45),('Regular',400,0),('Medium',500,10),('Bold',700,20),('ExtraBold',800,30)]


def signed_area(points):
    return sum(x*y2-x2*y for (x,y),(x2,y2) in zip(points,points[1:]+points[:1]))/2


def parts(geometry):
    if isinstance(geometry,Polygon):return [geometry]
    if isinstance(geometry,(MultiPolygon,GeometryCollection)):
        return [p for g in geometry.geoms for p in parts(g)]
    return []


def geometry(rings):
    outside=[Polygon(r).buffer(0) for r in rings if signed_area(r)>0]
    inside=[Polygon(r).buffer(0) for r in rings if signed_area(r)<0]
    result=unary_union(outside)
    if inside:result=result.difference(unary_union(inside))
    return result


def weighted(base,delta):
    if base.is_empty:return base,0
    if delta<0:
        shortest=min(min(p.bounds[2]-p.bounds[0],p.bounds[3]-p.bounds[1]) for p in parts(base))
        delta=max(delta,-max(0,(shortest-40)/2))
    original_holes=sum(len(p.interiors) for p in parts(base))
    for _ in range(12):
        result=base.buffer(delta,quad_segs=3,join_style='round') if delta else base
        holes=sum(len(p.interiors) for p in parts(result))
        if not result.is_empty and (delta<=0 or holes>=original_holes):return result,delta
        delta*=.75
    raise ValueError('Could not preserve glyph structure')


def append_ring(pen,coords,left,hole=False):
    points=[tuple(p) for p in list(coords)[:-1]]
    if (signed_area(points)<0)!=hole:points.reverse()
    before=[];after=[]
    for i,(x,y) in enumerate(points):
        px,py=points[i-1];nx,ny=points[(i+1)%len(points)]
        prev=math.hypot(px-x,py-y);next_=math.hypot(nx-x,ny-y)
        radius=min(12,prev*.25,next_*.25)
        before.append((x+(px-x)*radius/prev,y+(py-y)*radius/prev))
        after.append((x+(nx-x)*radius/next_,y+(ny-y)*radius/next_))
    def convert(p):return (p[0]+left,700-p[1])
    pen.moveTo(convert(before[0]))
    for i,point in enumerate(points):
        if i:pen.lineTo(convert(before[i]))
        pen.qCurveTo(convert(point),convert(after[i]))
    pen.closePath()


characters=source['glyphs']
names={c:f'uni{ord(c):04X}' for c in characters}
pairs={'AV':-65,'AW':-40,'AY':-60,'AT':-35,'FA':-30,'LT':-40,'PA':-30,'Ta':-35,'Te':-35,'To':-35,'Tr':-25,'VA':-60,'Va':-40,'Vo':-40,'WA':-35,'Wa':-25,'YA':-60,'Ya':-45,'Ye':-45,'Yo':-45,'Ex':-15,'pl':-10,'lo':-10,'or':-10,'re':-10,'Cr':-15,'Co':-10,'Bu':-10,'Yo':-45,'Ne':-15,'xt':-10,'Th':-15}
base_geometry={c:geometry(g['contours']) for c,g in characters.items()}
files=[]
for style,weight,delta in WEIGHTS:
    fb=FontBuilder(1000,isTTF=True)
    fb.setupGlyphOrder(['.notdef']+[names[c] for c in characters])
    fb.setupCharacterMap({ord(c):names[c] for c in characters})
    outlines={};metrics={}
    for char,definition in characters.items():
        pen=TTGlyphPen(None)
        shape,effective_delta=weighted(base_geometry[char],delta)
        left=35+effective_delta
        for p in parts(shape):
            append_ring(pen,p.exterior.coords,left)
            for hole in p.interiors:append_ring(pen,hole.coords,left,True)
        glyph=pen.glyph()
        if glyph.numberOfContours:
            glyph.recalcBounds(None);lsb=glyph.xMin
        else:lsb=0
        advance=round(definition['width']+70+2*effective_delta) if char not in [' ','\u00a0'] else 270
        outlines[names[char]]=glyph;metrics[names[char]]=(advance,lsb)
    pen=TTGlyphPen(None)
    append_ring(pen,[(0,0),(600,0),(600,700),(0,700),(0,0)],35)
    append_ring(pen,[(80,80),(520,80),(520,620),(80,620),(80,80)],35,True)
    outlines['.notdef']=pen.glyph();metrics['.notdef']=(670,35)
    fb.setupGlyf(outlines)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=950,descent=-300,lineGap=0)
    fb.setupNameTable({'familyName':'Hex6 Sans','styleName':style,'uniqueFontIdentifier':f'Hex6Sans-{style}-1.0.0','fullName':f'Hex6 Sans {style}','psName':f'Hex6Sans-{style}','version':'Version 1.000','copyright':'Custom typeface reconstructed for the Hex6 personal visual system.','description':'Based on the user-supplied Hex6 Sans glyph sketch. Traced contours with normalized proportions and spacing; derived optical weight variants.'})
    fb.font['name'].setName('Hex6 Sans',16,3,1,0x409)
    fb.font['name'].setName(style,17,3,1,0x409)
    fb.setupOS2(sTypoAscender=950,sTypoDescender=-300,sTypoLineGap=0,usWinAscent=950,usWinDescent=300,sxHeight=500,sCapHeight=700,usWeightClass=weight,fsType=0,fsSelection=0x20 if weight>=700 else (0x40 if weight==400 else 0))
    fb.setupPost();fb.setupMaxp()
    font=fb.font;font['head'].macStyle=1 if weight>=700 else 0
    font['head'].created=font['head'].modified=3876076800
    rules='\n'.join(f'pos {names[a]} {names[b]} {amount};' for (a,b),amount in pairs.items())
    addOpenTypeFeaturesFromString(font,'languagesystem DFLT dflt; feature kern {\n'+rules+'\n} kern;')
    ttf=OUT/f'Hex6Sans-{style}.ttf';woff=OUT/f'Hex6Sans-{style}.woff2'
    font.recalcTimestamp=False;font.save(ttf)
    font.flavor='woff2';font.save(woff)
    files.extend([ttf.name,woff.name])
    check=TTFont(ttf)
    assert all(c in check.getBestCmap() for c in range(32,127))
    print(f'{style}: {len(characters)} characters → {ttf.name}')
manifest={'family':'Hex6 Sans','version':'1.0.0','status':'sketch-based-typeface-prototype','reference':source['reference'],'outlines':'assets/fonts/hex6-sans/outlines.json','characters':''.join(characters),'characterCount':len(characters),'tracedCharacterCount':sum(g['source']=='sketch-grid' for g in characters.values()),'capHeight':700,'xHeight':500,'unitsPerEm':1000,'weights':[{'style':s,'weight':w,'offsetUnits':d} for s,w,d in WEIGHTS],'kerningPairs':pairs,'files':files,'source':'scripts/build-display-font.py','notes':'Regular is reconstructed from the supplied glyph grid, not the former Explorer Display design. Other weights derive from its outlines with counter-preserving corrections. The raster sketch is a reference, not an original vector master; supplementary symbols are explicitly constructed.'}
(OUT/'specimen.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
