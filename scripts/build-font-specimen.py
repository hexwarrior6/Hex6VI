"""Make a path-based proof sheet and a downloadable five-weight font archive."""
from pathlib import Path
import json
import zipfile
import xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/fonts/hex6-sans'
manifest=json.loads((OUT/'specimen.json').read_text())
palette=json.loads((ROOT/'tokens/brand.json').read_text())['colors']
ink,paper,orange=[palette[c]['value'] for c in ['ink','paper','orange']]
fonts={w['style']:TTFont(OUT/f'Hex6Sans-{w["style"]}.ttf') for w in manifest['weights']}


def text(value,x,y,size,color=ink,style='Regular'):
    font=fonts[style];cmap=font.getBestCmap();glyphs=font.getGlyphSet();scale=size/1000
    result=[];previous=''
    for char in value:
        x+=manifest['kerningPairs'].get(previous+char,0)*scale
        name=cmap.get(ord(char),'.notdef');pen=SVGPathPen(glyphs)
        glyphs[name].draw(TransformPen(pen,(scale,0,0,-scale,x,y)))
        result.append(f'<path fill="{color}" d="{pen.getCommands()}"/>')
        x+=font['hmtx'][name][0]*scale;previous=char
    return ''.join(result)


def label(value,x,y):
    return f'<text x="{x}" y="{y}" fill="#77766e" font-family="sans-serif" font-size="18" letter-spacing="3">{value}</text>'


root=ET.parse(ROOT/'assets/marks/wordmark-dark.svg').getroot()
logo=''.join(ET.tostring(p,encoding='unicode') for p in root if p.tag.split('}')[-1] not in ['title','desc'])
content=f'<rect width="1600" height="1100" fill="{paper}"/>'
content+=label('HEX6 SANS / FROM THE NEW SKETCH',60,48)
content+=f'<svg x="60" y="70" width="250" height="81" viewBox="40 30 930 300">{logo}</svg>'
content+=text('Hex6 Sans',850,145,100)
content+=f'<path d="M60 185H1540M60 495H1540M60 650H1540" stroke="#d9d6cd"/>'
content+=label('UPPERCASE',60,225)+label('LOWERCASE',840,225)
content+=text('ABCDEFGHIJKLM',60,285,57)+text('NOPQRSTUVWXYZ',60,350,57)
content+=text('abcdefghijklm',840,285,57)+text('nopqrstuvwxyz',840,350,57)
content+=label('NUMBERS',60,405)+label('SYMBOLS',840,405)
content+=text('0123456789',60,465,57)
content+=text('!?.,:;-_()[]{}/\\@#%&+=<>',840,465,32)
for x,weight in zip([60,370,680,990,1300],manifest['weights']):
    style=weight['style']
    units=sum(fonts[style]['hmtx'][fonts[style].getBestCmap()[ord(c)]][0] for c in 'Hex6')
    size=min(65,260000/units)
    content+=label(style.upper(),x,535)+text('Hex6',x,615,size,style=style)
content+=f'<rect x="60" y="685" width="740" height="365" rx="12" fill="{ink}"/>'
content+=label('HEADLINE EXAMPLE',105,725)
content+=text('Build',105,815,108,paper,'Bold')+text('Your Next',105,920,108,paper,'Bold')
content+=text('IDEAS / SYSTEMS / EXPERIENCES',105,1007,19,paper)
content+=f'<rect x="830" y="685" width="710" height="365" rx="12" fill="#eeebe4"/>'
content+=label('USAGE EXAMPLES',875,725)
content+=text('Explore',875,815,87,style='Medium')+text('Create',875,895,87,style='Medium')+text('Connect',875,975,87,style='Medium')
(OUT/'specimen.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1100" role="img" aria-label="Hex6 Sans actual font proof">{content}</svg>\n')
focus=f'<rect width="1600" height="900" fill="{paper}"/>'
focus+=label('HEX6 SANS / CLEAN CONTOURS 1.1.8',60,55)
focus+=label('REGULAR',60,135)
for x,char in zip([60,310,560,810,1060,1310],'xwWYou'):
    focus+=text(char,x,370,210)
focus+=f'<path d="M60 420H1540" stroke="#d9d6cd"/>'
focus+=label('BOLD',60,490)
for x,char in zip([60,310,560,810,1060,1310],'xwWYou'):
    focus+=text(char,x,725,210,style='Bold')
focus+=text('AVATAR  WAVE  TYPE  Minimum',60,840,52)
(OUT/'contour-proof.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-label="Hex6 Sans clean contour inspection">{focus}</svg>\n')
rhythm=f'<rect width="1600" height="1020" fill="{paper}"/>'
for i,style in enumerate(['Regular','Bold']):
    y=55+i*500
    rhythm+=label('HEX6 SANS / MIXED CASE / '+style.upper(),60,y)
    rhythm+=text('HAM / HA / x / w / W',60,y+110,76,style=style)
    rhythm+=text('Your Next / Explore / Create',60,y+220,65,style=style)
    rhythm+=text('Build / Hello / Wave / Type',60,y+320,65,style=style)
    rhythm+=text('Your Next / Explore / Create / Wave',60,y+410,30,style=style)
(OUT/'rhythm-proof.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1020" role="img" aria-label="Hex6 actual-font diagonal and mixed case proof">{rhythm}</svg>\n')
symbols=''.join(c for c in manifest['characters'] if not c.isalnum() and not c.isspace())
symbolproof=f'<rect width="2600" height="1500" fill="{paper}"/>'
for i,style in enumerate(fonts):
    y=55+i*290
    symbolproof+=label('HEX6 SANS / ALL 40 SYMBOLS / '+style.upper(),55,y)
    symbolproof+=text(' '.join(symbols),55,y+110,64,style=style)
    symbolproof+=text('( )   [ ]   { }   < >   / \\   + =   ! ?   , ;',55,y+195,58,style=style)
    symbolproof+=text('0 O 00 OO / Hello, world! (Hex6) [01] {x=1} 50% / $100 @home #6',55,y+255,34,style=style)
(OUT/'symbols-proof.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2600 1500" role="img" aria-label="All forty Hex6 symbols and paired brackets in five weights">{symbolproof}</svg>\n')
weightproof=f'<rect width="1800" height="1600" fill="{paper}"/>'
for i,style in enumerate(fonts):
    y=50+i*310
    weightproof+=label('HEX6 SANS / SYMBOL AND LETTER WEIGHT / '+style.upper(),55,y)
    weightproof+=text('H | n + = / 0 O',55,y+85,76,style=style)
    weightproof+=text('Hello! (Hex6) [01] {x=1}',55,y+175,76,style=style)
    weightproof+=text('Price: $100 / 50% / @home & #6',55,y+260,64,style=style)
(OUT/'symbol-weight-proof.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1800 1600" role="img" aria-label="Symbol and letter optical weight in five weights">{weightproof}</svg>\n')
with zipfile.ZipFile(OUT/'Hex6Sans-family.zip','w',zipfile.ZIP_DEFLATED) as archive:
    def add(name,data):
        entry=zipfile.ZipInfo(name)
        entry.compress_type=zipfile.ZIP_DEFLATED
        entry.external_attr=0o644<<16
        archive.writestr(entry,data)
    for name in manifest['files']+['specimen.json','specimen.svg','contour-proof.svg','proportion-audit.json','proportion-proof.svg','rhythm-proof.svg','symbols-proof.svg','symbol-weight-proof.svg','OFL-Oxanium.txt']:
        add(name,(OUT/name).read_bytes())
    add('README.txt',('Hex6 Sans 1.1.8 - geometrically refined from the user-supplied glyph sketch.\nFive weights in TTF and WOFF2. Regular follows the normalized sketch contours; the other weights are optical outline variants.\n104 mapped characters. Symbols adapted from Oxanium under SIL OFL 1.1; see OFL-Oxanium.txt. Digit zero has a central dot. This is a personal typeface prototype, not an original vector master.\nEditable contours and build scripts are maintained in the Hex6 visual-system repository.\n').encode())
print('Built actual-font SVG proof and five-weight archive.')
