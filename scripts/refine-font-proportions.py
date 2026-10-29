"""Optically fit the accepted proportional silhouettes, retaining edge stems.

Run after refine-font-outlines.py only when intentionally regenerating masters.
Normal font builds consume the saved outlines.json directly.
"""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'assets/fonts/hex6-sans/outlines.json'
d=json.loads(p.read_text())
if d.get('version')=='1.1.2':
    print('Optical width corrections already applied.');raise SystemExit
assert d['version']=='1.1.1','Apply to the accepted 1.1.1 construction only.'
# Individual decisions from the complete alphabet proof, with Oxanium as a
# relative-width reference. Do not copy its widths or glyph outlines wholesale.
targets={'A':950,'B':815,'C':790,'D':815,'E':765,'F':750,'G':815,'H':810,'K':800,'L':710,'N':790,'O':815,'P':790,'Q':835,'R':815,'S':775,'T':835,'U':730,'V':890,'W':1080,'X':815,'Z':790,
         'a':610,'b':620,'c':585,'d':620,'e':620,'g':620,'h':610,'k':610,'n':610,'o':620,'p':620,'q':610,'r':435,'s':600,'u':565,'v':675,'w':890,'x':665,'y':620,'z':610}
changes={}
for c,target in targets.items():
    g=d['glyphs'][c];old=g['width']
    if c in 'Ww':
        top,height=(0,700) if c=='W' else (200,500)
        terminal=180 if c=='W' else 172
        # Redraw the existing zigzag with retained terminal stroke widths.
        # A horizontal squeeze would also thin every oblique stroke.
        pts=[(0,0),(terminal,0),(.255*target,height*5/7),(.42*target,0),(.58*target,0),(.745*target,height*5/7),(target-terminal,0),(target,0),(.805*target,height),(.62*target,height),(.5*target,height*3/7),(.38*target,height),(.195*target,height)]
        g['contours']=[[[round(x,3),round(top+y,3)] for x,y in pts]]
    elif c=='U':
        # Preserve the inclined tops and single bottom chamfers, with stems
        # matched more closely to the accepted H instead of thickening on fit.
        pts=[(0,75),(165,0),(165,555),(target-165,555),(target-165,75),(target,0),(target,605),(target-95,700),(95,700),(0,605)]
        g['contours']=[[[x,y] for x,y in pts]]
    else:
        # Translate the two edge zones intact; absorb width changes in the
        # interior. This retains 160-unit stems instead of thinning the letter.
        edge=160;delta=target-old
        def fit(x):
            if x<=edge:return x
            if x>=old-edge:return x+delta
            return edge+(x-edge)*(target-2*edge)/(old-2*edge)
        g['contours']=[[[round(fit(x),3),y] for x,y in ring] for ring in g['contours']]
    g['width']=target;changes[c]={'before':old,'after':target}
# Optical margins: open or diagonal edges need less added white space than
# full-height upright strokes. These are project-specific starting values.
spacing={c:[35,35] for c in d['glyphs']}
for c in 'AVWXYvwxy':spacing[c]=[25,25]
for c in 'COQoc':spacing[c]=[28,28]
for c in 'EFPT':spacing[c]=[35,24]
for c in 'cefr':spacing[c]=[30,22]
for c in 'ilI':spacing[c]=[42,42]
d['spacing']=spacing
d['version']='1.1.2';d['proportionCorrections']=changes
d['refinement']+=' Optical proportional-width corrections against Oxanium: retained silhouettes, edge stems and individual margins; no fixed character grid.'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(f'Optically fitted {len(changes)} glyphs; remaining characters retain their masters.')
