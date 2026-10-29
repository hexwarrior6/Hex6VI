"""Construct coordinated proportional and monospaced geometric type masters.

Stems, bars and diagonals share named dimensions. Each weight is drawn directly
at its target thickness, rather than globally compressing or offsetting a font.
The personal wordmark remains a separate, unchanged graphic.
"""
from pathlib import Path
import json
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union

ROOT=Path(__file__).resolve().parents[1]
RULES=json.loads((ROOT/'assets/fonts/design-rules.json').read_text())
STYLES=RULES['weights']
SANS_WIDTHS=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ',[690,630,620,640,620,600,640,630,170,470,640,580,750,650,650,620,670,650,620,650,640,690,830,650,630,620]))
SANS_WIDTHS.update(dict(zip('abcdefghijklmnopqrstuvwxyz',[530,530,510,530,530,390,530,530,130,260,520,270,680,530,530,530,530,400,510,390,530,560,700,550,530,520])))
MONO_WIDTHS={c:560 for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'}
MONO_WIDTHS.update({c:520 for c in 'abcdefghijklmnopqrstuvwxyz'})
MONO_WIDTHS.update(dict.fromkeys('AMVW',610));MONO_WIDTHS.update({'m':600,'w':610,'i':300,'l':320,'j':320,'r':420,'t':430,'f':430,'I':430,'J':500,'x':530})


def poly(points):return Polygon(points).buffer(0)
def rect(x,y,w,h):return box(x,y,x+w,y+h)
def cutbox(x,y,w,h,c):
    c=min(c,w/3,h/3)
    return poly([(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+h-c),(x+w-c,y+h),(x+c,y+h),(x,y+h-c),(x,y+c)])
def join(*shapes):return unary_union(shapes).buffer(0)


class Design:
    def __init__(self,mono,style):
        self.mono=mono;self.v=style['vertical'];self.h=style['horizontal'];self.d=style['diagonal'];self.dense=style['denseDiagonal']
        self.widths=MONO_WIDTHS if mono else SANS_WIDTHS
        self.glyphs={}

    def stroke(self,points,t=None):
        return LineString(points).buffer((t or self.d)/2,cap_style='flat',join_style='mitre',mitre_limit=2)

    def frame(self,w,top=0,bottom=700):
        v,h=self.v,self.h;height=bottom-top
        outer=cutbox(0,top,w,height,65)
        inner=cutbox(v,top+h,w-2*v,height-2*h,25)
        return outer.difference(inner)

    def cshape(self,w,top=0,bottom=700):
        return self.frame(w,top,bottom).difference(rect(w-self.v-2,top+self.h+10,self.v+20,bottom-top-2*self.h-20))

    def bar(self,w,y):
        return poly([(0,y),(w,y),(w-30,y+self.h),(0,y+self.h)])

    def put(self,c,shape,w):
        # Trim skeleton joins to deliberate flat terminals and declared bounds.
        shape=shape.intersection(box(0,-120,w,930)).simplify(.15,preserve_topology=True)
        self.glyphs[c]={'width':w,'contours':self.rings(shape),'source':'metric-constructed'}

    @staticmethod
    def rings(shape):
        if shape.is_empty:return []
        pieces=[shape] if shape.geom_type=='Polygon' else list(shape.geoms)
        rings=[]
        for p in pieces:
            if p.geom_type!='Polygon':continue
            for points,hole in [(p.exterior.coords,False)]+[(r.coords,True) for r in p.interiors]:
                pts=[[round(x,3),round(y,3)] for x,y in list(points)[:-1]]
                area=sum(x*y2-x2*y for (x,y),(x2,y2) in zip(pts,pts[1:]+pts[:1]))
                if (area<0)!=hole:pts.reverse()
                rings.append(pts)
        return rings

    def alphabet(self):
        v,h,d,dd=self.v,self.h,self.d,self.dense
        y=160
        for c,w in self.widths.items():
            if not c.isupper():continue
            stem=rect(0,0,v,700);right=rect(w-v,0,v,700)
            if c=='A':
                s=join(self.stroke([(d/2,700),(w/2-25,0),(w/2+25,0),(w-d/2,700)],d),rect(w*.18,430,w*.64,h)).intersection(box(0,0,w,700))
            elif c=='B':
                outer=poly([(0,0),(w-65,0),(w,65),(w,300),(w-40,350),(w,400),(w,635),(w-65,700),(0,700)])
                s=outer.difference(join(rect(v,h,w-2*v,350-h*1.5),rect(v,350+h/2,w-2*v,350-h*1.5)))
            elif c=='C':s=self.cshape(w)
            elif c=='D':
                s=poly([(0,0),(w-70,0),(w,70),(w,630),(w-70,700),(0,700)]).difference(rect(v,h,w-2*v,700-2*h))
            elif c=='E':s=join(stem,self.bar(w,0),self.bar(w*.80,350-h/2),self.bar(w,700-h))
            elif c=='F':s=join(stem,self.bar(w,0),self.bar(w*.80,350-h/2))
            elif c=='G':s=join(self.cshape(w),rect(w-v,350,v,350-h/2),rect(w*.48,350,w*.52,h))
            elif c=='H':s=join(stem,right,rect(0,350-h/2,w,h))
            elif c=='I':
                s=join(rect((w-v)/2,0,v,700),rect(0,0,w,h),rect(0,700-h,w,h)) if self.mono else rect(0,0,w,700)
            elif c=='J':s=join(rect(w-v,0,v,700-65),rect(v,700-h,w-v,h),poly([(0,700-h-60),(v,700-h-60),(v,700),(65,700),(0,635)]))
            elif c=='K':s=join(stem,self.stroke([(v/2,350),(w-d/2,0)],d),self.stroke([(v/2,350),(w-d/2,700)],d))
            elif c=='L':s=join(stem,self.bar(w,700-h))
            elif c=='M':s=join(stem,right,self.stroke([(v/2,0),(w/2,430),(w-v/2,0)],dd))
            elif c=='N':s=join(stem,right,self.stroke([(v/2,0),(w-v/2,700)],d))
            elif c=='O':s=self.frame(w)
            elif c in 'PR':
                bowl=cutbox(0,0,w,415,60).difference(rect(v,h,w-2*v,415-2*h))
                s=join(stem,bowl)
                if c=='R':s=join(s,self.stroke([(w*.48,350),(w-d/2,700)],d))
            elif c=='Q':s=join(self.frame(w),self.stroke([(w*.5,480),(w-d/2,770)],d))
            elif c=='S':s=self.sshape(w,0,700)
            elif c=='T':s=join(self.bar(w,0),rect((w-v)/2,0,v,700))
            elif c=='U':s=join(stem,right,cutbox(0,700-h,w,h,0)).intersection(cutbox(0,-65,w,765,65))
            elif c=='V':s=self.stroke([(d/2,0),(w/2,700),(w-d/2,0)],d)
            elif c=='W':s=self.stroke([(dd/2,0),(w*.25,700),(w*.5,170),(w*.75,700),(w-dd/2,0)],dd)
            elif c=='X':s=join(self.stroke([(d/2,0),(w-d/2,700)],d),self.stroke([(w-d/2,0),(d/2,700)],d))
            elif c=='Y':s=join(self.stroke([(d/2,0),(w/2,350),(w-d/2,0)],d),rect((w-v)/2,340,v,360))
            elif c=='Z':s=join(rect(0,0,w,h),rect(0,700-h,w,h),self.stroke([(w-d/2,h/2),(d/2,700-h/2)],d))
            self.put(c,s.intersection(box(0,0,w,800 if c=='Q' else 700)),w)

        for c,w in self.widths.items():
            if not c.islower():continue
            stem=rect(0,0,v,700);lower=rect(0,y,v,700-y)
            if c=='a':s=join(self.frame(w,y,700),rect(w-v,y-15,v,715-y))
            elif c=='b':s=join(stem,self.frame(w,y,700))
            elif c=='c':s=self.cshape(w,y,700)
            elif c=='d':s=join(self.frame(w,y,700),rect(w-v,0,v,700))
            elif c=='e':
                # Open lower bowl and a full-width crossbar; no tiny counter.
                s=join(self.frame(w,y,700).difference(rect(w-v-2,430,self.v+20,700-y-2*h-10)),rect(0,365,w,h))
            elif c=='f':s=join(rect(w*.30,70,v,630),rect(w*.30,y,w*.70,h),rect(0,y,w,h),rect(w*.30,0,w*.70,h))
            elif c=='g':s=join(self.frame(w,y,700),rect(w-v,y,v,900-y),rect(0,900-h,w,h))
            elif c=='h':s=join(stem,rect(v,y,w-v,h),rect(w-v,y,v,700-y))
            elif c=='i':s=join(rect((w-v)/2,y,v,700-y),rect((w-v)/2,0,v,h),rect(0,700-h,w,h))
            elif c=='j':s=join(rect(w-v,y,v,900-y),rect(w-v,0,v,h),rect(0,900-h,w,h))
            elif c=='k':s=join(stem,self.stroke([(v/2,430),(w-d/2,y)],d),self.stroke([(v/2,430),(w-d/2,700)],d))
            elif c=='l':s=join(stem,rect(0,700-h,w,h))
            elif c=='m':
                s=join(rect(0,y,v,700-y),rect((w-v)/2,y,v,700-y),rect(w-v,y,v,700-y),rect(0,y,w,h))
            elif c=='n':s=join(lower,rect(0,y,w,h),rect(w-v,y,v,700-y))
            elif c=='o':s=self.frame(w,y,700)
            elif c=='p':s=join(self.frame(w,y,700),rect(0,y,v,900-y))
            elif c=='q':s=join(self.frame(w,y,700),rect(w-v,y,v,900-y))
            elif c=='r':s=join(lower,rect(0,y,w,h))
            elif c=='s':s=self.sshape(w,y,700)
            elif c=='t':s=join(rect(w*.24,50,v,650),rect(0,y,w,h),rect(w*.24,700-h,w*.76,h))
            elif c=='u':s=join(lower,rect(w-v,y,v,700-y),rect(0,700-h,w,h))
            elif c=='v':s=self.stroke([(d/2,y),(w/2,700),(w-d/2,y)],d)
            elif c=='w':s=self.stroke([(dd/2,y),(w*.25,700),(w*.5,y+100),(w*.75,700),(w-dd/2,y)],dd)
            elif c=='x':s=join(self.stroke([(d/2,y),(w-d/2,700)],d),self.stroke([(w-d/2,y),(d/2,700)],d))
            elif c=='y':
                meeting=(w-d/2)+(w*.24-(w-d/2))*((570-y)/(900-y))
                s=join(self.stroke([(w-d/2,y),(w*.24,900)],d),self.stroke([(d/2,y),(meeting,570)],d))
            elif c=='z':s=join(rect(0,y,w,h),rect(0,700-h,w,h),self.stroke([(w-d/2,y+h/2),(d/2,700-h/2)],d))
            self.put(c,s.intersection(box(0,0,w,900 if c in 'gjpqy' else 700)),w)

    def sshape(self,w,top,bottom):
        h,v=self.h,self.v;mid=(top+bottom)/2
        # Horizontal bars are optically lighter than stems; internal channels
        # remain open even at ExtraBold instead of disappearing after offsets.
        h=min(h,(bottom-top)*.265)
        return poly([(60,top),(w,top),(w-30,top+h),(v,top+h),(v,mid-h/2),(w-60,mid-h/2),(w,mid+10),(w,bottom-60),(w-60,bottom),(0,bottom),(30,bottom-h),(w-v,bottom-h),(w-v,mid+h/2),(60,mid+h/2),(0,mid-10),(0,top+60)])

    def numbers(self):
        v,h,d=self.v,self.h,self.d
        w=560 if self.mono else 580
        self.put('0',join(self.frame(w),rect(w/2-24,330,48,48)) if self.mono else self.frame(w),w)
        self.put('1',join(rect(w*.48-v/2,0,v,700),rect(25,700-h,w-50,h),self.stroke([(w*.14,140),(w*.48,0)],h)),w)
        self.put('2',poly([(0,0),(w-60,0),(w,60),(w,350),(w-60,410),(v,410),(v,700-h),(w,700-h),(w,700),(0,700),(0,350),(w-v,350-h),(w-v,h),(0,h)]),w)
        self.put('3',join(rect(0,0,w,h),rect(0,700-h,w,h),rect(w-v,0,v,700),rect(w*.25,350-h/2,w*.75,h)),w)
        self.put('4',join(rect(w-v-60,0,v,700),rect(0,440,w,h),self.stroke([(v/2,480),(w-v-60,0)],d)),w)
        self.put('5',poly([(0,0),(w,0),(w-30,h),(v,h),(v,350-h/2),(w-60,350-h/2),(w,350+20),(w,640),(w-60,700),(0,700),(0,700-h),(w-v,700-h),(w-v,350+h/2),(0,350+h/2)]),w)
        self.put('6',join(self.frame(w,300,700),rect(0,60,v,640),rect(60,0,w-60,h),self.stroke([(v/2,100),(100,h/2)],h)),w)
        self.put('7',join(rect(0,0,w,h),self.stroke([(w-d/2,h/2),(w*.25,700)],d)),w)
        outer=self.frame(w)
        self.put('8',join(outer,rect(0,350-h/2,w,h)),w)
        self.put('9',join(self.frame(w,0,400),rect(w-v,0,v,640),rect(0,700-h,w-60,h),self.stroke([(w-v/2,600),(w-100,700-h/2)],h)),w)

    def symbols(self):
        p=max(50,self.v*.60);w=560
        for c in '-–—':self.put(c,rect(0,330,w,p),w)
        self.put('_',rect(0,760,600,p),600)
        self.put('+',join(rect(0,330,w,p),rect((w-p)/2,100,p,530)),w)
        self.put('=',join(rect(0,230,w,p),rect(0,430,w,p)),w)
        self.put('/',self.stroke([(30,760),(530,-40)],p),560)
        self.put('\\',self.stroke([(30,-40),(530,760)],p),560)
        self.put('#',join(self.stroke([(170,0),(90,700)],p),self.stroke([(450,0),(370,700)],p),rect(0,210,w,p),rect(0,430,w,p)),w)
        self.put('%',join(cutbox(0,0,180,210,30).difference(rect(p*.6,p*.6,180-p*1.2,210-p*1.2)),cutbox(380,490,180,210,30).difference(rect(380+p*.6,490+p*.6,180-p*1.2,210-p*1.2)),self.stroke([(40,700),(520,0)],p)),w)
        self.put('$',join(self.sshape(w,0,700),rect(w/2-p/3,-60,p*2/3,820)),w)
        outer=cutbox(0,0,600,700,65).difference(cutbox(p, p,600-2*p,700-2*p,30))
        inner=cutbox(195,230,240,270,30).difference(rect(195+p,230+p,240-2*p,270-2*p))
        self.put('@',join(outer,inner,rect(435-p,230,p,350),rect(435-p,580-p,165,p)),600)
        self.put('&',join(cutbox(0,0,370,340,60).difference(rect(p,p,370-2*p,340-2*p)),cutbox(0,300,520,400,60).difference(rect(p,300+p,520-2*p,400-2*p)),self.stroke([(120,200),(540,700)],p)),600)


original=json.loads((ROOT/'assets/fonts/hex6-sans/outlines.json').read_text())
for mono in [False,True]:
    directory=ROOT/'assets/fonts'/('hex6-mono' if mono else 'hex6-sans')
    masters={}
    for style in STYLES:
        design=Design(mono,style);design.alphabet();design.numbers();design.symbols()
        # Preserve the supplied symbol repertoire. Its smaller optical weight
        # is independent of the alphabet stems; mono placement is handled later.
        for c,g in original['glyphs'].items():
            if c not in design.glyphs:design.glyphs[c]=g
        masters[style['style']]=design.glyphs
    regular=masters['Regular']
    data={'family':'Hex6 Mono' if mono else 'Hex6 Sans','version':'0.1.0' if mono else '1.2.0','reference':'assets/reference/hex6-sans-sketch.png','unitsPerEm':1000,'capHeight':700,'xHeight':540,'spacing':'monospaced' if mono else 'proportional','advance':720 if mono else None,'designRules':'assets/fonts/design-rules.json','glyphs':regular,'masters':masters,'construction':'Metric-driven original skeletons. True perpendicular diagonal strokes; widths are redrawn per profile, not compressed after drawing.'}
    directory.mkdir(parents=True,exist_ok=True)
    (directory/'outlines.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print(f'Designed {data["family"]}: five coordinated masters, {len(regular)} characters each')
