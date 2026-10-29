"""Compile Hex6 Sans from normalized contours traced from the user's sketch.

The fixed brand wordmark remains independent. Regular follows the glyph sheet;
other weights are optical outline expansions/contractions of that same master.
"""
from pathlib import Path
import json
import math
import pathops
from fontTools.pens.cu2quPen import Cu2QuPen
from array import array
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from copy import deepcopy
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection, box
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
    original_parts=len(parts(base))
    for _ in range(12):
        result=base.buffer(delta,join_style='mitre',mitre_limit=2) if delta else base
        holes=sum(len(p.interiors) for p in parts(result))
        if not result.is_empty and len(parts(result))<=original_parts and (delta<=0 or holes>=original_holes):return result,delta
        delta*=.75
    raise ValueError('Could not preserve glyph structure')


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
            if max(math.dist(replacement,a),math.dist(replacement,b))>70:
                if math.dist(a,b)>=12:continue
                # A tiny bevel near a shallow join can have an intersection
                # far outside the glyph. Collapse locally instead of extending.
                replacement=((a[0]+b[0])/2,(a[1]+b[1])/2)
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


characters=source['glyphs']
names={c:f'uni{ord(c):04X}' for c in characters}
pairs={'HA':-75,'AV':-35,'AW':-25,'AY':-30,'AT':-35,'FA':-30,'LT':-40,'PA':-30,'Ta':-35,'Te':-35,'To':-35,'Tr':-25,'VA':-35,'Va':-40,'Vo':-40,'WA':-35,'Wa':-25,'YA':-35,'Ya':-190,'Ye':-190,'Yo':-210,'Yu':-160,'Yi':-20,'Yn':-150,'Yr':-160,'Yw':-145,'Ex':-15,'pl':-10,'lo':-10,'or':-10,'re':-10,'Cr':-15,'Co':-10,'Bu':-10,'Ne':-15,'xt':-10,'Th':-15,'YO':-35,'YU':-25,'MY':-20,'AM':-15,'MA':-10}
base_geometry={c:weighted(geometry(g['contours']),source.get('opticalOffsets',{}).get(c,0))[0] for c,g in characters.items()}
files=[];symbol_metrics={}
for style,weight,delta in WEIGHTS:
    fb=FontBuilder(1000,isTTF=True)
    fb.setupGlyphOrder(['.notdef']+[names[c] for c in characters])
    fb.setupCharacterMap({ord(c):names[c] for c in characters})
    outlines={};metrics={}
    reference=source.get('symbolReference')
    selected_weights={reference['weights'][style],reference.get('dense',reference)['weights'][style]} if reference else set()
    reference_fonts={w:instantiateVariableFont(TTFont(ROOT/reference['font']),{'wght':w},inplace=True) for w in selected_weights}
    for char,definition in characters.items():
        pen=TTGlyphPen(None)
        if reference and definition['source']=='ofl-oxanium-symbol':
            profile=reference.get('dense',reference) if char in reference.get('dense',{}).get('characters','') else reference
            reference_font=reference_fonts[profile['weights'][style]]
            expansion=profile.get('embolden',{}).get(style,0)
            glyphset=reference_font.getGlyphSet();refname=reference_font.getBestCmap()[ord(char)]
            recording=DecomposingRecordingPen(glyphset);glyphset[refname].draw(recording)
            factor=reference['scale']
            if expansion:
                original=pathops.Path();recording.replay(TransformPen(original.getPen(),(factor,0,0,factor,0,0)))
                stroke=pathops.Path(original);stroke.stroke(expansion*2,pathops.LineCap.BUTT_CAP,pathops.LineJoin.MITER_JOIN,2)
                expanded=pathops.op(original,stroke,pathops.PathOp.UNION)
                expanded.convertConicsToQuads(.1)
                expanded.draw(Cu2QuPen(pen,max_err=.5))
            else:recording.replay(TransformPen(pen,(factor,0,0,factor,0,0)))
            glyph=pen.glyph();glyph.recalcBounds(None)
            lsb=round(reference_font['hmtx'][refname][1]*factor)
            advance=round(reference_font['hmtx'][refname][0]*factor+2*expansion)
            glyph.coordinates.translate((lsb-glyph.xMin,0));glyph.recalcBounds(None)
        else:
            shape,effective_delta=weighted(base_geometry[char],delta)
            if char=='0' and source.get('zeroMark'):
                dot=source['zeroMark']['sizes'][style];cx=(shape.bounds[0]+shape.bounds[2])/2
                shape=shape.union(box(cx-dot/2,350-dot/2,cx+dot/2,350+dot/2))
            margin_left,margin_right=source.get('spacing',{}).get(char,[35,35])
            left=margin_left-shape.bounds[0] if not shape.is_empty else 0
            for p in parts(shape):
                append_ring(pen,p.exterior.coords,left)
                for hole in p.interiors:append_ring(pen,hole.coords,left,True)
            glyph=pen.glyph()
            if glyph.numberOfContours:
                glyph.recalcBounds(None)
                glyph.coordinates.translate((margin_left-glyph.xMin,0))
                glyph.recalcBounds(None);lsb=glyph.xMin
            else:lsb=0
            advance=glyph.xMax+margin_right if glyph.numberOfContours else 270
        outlines[names[char]]=glyph;metrics[names[char]]=(advance,lsb)
    # Mirror after integer rounding and contour cleanup, so paired glyphs are
    # exact geometric reflections at every weight, including asymmetric joins.
    for opening,closing in source.get('symbolMirrorPairs',[]):
        original=outlines[names[opening]];mirrored=deepcopy(original)
        coords=[];mirror_flags=[];start=0
        for end in original.endPtsOfContours:
            coords.extend([(original.xMin+original.xMax-x,y) for x,y in reversed(original.coordinates[start:end+1])]);mirror_flags.extend(reversed(original.flags[start:end+1]));start=end+1
        mirrored.coordinates=GlyphCoordinates(coords);mirrored.flags=array("B",mirror_flags);mirrored.recalcBounds(None)
        outlines[names[closing]]=mirrored;metrics[names[closing]]=metrics[names[opening]]
    symbol_metrics[style]={c:{'advance':metrics[names[c]][0],'left':metrics[names[c]][1],'right':metrics[names[c]][0]-outlines[names[c]].xMax} for c,g in characters.items() if g['source']=='ofl-oxanium-symbol'}
    pen=TTGlyphPen(None)
    append_ring(pen,[(0,0),(600,0),(600,700),(0,700),(0,0)],35)
    append_ring(pen,[(80,80),(520,80),(520,620),(80,620),(80,80)],35,True)
    outlines['.notdef']=pen.glyph();metrics['.notdef']=(670,35)
    fb.setupGlyf(outlines)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=950,descent=-300,lineGap=0)
    fb.setupNameTable({'familyName':'Hex6 Sans','styleName':style,'uniqueFontIdentifier':f'Hex6Sans-{style}-1.1.7','fullName':f'Hex6 Sans {style}','psName':f'Hex6Sans-{style}','version':'Version 1.107','copyright':'Hex6 personal visual system; symbols adapted from Oxanium. Copyright 2019 The Oxanium Project Authors (https://github.com/sevmeyer/oxanium). SIL Open Font License 1.1.','description':'Based on the user-supplied Hex6 Sans glyph sketch. Traced contours with normalized proportions and spacing; derived optical weight variants.'})
    fb.font['name'].setName('SIL Open Font License 1.1; see bundled OFL-Oxanium.txt.',13,3,1,0x409)
    fb.font['name'].setName('https://openfontlicense.org/',14,3,1,0x409)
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
manifest={'family':'Hex6 Sans','version':'1.1.7','status':'sketch-based-typeface-prototype','reference':source['reference'],'outlines':'assets/fonts/hex6-sans/outlines.json','characters':''.join(characters),'characterCount':len(characters),'tracedCharacterCount':sum('sourceBox' in g for g in characters.values()),'refinedCharacterCount':sum(g['source']=='geometric-refinement' for g in characters.values()),'capHeight':700,'xHeight':500,'unitsPerEm':1000,'weights':[{'style':s,'weight':w,'offsetUnits':d} for s,w,d in WEIGHTS],'kerningPairs':pairs,'files':files,'source':'scripts/build-display-font.py','spacingMargins':source.get('spacing',{}),'proportionCorrections':source.get('proportionCorrections',{}),'opticalOffsets':source.get('opticalOffsets',{}),'strokeSkeletons':source.get('strokeSkeletons',{}),'symbolMirrorPairs':source.get('symbolMirrorPairs',[]),'symbolReference':source.get('symbolReference',{}),'symbolMetrics':symbol_metrics,'zeroMark':source.get('zeroMark',{}),'notes':'Regular is geometrically refined from the supplied sketch, with continuous straight strokes and deliberate chamfers. Other weights use mitered offsets with counter-preserving corrections; no per-vertex rounding. Sidebearings use actual ink bounds. The raster sketch is a reference, not an original vector master; supplementary symbols are explicitly constructed.'}
(OUT/'specimen.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
