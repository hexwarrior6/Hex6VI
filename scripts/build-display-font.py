"""Build the original Hex6 Explorer Display prototype; no third-party outlines.

Run with Python and scripts/requirements-fonts.txt. Outputs installable TTF,
browser WOFF2, and a character/spacing manifest. The accepted wordmark remains
a separate asset: display lettering does not replace that fixed composition.
"""
from pathlib import Path
import json
import math

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/fonts/hex6-explorer'
OUT.mkdir(parents=True, exist_ok=True)


def polygon(points, hole=False):
    area = sum(x*y2-x2*y for (x,y),(x2,y2) in zip(points, points[1:]+points[:1]))
    if (area < 0) != hole:
        points = list(reversed(points))
    return 'M'+'L'.join(f'{x:g} {y:g}' for x,y in points)+'Z'


def rect(x,y,w,h,cut=0,hole=False):
    c = min(cut,w/2,h/2)
    return polygon([(x+c,y),(x+w-c,y),(x+w,y+c),(x+w,y+h-c),
                    (x+w-c,y+h),(x+c,y+h),(x,y+h-c),(x,y+c)], hole)


def stroke(x1,y1,x2,y2,width=112):
    length = math.hypot(x2-x1,y2-y1)
    nx,ny = -(y2-y1)/length*width/2,(x2-x1)/length*width/2
    return polygon([(x1+nx,y1+ny),(x2+nx,y2+ny),(x2-nx,y2-ny),(x1-nx,y1-ny)])


def bowl(x,y,w,h,thick=112,cut=75):
    return rect(x,y,w,h,cut)+rect(x+thick,y+thick,w-2*thick,h-2*thick,max(20,cut/2),True)


def scaled(path,sx,sy,dx=0,dy=0):
    return (path,(sx,0,0,sy,dx,dy))


# Design space: 700-unit cap height, 500-unit x-height, 112-unit stem.
S = 'M580 0H120L0 120V300L110 410H440V580H0V700H460L580 580V390L470 280H140V120H580Z'
C = 'M590 0H130L0 130V570L130 700H590V580H185L120 515V185L185 120H590Z'
glyphs = {}
def put(char,path,width=600): glyphs[char] = (path,width)

put('A', polygon([(0,700),(0,185),(145,0),(440,0),(585,185),(585,700),(465,700),(465,430),(120,430),(120,700)])+polygon([(120,315),(465,315),(465,225),(390,120),(195,120),(120,225)],True),585)
put('B',rect(0,0,120,700)+bowl(0,0,565,375,110,75)+bowl(0,325,600,375,110,75))
put('C',C,590)
put('D',bowl(0,0,600,700,120,125))
put('E','M0 0H590L550 120H120V285H500V405H120V580H590L550 700H0Z',590)
put('F','M0 0H590L550 120H120V300H500V420H120V700H0Z',590)
put('G',C+rect(330,330,260,115)+rect(470,330,120,370),590)
put('H',rect(0,0,120,700)+rect(470,0,120,700)+rect(0,290,590,120),590)
put('I',rect(0,0,280,110)+rect(80,0,120,700)+rect(0,590,280,110),280)
put('J','M250 0H590V560L450 700H130L0 570V455H120V520L180 580H400L470 510V120H250Z',590)
put('K',rect(0,0,120,700)+polygon([(110,360),(425,0),(590,0),(275,345),(610,700),(440,700),(110,370)]),610)
put('L','M0 0H120V580H570L530 700H0Z',570)
put('M','M0 700V0H130L345 330L560 0H690V700H570V220L345 560L120 220V700Z',690)
put('N','M0 700V0H125L470 475V0H590V700H465L120 225V700Z',590)
put('O',bowl(0,0,600,700,120,110))
put('P',rect(0,0,120,700)+bowl(0,0,590,420,118,90),590)
put('Q',bowl(0,0,600,700,120,110)+stroke(370,475,610,730,105),640)
put('R',rect(0,0,120,700)+bowl(0,0,590,420,118,90)+polygon([(300,365),(440,365),(625,700),(480,700)]),625)
put('S',S,580)
put('T','M0 0H650L610 120H385V700H265V120H0Z',650)
put('U','M0 0H120V515L185 580H415L480 515V0H600V570L470 700H130L0 570Z')
put('V',polygon([(0,0),(130,0),(310,530),(490,0),(620,0),(370,700),(250,700)]),620)
put('W',polygon([(0,0),(125,0),(235,500),(345,170),(445,170),(555,500),(665,0),(790,0),(615,700),(500,700),(395,385),(290,700),(175,700)]),790)
put('X',polygon([(0,0),(150,0),(310,235),(470,0),(620,0),(385,345),(630,700),(475,700),(310,455),(145,700),(-10,700),(235,345)]),630)
put('Y',polygon([(0,0),(140,0),(315,270),(490,0),(630,0),(375,390),(375,700),(255,700),(255,390)]),630)
put('Z','M0 0H600V110L165 580H600L560 700H0V590L435 120H0Z')

# Lowercase has true x-height, ascenders and descenders; it is not scaled capitals.
put('a',bowl(0,200,520,500,108,75)+rect(412,200,108,500),520)
put('b',rect(0,0,112,700)+bowl(0,200,530,500,112,80),530)
put('c',scaled(C,.84,5/7,0,200),496)
put('d',bowl(0,200,530,500,112,80)+rect(418,0,112,700),530)
put('e','M195 200H350C460 200 530 270 530 375V465H112V505L175 590H495L455 700H155L0 555V345L145 200ZM112 365H418V345L365 305H175L112 345Z',530)
put('f','M100 700V135L235 0H430V110H280L212 175V260H400V370H212V700Z',430)
put('g',bowl(0,200,530,500,108,75)+'M422 200H530V760L410 880H40V770H370L422 720Z',530)
put('h','M0 0H112V200H380L530 350V700H418V390L345 310H180L112 378V700H0Z',530)
put('i',rect(0,200,112,500)+rect(0,0,112,110,15),112)
put('j',rect(148,200,112,520)+'M148 700H260V760L140 880H-15V770H95L148 717Z'+rect(148,0,112,110,15),260)
put('k',rect(0,0,112,700)+polygon([(110,440),(350,200),(505,200),(280,430),(530,700),(375,700),(110,450)]),530)
put('l','M0 0H112V590H245L205 700H0Z',245)
put('m','M0 700V200H112V250L162 200H310L400 290L490 200H635L750 315V700H640V355L595 310H535L455 390V700H345V355L300 310H225L112 423V700Z',750)
put('n','M0 700V200H112V250L162 200H380L530 350V700H418V390L345 310H225L112 423V700Z',530)
put('o',bowl(0,200,530,500,112,80),530)
put('p',bowl(0,200,530,500,112,80)+rect(0,200,112,680),530)
put('q',bowl(0,200,530,500,112,80)+rect(418,200,112,680),530)
put('r','M0 700V200H112V255L168 200H390V310H225L112 425V700Z',390)
put('s',scaled(S,.88,5/7,0,200),511)
put('t','M100 65L212 0V200H415V310H212V540L262 590H415L375 700H210L100 590V310H0V200H100Z',415)
put('u','M0 200H112V510L185 590H305L418 477V200H530V700H418V650L368 700H150L0 550Z',530)
put('v',polygon([(0,200),(120,200),(260,560),(400,200),(520,200),(320,700),(200,700)]),520)
put('w',scaled(glyphs['W'][0],.85,5/7,0,200),672)
put('x',polygon([(0,200),(145,200),(270,360),(395,200),(540,200),(340,445),(550,700),(400,700),(270,530),(140,700),(-10,700),(200,445)]),550)
put('y',polygon([(0,200),(125,200),(275,535),(420,200),(545,200),(245,880),(120,880),(210,675)]),545)
put('z','M0 200H520V310L160 590H520L480 700H0V590L365 310H0Z',520)

# Digits have equal advances for chapter counters and date captions.
put('0',bowl(0,0,590,700,120,110),620)
put('1','M80 140L245 0H365V580H520V700H65V580H245V160L155 235Z',620)
put('2','M0 0H455L590 135V320L130 580H590L550 700H0V540L470 270V185L405 120H0Z',620)
put('3','M0 0H460L590 130V280L515 350L590 420V570L460 700H0V580H405L470 515V455L420 410H180V290H420L470 245V185L405 120H0Z',620)
put('4',polygon([(330,0),(470,0),(470,420),(590,420),(590,540),(470,540),(470,700),(350,700),(350,540),(0,540),(0,420)])+polygon([(145,420),(350,420),(350,170)],True),620)
put('5','M0 0H590L550 120H120V275H460L590 405V570L460 700H0V580H405L470 515V460L405 395H0Z',620)
put('6',bowl(0,290,590,410,112,80)+'M0 395V190L180 0H470L370 120H235L112 245V395Z',620)
put('7','M0 0H590V110L245 700H105L450 120H0Z',620)
put('8',bowl(0,0,590,390,112,80)+bowl(0,310,590,390,112,80),620)
put('9',bowl(0,0,590,410,112,80)+'M478 300H590V510L410 700H120L220 580H355L478 455Z',620)

# Display text follows its own consistent skeleton. The expressive H/e/x/6
# outlines in the fixed wordmark are intentionally not imported into the font.

put(' ', '',260)
put('.',rect(0,580,120,120,20),120)
put(',',rect(0,580,120,120,15)+polygon([(55,700),(120,700),(30,850),(-15,850)]),120)
put(':',rect(0,225,112,112,15)+rect(0,545,112,112,15),112)
put(';',rect(0,225,112,112,15)+rect(0,545,112,112,15)+polygon([(55,657),(112,657),(22,810),(-20,810)]),112)
put('!',rect(0,0,120,480)+rect(0,580,120,120,15),120)
put('?','M0 0H370L500 130V265L300 435V480H180V375L380 205V180L320 120H0Z'+rect(180,580,120,120,15),500)
put('-',rect(0,315,350,95),350)
put('_',rect(0,700,600,95),600)
put('+',rect(0,300,500,110)+rect(195,105,110,500),500)
put('=',rect(0,225,500,100)+rect(0,425,500,100),500)
put('/',polygon([(0,740),(110,740),(490,-40),(380,-40)]),490)
put('\\',polygon([(0,-40),(110,-40),(490,740),(380,740)]),490)
put('|',rect(0,-40,100,800),100)
put('(', 'M260 -40H360L160 160V540L360 740H260L40 550V150Z',360)
put(')', 'M40 -40H140L360 150V550L140 740H40L240 540V160Z',360)
put('[','M0 -40H300V60H110V640H300V740H0Z',300)
put(']','M0 -40H300V740H0V640H190V60H0Z',300)
put('{','M330 -40V60H225V230L150 350L225 470V640H330V740H150L115 690V490L0 350L115 210V10L150 -40Z',330)
put('}','M0 -40H180L215 10V210L330 350L215 490V690L180 740H0V640H105V470L180 350L105 230V60H0Z',330)
put('<',stroke(360,130,60,350,95)+stroke(60,350,360,570,95),420)
put('>',stroke(60,130,360,350,95)+stroke(360,350,60,570,95),420)
put('"',rect(0,0,95,210)+rect(175,0,95,210),270)
put("'",rect(0,0,95,210),95)
put('`',polygon([(0,0),(110,0),(210,160),(130,160)]),210)
put('~','M0 310L100 210H200L330 320H380L460 240L530 310L420 420H320L185 310H145L70 385Z',530)
put('^',polygon([(0,200),(220,0),(440,200),(350,270),(220,140),(90,270)]),440)
put('*',stroke(220,50,220,450,80)+stroke(45,150,395,350,80)+stroke(45,350,395,150,80),440)
put('#',stroke(200,0,100,700,90)+stroke(440,0,340,700,90)+rect(0,190,560,95)+rect(0,420,560,95),560)
put('$',S+rect(235,-65,100,830),580)
put('%',bowl(0,0,240,260,65,40)+bowl(350,440,240,260,65,40)+stroke(50,700,540,0,85),590)
put('&',bowl(0,0,400,345,95,70)+bowl(0,270,530,430,105,80)+stroke(180,230,590,700,110),590)
put('@',bowl(0,0,700,700,100,100)+bowl(215,200,300,300,90,45)+rect(425,200,90,370)+rect(425,480,180,90),700)

extras={'\u00a0':' ','–':'-','—':'-','‘':"'",'’':"'",'“':'"','”':'"','·':'.','•':'.'}
for char,base in extras.items():
    path,width=glyphs[base]
    if char in ['–','—']: path,width=rect(0,315,650 if char=='—' else 470,95),650 if char=='—' else 470
    if char in ['·','•']: path,width=rect(0,300,100,100,20),100
    put(char,path,width)

names={char:f'uni{ord(char):04X}' for char in glyphs}
order=['.notdef']+[names[c] for c in glyphs]
fb=FontBuilder(1000,isTTF=True)
fb.setupGlyphOrder(order)
fb.setupCharacterMap({ord(c):names[c] for c in glyphs})
outlines={}; metrics={}
for char,(path,width) in glyphs.items():
    pen=TTGlyphPen(None)
    convert=Cu2QuPen(pen,max_err=0.8,reverse_direction=False)
    transform=(1,0,0,1,0,0)
    if isinstance(path,tuple):path,transform=path
    a,b,c,d,e,f=transform
    final=TransformPen(convert,(a,-b,c,-d,e+52,700-f))
    if path:parse_path(path,final)
    glyph=pen.glyph();outlines[names[char]]=glyph
    if glyph.numberOfContours:
        glyph.recalcBounds(None);lsb=glyph.xMin
    else:lsb=0
    metrics[names[char]]=(round(width+104),lsb)
pen=TTGlyphPen(None)
parse_path(bowl(0,0,500,700,80,0),TransformPen(pen,(1,0,0,-1,52,700)))
outlines['.notdef']=pen.glyph();metrics['.notdef']=(604,52)
fb.setupGlyf(outlines)
fb.setupHorizontalMetrics(metrics)
fb.setupHorizontalHeader(ascent=850,descent=-250,lineGap=0)
fb.setupNameTable({'familyName':'Hex6 Explorer Display','styleName':'Regular','uniqueFontIdentifier':'Hex6ExplorerDisplay-0.2.0','fullName':'Hex6 Explorer Display Regular','psName':'Hex6ExplorerDisplay-Regular','version':'Version 0.200','copyright':'Original display lettering for the Hex6 personal visual system.','description':'Experimental geometric display face. Basic Latin uppercase, lowercase, numerals and punctuation. Not a body-text family.'})
fb.setupOS2(sTypoAscender=850,sTypoDescender=-250,sTypoLineGap=0,usWinAscent=850,usWinDescent=250,sxHeight=500,sCapHeight=700,usWeightClass=400,fsType=0,fsSelection=0x40)
fb.setupPost()
fb.setupMaxp()
font=fb.font
# Stable timestamps make the generated artifacts reproducible.
font['head'].created=font['head'].modified=3876076800
pairs={'AV':-65,'AW':-40,'AY':-60,'AT':-35,'FA':-30,'LT':-40,'PA':-30,'Ta':-35,'Te':-35,'To':-35,'Tr':-25,'VA':-60,'Va':-40,'Vo':-40,'WA':-35,'Wa':-25,'YA':-60,'Ya':-45,'Ye':-45,'Yo':-45}
rules='\n'.join(f'pos {names[a]} {names[b]} {amount};' for (a,b),amount in pairs.items())
addOpenTypeFeaturesFromString(font,'languagesystem DFLT dflt; feature kern {\n'+rules+'\n} kern;')
ttf=OUT/'Hex6ExplorerDisplay-Regular.ttf'
font.recalcTimestamp=False;font.save(ttf)
font.flavor='woff2';font.save(OUT/'Hex6ExplorerDisplay-Regular.woff2')
manifest={'family':'Hex6 Explorer Display','version':'0.2.0','status':'experimental-display-prototype','characters':''.join(glyphs),'characterCount':len(glyphs),'capHeight':700,'xHeight':500,'unitsPerEm':1000,'kerningPairs':pairs,'files':['Hex6ExplorerDisplay-Regular.ttf','Hex6ExplorerDisplay-Regular.woff2'],'source':'scripts/build-display-font.py','notes':'Original geometric paths, with independent H/e/x/6 skeletons for consistent display text. The fixed wordmark is a separate design. No Chinese glyphs or third-party font outlines.'}
(OUT/'specimen.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
check=TTFont(ttf)
assert all(ord(c) in check.getBestCmap() for c in ''.join(chr(i) for i in range(32,127)))
assert 'GPOS' in check
print(f'Built {len(glyphs)} characters and {len(pairs)} kerning pairs: {ttf}')
