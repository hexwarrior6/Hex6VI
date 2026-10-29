"""Measure the actual Hex6 and reference fonts; emit a reproducible audit/proof."""
from pathlib import Path
import json,string
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'assets/fonts/hex6-sans'
hex6=TTFont(out/'Hex6Sans-Regular.ttf');ref=TTFont(ROOT/'assets/fonts/oxanium/Oxanium-SemiBold.ttf')
source=json.loads((out/'outlines.json').read_text())
def metric(font,c):
    glyphs=font.getGlyphSet();name=font.getBestCmap().get(ord(c))
    if not name:return None
    pen=BoundsPen(glyphs);glyphs[name].draw(pen);b=pen.bounds
    if not b:return {'advance':font['hmtx'][name][0],'inkWidth':0}
    area=AreaPen(glyphs);glyphs[name].draw(area)
    return {'advance':font['hmtx'][name][0],'inkWidth':round(b[2]-b[0],3),'height':round(b[3]-b[1],3),'left':b[0],'right':font['hmtx'][name][0]-b[2],'inkCoverage':round(abs(area.value)/((b[2]-b[0])*(b[3]-b[1])),4)}
rows=[]
for c in source['glyphs']:
    a,b=metric(hex6,c),metric(ref,c);anchor='n' if c.islower() else 'H'
    row={'character':c,'hex6':a,'oxaniumSemiBold':b}
    if a['inkWidth'] and b and b['inkWidth']:
        row['relativeToAnchor']={'anchor':anchor,'hex6':round(a['inkWidth']/metric(hex6,anchor)['inkWidth'],3),'reference':round(b['inkWidth']/metric(ref,anchor)['inkWidth'],3)}
    if c in source['proportionCorrections']:row['masterWidthCorrection']=source['proportionCorrections'][c]
    rows.append(row)
(out/'proportion-audit.json').write_text(json.dumps({'version':source['version'],'reference':'Oxanium SemiBold, unmodified official TTF','method':'Actual compiled font ink bounds, advance and signed contour area; relative widths compare within each face. Reference is a guide, not a matching target.','glyphs':rows},ensure_ascii=False,indent=2)+'\n')
def text(font,value,x,y,size,color='#080b0c'):
    glyphs=font.getGlyphSet();cmap=font.getBestCmap();scale=size/font['head'].unitsPerEm;result='';previous='';pairs=json.loads((out/'specimen.json').read_text())['kerningPairs'] if font is hex6 else {}
    for c in value:
        x+=pairs.get(previous+c,0)*scale
        name=cmap[ord(c)];pen=SVGPathPen(glyphs);glyphs[name].draw(TransformPen(pen,(scale,0,0,-scale,x,y)))
        result+=f'<path fill="{color}" d="{pen.getCommands()}"/>';x+=font['hmtx'][name][0]*scale;previous=c
    return result
s='<rect width="1600" height="1040" fill="#f7f5ef"/>'
for i,(label,font) in enumerate([('HEX6 SANS 1.1.9 / PROPORTIONAL',hex6),('OXANIUM SEMIBOLD / PROPORTION REFERENCE',ref)]):
    y=55+i*500
    s+=f'<text x="55" y="{y}" font-family="sans-serif" font-size="22" fill="#a7471f">{label}</text>'
    for j,line in enumerate(['HAMBURGEFONTS  U VW','minimum uuu www xxx','Build Your Next / Explore','AVATAR  WAVE  noononno']):s+=text(font,line,55,y+95+j*95,70)
    s+=f'<path d="M55 {y+445}H1545" stroke="#d9d6cd"/>'
(out/'proportion-proof.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1040" role="img" aria-label="Hex6 proportional width and white space comparison">{s}</svg>\n')
print('Measured 104 characters against Oxanium; generated actual-font comparison SVG.')
