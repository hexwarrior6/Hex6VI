"""Construct all 40 non-alphanumeric symbols in five native weights.

English alphabet and digit masters are deliberately untouched. Matching pairs
share one reflected design; the compiler also mirrors the final rounded glyph.
"""
from pathlib import Path
import json,string
from shapely.geometry import LineString,box,Polygon
from shapely.geometry.polygon import orient
from shapely.affinity import scale
from shapely.ops import unary_union
ROOT=Path(__file__).resolve().parents[1];p=ROOT/'assets/fonts/hex6-sans/outlines.json';d=json.loads(p.read_text())
if d['version']=='1.1.5':raise SystemExit('Symbol masters already built.')
assert d['version']=='1.1.4'
SYMBOLS=string.punctuation+'–—‘’“”·•'
PAIRS=[['(',')'],['[',']'],['{','}'],['<','>'],['/','\\'],['‘','’'],['“','”']]
weights=[('Light',65,56,72),('Regular',120,100,110),('Medium',132,110,118),('Bold',145,120,128),('ExtraBold',160,132,140)]
def rings(s):
    result=[]
    for g in [s] if s.geom_type=='Polygon' else s.geoms:
        if g.geom_type!='Polygon':continue
        g=orient(g,1)
        result.append([[round(x,3),round(y,3)] for x,y in list(g.exterior.coords)[:-1]])
        for r in g.interiors:result.append([[round(x,3),round(y,3)] for x,y in list(r.coords)[:-1]])
    return result
def cut(x,y,w,h,c):return Polygon([(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+h-c),(x+w-c,y+h),(x+c,y+h),(x,y+h-c),(x,y+c)])
masters={}
for style,t,h,dot in weights:
    glyphs={}
    def stroke(points,width=None):return LineString(points).buffer((width or t)/2,cap_style='flat',join_style='mitre',mitre_limit=2)
    def put(c,s):
        s=s.simplify(.05,preserve_topology=True)
        glyphs[c]={'width':round(s.bounds[2]-s.bounds[0],3),'contours':rings(s),'source':'native-symbol-construction'}
    def mirror(a,b):put(b,scale(shape[a],xfact=-1,yfact=1,origin=(0,0)))
    shape={}
    def record(c,s):shape[c]=s;put(c,s)
    clip=box(-200,-50,1200,750)
    record('(',stroke([(230,-50),(120,40),(60,160),(60,540),(120,660),(230,750)]).intersection(clip))
    record('[',stroke([(230,-50+t/2),(60,-50+t/2),(60,750-t/2),(230,750-t/2)]))
    record('{',stroke([(260,-50+t/2),(160,-50+t/2),(110,80),(110,240),(30,350),(110,460),(110,620),(160,750-t/2),(260,750-t/2)]))
    record('<',stroke([(360,130),(70,350),(360,570)],h))
    record('/',stroke([(45,750),(415,-50)]).intersection(clip))
    put('|',box(0,-50,t,750))
    put('!',unary_union([box(0,0,t,470),box((t-dot)/2,590,(t+dot)/2,590+dot)]))
    put('.',box(0,700-dot,dot,700))
    comma=unary_union([box(0,700-dot,dot,700),stroke([(dot*.62,670),(dot*.12,770)],max(42,t*.58))])
    put(',',comma)
    put(':',unary_union([box(0,230,dot,230+dot),box(0,700-dot,dot,700)]))
    put(';',unary_union([comma,box(0,230,dot,230+dot)]))
    put('?',unary_union([stroke([(20,130),(90,60),(350,60),(420,130),(420,240),(220,370),(220,470)]),box(220-dot/2,700-dot,220+dot/2,700)]))
    put('+',unary_union([box(0,350-h/2,500,350+h/2),box(250-t/2,100,250+t/2,600)]))
    put('=',unary_union([box(0,230,500,230+h),box(0,430,500,430+h)]))
    for c,w,y in [('-',420,350),('–',650,350),('—',900,350),('_',560,790)]:put(c,box(0,y-h/2,w,y+h/2))
    put('#',unary_union([stroke([(170,0),(70,700)]),stroke([(480,0),(380,700)]),box(0,230-h/2,550,230+h/2),box(0,470-h/2,550,470+h/2)]))
    put('*',unary_union([stroke([(230,80),(230,520)],t*.70),stroke([(40,190),(420,410)],t*.70),stroke([(40,410),(420,190)],t*.70)]))
    put('^',stroke([(35,340),(230,120),(425,340)],h))
    put('~',stroke([(20,410),(150,320),(370,420),(500,330)],h))
    mark=stroke([(55,0),(15,185)],max(45,t*.75))
    put("'",mark);put('"',unary_union([mark,stroke([(245,0),(205,185)],max(45,t*.75))]))
    put('`',scale(mark,xfact=-1,yfact=1,origin=(0,0)))
    quote=stroke([(120,0),(50,80),(50,180)],max(45,t*.75))
    record('‘',quote)
    record('“',unary_union([quote,stroke([(310,0),(240,80),(240,180)],max(45,t*.75))]))
    for a,b in PAIRS:mirror(a,b)
    put('·',cut(0,350-dot*.36,dot*.72,dot*.72,dot*.18))
    put('•',cut(0,350-dot*.70,dot*1.40,dot*1.40,dot*.36))
    ring_t=min(80,max(42,t*.55))
    def loop(x,y):return cut(x,y,180,210,35).difference(cut(x+ring_t,y+ring_t,180-2*ring_t,210-2*ring_t,10))
    put('%',unary_union([loop(0,0),loop(390,490),stroke([(40,700),(530,0)],h)]))
    dollar=stroke([(490,70),(120,70),(60,130),(60,280),(480,420),(480,600),(420,660),(50,660)])
    put('$',unary_union([dollar,stroke([(270,-65),(270,790)],max(45,t*.58))]))
    put('@',stroke([(555,570),(495,630),(115,630),(55,570),(55,85),(115,25),(495,25),(555,85),(555,400),(500,455),(270,455),(210,395),(210,235),(270,175),(405,175),(460,230),(460,455)]))
    put('&',stroke([(540,620),(170,120),(220,45),(350,45),(400,95),(400,180),(70,440),(70,560),(130,620),(350,620),(540,380)]))
    assert set(glyphs)==set(SYMBOLS),(style,set(SYMBOLS)-set(glyphs))
    masters[style]=glyphs
for c,g in masters['Regular'].items():d['glyphs'][c]=g;d['spacing'][c]=[38,38]
d['symbolMasters']=masters;d['symbolMirrorPairs']=PAIRS
d['symbolStrokeWeights']=[{'style':s,'stem':t,'bar':h,'dot':p} for s,t,h,p in weights]
d['version']='1.1.5'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('Constructed all 40 symbols in five native weights; seven mirrored pairs.')
