"""Compile metric-driven Hex6 Sans and Hex6 Mono masters into TTF/WOFF2."""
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
    assigned={i:[] for i in range(len(outside))}
    for hole in inside:
        parents=[i for i,p in enumerate(outside) if p.covers(hole)]
        if parents:assigned[min(parents,key=lambda i:outside[i].area)].append(hole)
    # Preserve black islands inside counters (the Mono zero dot), while still
    # unioning genuinely overlapping strokes such as the asterisk components.
    return unary_union([p.difference(unary_union(assigned[i])) for i,p in enumerate(outside)])


def append_ring(pen,coords,left,hole=False):
    points=[tuple(p) for p in list(coords)[:-1]]
    changed=True
    while changed and len(points)>3:
        changed=False
        for i,a in enumerate(points):
            b=points[(i+1)%len(points)]
            if math.dist(a,b)>=24:continue
            previous=points[i-1];following=points[(i+2)%len(points)]
            ux,uy=a[0]-previous[0],a[1]-previous[1]
            vx,vy=following[0]-b[0],following[1]-b[1]
            denominator=ux*vy-uy*vx
            if abs(denominator)>1e-8:
                t=((b[0]-previous[0])*vy-(b[1]-previous[1])*vx)/denominator
                replacement=(previous[0]+t*ux,previous[1]+t*uy)
            else:replacement=((a[0]+b[0])/2,(a[1]+b[1])/2)
            if max(math.dist(replacement,a),math.dist(replacement,b))>70:continue
            # Offsets can clip an acute join into a microscopic bevel. Restore
            # its adjacent straight edges instead of emitting another tiny step.
            if i==len(points)-1:points=[replacement]+points[1:-1]
            else:points=points[:i]+[replacement]+points[i+2:]
            changed=True;break
    if (signed_area(points)<0)!=hole:points.reverse()
    # Native straight segments preserve the designed long strokes. Rounding
    # every raster vertex used to amplify small steps into visible bumps.
    def convert(p):return (p[0]+left,700-p[1])
    pen.moveTo(convert(points[0]))
    for point in points[1:]:pen.lineTo(convert(point))
    pen.closePath()


RULES=json.loads((ROOT/'assets/fonts/design-rules.json').read_text())
PAIRS={'AV':-45,'AW':-30,'AY':-40,'AT':-25,'FA':-20,'LT':-30,'PA':-20,'Ta':-25,'Te':-25,'To':-25,'Tr':-15,'VA':-40,'Va':-30,'Vo':-30,'WA':-25,'Wa':-20,'YA':-40,'Ya':-35,'Ye':-35,'Yo':-35,'Ex':-10,'pl':-8,'lo':-8,'or':-8,'re':-8,'Cr':-10,'Co':-8,'Bu':-8,'Ne':-10,'xt':-8,'Th':-10,'YO':-25,'YU':-20,'MY':-10,'AM':-10,'MA':-8}
for directory,prefix in [('hex6-sans','Hex6Sans'),('hex6-mono','Hex6Mono')]:
    OUT=ROOT/'assets/fonts'/directory
    source=json.loads((OUT/'outlines.json').read_text())
    family=source['family'];version=source['version'];mono=source['spacing']=='monospaced'
    characters=source['glyphs'];names={c:f'uni{ord(c):04X}' for c in characters}
    pairs={} if mono else PAIRS
    files=[]
    for rule in RULES['weights']:
        style,weight=rule['style'],rule['weight']
        master=source['masters'][style]
        fb=FontBuilder(1000,isTTF=True)
        fb.setupGlyphOrder(['.notdef']+[names[c] for c in characters])
        fb.setupCharacterMap({ord(c):names[c] for c in characters})
        outlines={};metrics={}
        for char,definition in master.items():
            pen=TTGlyphPen(None);shape=geometry(definition['contours'])
            for piece in parts(shape):
                append_ring(pen,piece.exterior.coords,0)
                for hole in piece.interiors:append_ring(pen,hole.coords,0,True)
            glyph=pen.glyph()
            if glyph.numberOfContours:
                glyph.recalcBounds(None)
                width=glyph.xMax-glyph.xMin
                left=round((720-width)/2) if mono else 40
                glyph.coordinates.translate((left-glyph.xMin,0));glyph.recalcBounds(None)
                advance=720 if mono else glyph.xMax+40
                lsb=glyph.xMin
            else:advance=720 if mono else 270;lsb=0
            outlines[names[char]]=glyph;metrics[names[char]]=(advance,lsb)
        pen=TTGlyphPen(None)
        append_ring(pen,[(0,0),(600,0),(600,700),(0,700),(0,0)],60 if mono else 40)
        append_ring(pen,[(80,80),(520,80),(520,620),(80,620),(80,80)],60 if mono else 40,True)
        outlines['.notdef']=pen.glyph();metrics['.notdef']=(720 if mono else 680,60 if mono else 40)
        fb.setupGlyf(outlines);fb.setupHorizontalMetrics(metrics)
        fb.setupHorizontalHeader(ascent=950,descent=-300,lineGap=0)
        fb.setupNameTable({'familyName':family,'styleName':style,'uniqueFontIdentifier':f'{prefix}-{style}-{version}','fullName':f'{family} {style}','psName':f'{prefix}-{style}','version':'Version '+('0.100' if mono else '1.200'),'copyright':'Original type construction for the Hex6 personal visual system.','description':'Metric-driven geometric type with coordinated stroke widths. '+('Fixed 720-unit advance, no kerning.' if mono else 'Proportional optical spacing.')})
        fb.font['name'].setName(family,16,3,1,0x409);fb.font['name'].setName(style,17,3,1,0x409)
        fb.setupOS2(sTypoAscender=950,sTypoDescender=-300,sTypoLineGap=0,usWinAscent=950,usWinDescent=300,sxHeight=540,sCapHeight=700,usWeightClass=weight,fsType=0,fsSelection=0x20 if weight>=700 else (0x40 if weight==400 else 0))
        fb.setupPost(isFixedPitch=1 if mono else 0);fb.setupMaxp()
        font=fb.font;font['head'].macStyle=1 if weight>=700 else 0
        if mono:font['OS/2'].panose.bProportion=9;font['OS/2'].xAvgCharWidth=720
        font['head'].created=font['head'].modified=3876076800
        if pairs:
            rules='\n'.join(f'pos {names[a]} {names[b]} {amount};' for (a,b),amount in pairs.items())
            addOpenTypeFeaturesFromString(font,'languagesystem DFLT dflt; feature kern {\n'+rules+'\n} kern;')
        ttf=OUT/f'{prefix}-{style}.ttf';woff=OUT/f'{prefix}-{style}.woff2'
        font.recalcTimestamp=False;font.save(ttf);font.flavor='woff2';font.save(woff)
        files.extend([ttf.name,woff.name])
        print(f'{family} {style}: {len(characters)} characters')
    manifest={'family':family,'version':version,'status':'monospaced-design-trial' if mono else 'metric-refined-display-prototype','reference':source['reference'],'outlines':f'assets/fonts/{directory}/outlines.json','spacing':source['spacing'],'advance':720 if mono else None,'characters':''.join(characters),'characterCount':len(characters),'capHeight':700,'xHeight':540,'unitsPerEm':1000,'weights':RULES['weights'],'kerningPairs':pairs,'files':files,'source':'scripts/build-display-font.py','designRules':'assets/fonts/design-rules.json','notes':'Glyphs are redrawn to the project metric system. Fixed pitch describes advance width, not identical ink widths. No third-party font outlines were copied. Symbol repertoire is Basic Latin, not a complete programming font.'}
    (OUT/'specimen.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
