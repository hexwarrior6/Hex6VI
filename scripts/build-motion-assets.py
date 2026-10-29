"""Build portable motion stills, outlining all type and embedding photographs/logos."""
from pathlib import Path
import json, subprocess, xml.etree.ElementTree as ET
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/motion/stills';OUT.mkdir(parents=True,exist_ok=True)
NS='{http://www.w3.org/2000/svg}';ET.register_namespace('',NS[1:-1])
fonts={'Smiley Sans':TTFont(ROOT/'assets/fonts/smiley-sans/SmileySans-Oblique.ttf'),'Hex6 Sans':TTFont(ROOT/'assets/fonts/hex6-sans/Hex6Sans-Regular.ttf')}
pairs=json.loads((ROOT/'assets/fonts/hex6-sans/specimen.json').read_text())['kerningPairs']

def outline(node):
    preferred=node.get('font-family','Smiley Sans').split(',')[0].strip()
    font=fonts.get(preferred,fonts['Smiley Sans']);size=float(node.get('font-size','30'));scale=size/font['head'].unitsPerEm
    value=node.text or '';spacing=float(node.get('letter-spacing','0'));x=float(node.get('x',0));y=float(node.get('y',0))
    advance=0;previous=''
    for c in value:
        if preferred=='Hex6 Sans':advance+=pairs.get(previous+c,0)*scale
        f=font if ord(c) in font.getBestCmap() else fonts['Smiley Sans'];sc=size/f['head'].unitsPerEm
        name=f.getBestCmap().get(ord(c),'.notdef');advance+=f['hmtx'][name][0]*sc+spacing;previous=c
    if node.get('text-anchor')=='middle':x-=advance/2
    if node.get('text-anchor')=='end':x-=advance
    group=ET.Element(NS+'g',{k:v for k,v in node.attrib.items() if k not in ['x','y','font-size','font-family','font-weight','font-kerning','letter-spacing','text-anchor']})
    previous=''
    for c in value:
        if preferred=='Hex6 Sans':x+=pairs.get(previous+c,0)*scale
        f=font if ord(c) in font.getBestCmap() else fonts['Smiley Sans'];sc=size/f['head'].unitsPerEm
        name=f.getBestCmap().get(ord(c),'.notdef');glyphs=f.getGlyphSet();pen=SVGPathPen(glyphs)
        glyphs[name].draw(TransformPen(pen,(sc,0,0,-sc,x,y)))
        if pen.getCommands():ET.SubElement(group,NS+'path',{'d':pen.getCommands()})
        x+=f['hmtx'][name][0]*sc+spacing;previous=c
    return group

system=json.loads((ROOT/'templates/motion-system.json').read_text())
for role in system['roles']:
    svg=subprocess.check_output(['node',str(ROOT/'scripts/render-motion-frame.mjs'),role['id']],text=True)
    root=ET.fromstring(svg)
    for parent in list(root.iter()):
        for index,child in enumerate(list(parent)):
            if child.tag==NS+'text':parent.remove(child);parent.insert(index,outline(child))
    assert not list(root.iter(NS+'text'))
    content=ET.tostring(root,encoding='unicode')+'\n'
    (OUT/(role['id']+'.svg')).write_text(content)
    if role['id']=='chapter':(ROOT/'assets/templates/chapter-title.svg').write_text(content)
print('Built five portable outlined motion stills and the shared chapter template.')
