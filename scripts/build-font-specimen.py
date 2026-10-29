"""Build Regular-only path specimens and the installable font package."""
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
def save(name,width,height,content,title):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-label="{title}"><rect width="{width}" height="{height}" fill="{paper}"/>{content}</svg>\n')
content=label('HEX6 SANS / REGULAR',60,48)
content+=f'<svg x="60" y="70" width="250" height="81" viewBox="40 30 930 300">{logo}</svg>'
content+=text('Hex6 Sans',850,145,100)
content+=label('UPPERCASE',60,225)+label('LOWERCASE',840,225)
content+=text('ABCDEFGHIJKLM',60,285,57)+text('NOPQRSTUVWXYZ',60,350,57)
content+=text('abcdefghijklm',840,285,57)+text('nopqrstuvwxyz',840,350,57)
content+=label('NUMBERS',60,405)+label('SYMBOLS',840,405)
content+=text('0123456789',60,465,57)+text('!?.,:;-_()[]{}/\\@#%&+=<>',840,465,32)
content+=label('ONE APPROVED WEIGHT / 104 CHARACTERS',60,545)
content+=text('0 O / HAM / Your Next',60,630,65)
content+=f'<rect x="60" y="685" width="740" height="365" rx="12" fill="{ink}"/>'
content+=text('Build',105,815,108,paper)+text('Your Next',105,920,108,paper)
content+=text('IDEAS / SYSTEMS / EXPERIENCES',105,1007,19,paper)
content+=text('Explore',875,815,87)+text('Create',875,895,87)+text('Connect',875,975,87)
save('specimen.svg',1600,1100,content,'Hex6 Sans Regular specimen')
focus=label('HEX6 SANS / REGULAR / CONTOUR INSPECTION',60,55)
for x,char in zip([60,310,560,810,1060,1310],'xwWYou'):focus+=text(char,x,350,210)
focus+=text('HAM / Your Next / minimum / 0 O',60,510,60)
save('contour-proof.svg',1600,590,focus,'Regular contour inspection')
rhythm=label('HEX6 SANS / REGULAR / MIXED CASE',60,55)
for y,line,size in [(165,'HAM / HA / x / w / W',76),(285,'Your Next / Explore / Create',65),(405,'Build / Hello / Wave / Type',65),(520,'0 O / Hello! (Hex6) [01] {x=1}',45)]:rhythm+=text(line,60,y,size)
save('rhythm-proof.svg',1800,620,rhythm,'Regular mixed-case and punctuation proof')
symbols=''.join(c for c in manifest['characters'] if not c.isalnum() and not c.isspace())
symbolproof=label('HEX6 SANS / REGULAR / ALL 40 SYMBOLS',55,55)
symbolproof+=text(' '.join(symbols),55,165,64)
symbolproof+=text('( )   [ ]   { }   < >   / \\   + =   ! ?   , ;',55,270,58)
symbolproof+=text('0 O / Hello, world! (Hex6) [01] {x=1} 50% / $100 @home #6',55,365,38)
save('symbols-proof.svg',2600,430,symbolproof,'All forty Regular symbols')
yp=label('HEX6 SANS / REGULAR / Y SPACING',55,55)
yp+=text('Yy Yv Yc || Yu Ye Yo',55,175,100)
letters='abcdefghijklmnopqrstuvwxyz'
for index,char in enumerate(letters):
    yp+=text('Y'+char,55+(index%6)*285,315+(index//6)*110,68)
yp+=text('Your Next / Yellow / Young / Yoga',55,910,60)
yp+=text('Year / Yard / Yesterday / Yummy / Yvonne',55,1000,53)
yp+=text('YA YE YO YU YV YY / Y0 Y1 Y9 / Y! Y? Y( Y)',55,1090,40)
save('y-spacing-proof.svg',1800,1160,yp,'Y with all 26 lowercase letters and common words')
jp=label('HEX6 SANS / REGULAR / J SPACING',55,55)
for y,line,size in [(165,'ij ji / ii jj / il li',100),(285,'aj ja / nj jn / rj jr / gj jj',78),(405,'Projects / Enjoy / Adjust / Object',62),(515,'Major / Hajj / fjord / bijou / ijji / jijiji',55)]:jp+=text(line,55,y,size)
save('j-spacing-proof.svg',1800,610,jp,'j spacing in repeated pairs and actual words')
with zipfile.ZipFile(OUT/'Hex6Sans-Regular.zip','w',zipfile.ZIP_DEFLATED) as archive:
    def add(name,data):
        entry=zipfile.ZipInfo(name);entry.compress_type=zipfile.ZIP_DEFLATED;entry.external_attr=0o644<<16;archive.writestr(entry,data)
    for name in manifest['files']+['specimen.json','specimen.svg','contour-proof.svg','proportion-audit.json','proportion-proof.svg','rhythm-proof.svg','symbols-proof.svg','y-spacing-proof.svg','j-spacing-proof.svg','letter-pairs.html','pair-spacing-audit.csv','OFL-Oxanium.txt']:add(name,(OUT/name).read_bytes())
    add('README.txt',b'Hex6 Sans Regular - the sole approved weight.\nTTF for installation; WOFF2 for web use. 104 mapped characters. Symbols adapted from Oxanium under SIL OFL 1.1; see OFL-Oxanium.txt. Zero has a central dot.\n')
print('Built Regular-only specimens and font package.')
