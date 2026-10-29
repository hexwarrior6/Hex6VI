"""Export font-independent SVG applications of the shared Hex6 brand assets."""
from pathlib import Path
import json
import xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT=Path(__file__).resolve().parents[1]
brand=json.loads((ROOT/'tokens/brand.json').read_text())
colors={k:v['value'] for k,v in brand['colors'].items()}
font=TTFont(ROOT/brand['typography']['latin']['ttf'])
cmap=font.getBestCmap();glyphs=font.getGlyphSet()
pairs=json.loads((ROOT/'assets/fonts/hex6-explorer/specimen.json').read_text())['kerningPairs']

def text(text,x,y,size,color):
    paths=[];scale=size/1000;previous=''
    for char in text:
        x+=pairs.get(previous+char,0)*scale
        name=cmap.get(ord(char),'.notdef');pen=SVGPathPen(glyphs)
        glyphs[name].draw(TransformPen(pen,(scale,0,0,-scale,x,y)))
        paths.append(f'<path fill="{color}" d="{pen.getCommands()}"/>')
        x+=font['hmtx'][name][0]*scale;previous=char
    return ''.join(paths),x

def logo(path,x,y,width):
    root=ET.parse(ROOT/path).getroot()
    contents=''.join(ET.tostring(el,encoding='unicode') for el in root if el.tag.split('}')[-1] not in ['title','desc'])
    return f'<svg x="{x}" y="{y}" width="{width}" height="{width*300/930}" viewBox="40 30 930 300">{contents}</svg>'

def save(name,w,h,content,title):
    dest=ROOT/'assets'/name;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">{content}</svg>\n')

for variant,mark,fg in [('light','wordmark',colors['paper']),('dark','wordmarkOnLight',colors['ink'])]:
    caption,end=text('EXPLORE MORE.',0,415,65,fg)
    caption,_=text('EXPLORE MORE.',(1000-end)/2,415,65,fg)
    save(f'lockups/photography-{variant}.svg',1000,450,logo(brand['marks'][mark],35,15,930)+caption,'Hex6 photography signature lockup')

ink,paper,orange=colors['ink'],colors['paper'],colors['orange']
cover=f'<rect width="1600" height="900" fill="{paper}"/><path d="M1250 0H1600V900H1090L1330 580L1100 310Z" fill="{orange}"/>'
cover+=logo(brand['marks']['wordmarkOnLight'],80,65,250)
cover+=f'<path d="M80 240H1135" stroke="{ink}" stroke-opacity=".2"/>'
cover+=text('NOTES FROM',70,440,140,ink)[0]+text('THE JOURNEY.',70,590,140,ink)[0]
cover+=text('EXPLORE MORE. BUILD A BETTER ME.',80,785,28,ink)[0]
save('templates/article-cover.svg',1600,900,cover,'Hex6 article cover — original display lettering')

chapter=f'<rect width="1920" height="1080" fill="{ink}"/><path d="M120 160H1800V920H120Z" fill="none" stroke="{paper}" stroke-opacity=".16"/>'
chapter+=logo(brand['marks']['wordmark'],1540,80,240)
chapter+=text('01 / THE EXPLORER',180,320,36,orange)[0]
chapter+=text('BEYOND',170,535,170,paper)[0]+text('THE FRAME.',170,725,170,paper)[0]
chapter+=f'<path d="M180 820H310" stroke="{orange}" stroke-width="10"/>'
save('templates/chapter-title.svg',1920,1080,chapter,'Hex6 video chapter still — original display lettering')
print('Built photography lockups, article cover and video chapter SVGs.')
