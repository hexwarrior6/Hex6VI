"""Make a path-based proof sheet and a downloadable five-weight font archive."""
from pathlib import Path
import json
import zipfile
import xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT=Path(__file__).resolve().parents[1]
for directory,prefix in [('hex6-sans','Hex6Sans'),('hex6-mono','Hex6Mono')]:
    OUT=ROOT/'assets/fonts'/directory
    manifest=json.loads((OUT/'specimen.json').read_text())
    palette=json.loads((ROOT/'tokens/brand.json').read_text())['colors']
    ink,paper,orange=[palette[c]['value'] for c in ['ink','paper','orange']]
    fonts={w['style']:TTFont(OUT/f'{prefix}-{w["style"]}.ttf') for w in manifest['weights']}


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
    content+=label(f"{manifest['family'].upper()} / METRIC-DRIVEN TYPE",60,48)
    content+=f'<svg x="60" y="70" width="250" height="81" viewBox="40 30 930 300">{logo}</svg>'
    content+=text(manifest['family'],850,145,85)
    content+=f'<path d="M60 185H1540M60 495H1540M60 650H1540" stroke="#d9d6cd"/>'
    content+=label(f'UPPERCASE',60,225)+label(f'LOWERCASE',840,225)
    content+=text('ABCDEFGHIJKLM',60,285,57)+text('NOPQRSTUVWXYZ',60,350,57)
    content+=text('abcdefghijklm',840,285,57)+text('nopqrstuvwxyz',840,350,57)
    content+=label(f'NUMBERS',60,405)+label(f'SYMBOLS',840,405)
    content+=text('0123456789',60,465,57)
    content+=text('!?.,:;-_()[]{}/\\@#%&+=<>',840,465,32)
    for x,weight in zip([60,370,680,990,1300],manifest['weights']):
        style=weight['style']
        units=sum(fonts[style]['hmtx'][fonts[style].getBestCmap()[ord(c)]][0] for c in 'Hex6')
        size=min(65,260000/units)
        content+=label(style.upper(),x,535)+text('Hex6',x,615,size,style=style)
    content+=f'<rect x="60" y="685" width="740" height="365" rx="12" fill="{ink}"/>'
    content+=label(f'HEADLINE EXAMPLE',105,725)
    content+=text('Build',105,815,96,paper,'Bold')+text('Your Next',105,920,96,paper,'Bold')
    content+=text('IDEAS / SYSTEMS / EXPERIENCES',105,1007,19,paper)
    content+=f'<rect x="830" y="685" width="710" height="365" rx="12" fill="#eeebe4"/>'
    content+=label(f'USAGE EXAMPLES',875,725)
    content+=text('Explore',875,815,87,style='Medium')+text('Create',875,895,87,style='Medium')+text('Connect',875,975,87,style='Medium')
    (OUT/'specimen.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1100" role="img" aria-label="{manifest['family']} actual font proof">{content}</svg>\n')
    focus=f'<rect width="1600" height="900" fill="{paper}"/>'
    focus+=label(f"{manifest['family'].upper()} / STROKE AND WIDTH PROOF",60,55)
    focus+=label(f'REGULAR',60,135)
    for x,char in zip([60,310,560,810,1060,1310],'XWmuwo'):
        focus+=text(char,x,370,210)
    focus+=f'<path d="M60 420H1540" stroke="#d9d6cd"/>'
    focus+=label(f'BOLD',60,490)
    for x,char in zip([60,310,560,810,1060,1310],'XWmuwo'):
        focus+=text(char,x,725,210,style='Bold')
    focus+=text('AVATAR  WAVE  TYPE  Minimum',60,840,52)
    (OUT/'contour-proof.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" role="img" aria-label="{manifest['family']} clean contour inspection">{focus}</svg>\n')
    with zipfile.ZipFile(OUT/f'{prefix}-family.zip','w',zipfile.ZIP_DEFLATED) as archive:
        def add(name,data):
            entry=zipfile.ZipInfo(name)
            entry.compress_type=zipfile.ZIP_DEFLATED
            entry.external_attr=0o644<<16
            archive.writestr(entry,data)
        for name in manifest['files']+['specimen.json','specimen.svg','contour-proof.svg']:
            add(name,(OUT/name).read_bytes())
        add('README.txt',f"{manifest['family']} {manifest['version']} - original metric-driven geometric type. Five weights, TTF and WOFF2. 104 characters. See DESIGN.md for parameters and references. The approved wordmark remains separate.\n".encode())
        add('DESIGN.md',(ROOT/'assets/fonts/DESIGN.md').read_bytes())
    print('Built actual-font SVG proof and five-weight archive.')
