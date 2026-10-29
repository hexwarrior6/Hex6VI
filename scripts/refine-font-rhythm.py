"""Repair diagonal weight and mixed-case rhythm on the accepted 1.1.2 master."""
from pathlib import Path
import json
from shapely.geometry import LineString,box
from shapely.geometry.polygon import orient
ROOT=Path(__file__).resolve().parents[1];p=ROOT/'assets/fonts/hex6-sans/outlines.json'
d=json.loads(p.read_text())
if d['version']=='1.1.3':raise SystemExit('Rhythm corrections already applied.')
assert d['version']=='1.1.2'
def contours(shape):
    result=[]
    for poly in [shape] if shape.geom_type=='Polygon' else shape.geoms:
        poly=orient(poly,sign=1)
        result.append([[round(x,3),round(y,3)] for x,y in list(poly.exterior.coords)[:-1]])
        result.extend([[[round(x,3),round(y,3)] for x,y in list(r.coords)[:-1]] for r in poly.interiors])
    return result
d['strokeSkeletons']={}
for c,t in [('w',142),('W',160),('x',150)]:
    g=d['glyphs'][c];w=g['width'];top=0 if c.isupper() else 200;bottom=700
    if c in 'wW':
        # Constant perpendicular thickness on each straight leg. Extend the
        # terminals beyond the cap line and clip deliberately to flat ends.
        height=bottom-top
        lines=[[(55,top-90),(w*.25,bottom-50),(w*.5-40,top+t/2),(w*.5+40,top+t/2),(w*.75,bottom-50),(w-55,top-90)]]
    else:
        lines=[[(25,top-70),(w-25,bottom+70)],[(w-25,top-70),(25,bottom+70)]]
    shapes=[LineString(line).buffer(t/2,cap_style='flat',join_style='mitre',mitre_limit=3) for line in lines]
    shape=shapes[0]
    for part in shapes[1:]:shape=shape.union(part)
    shape=shape.intersection(box(0,top,w,bottom))
    g['contours']=contours(shape)
    d['strokeSkeletons'][c]={'paths':lines,'perpendicularThickness':t,'clip':[0,top,w,bottom]}
d['opticalOffsets']={c:-3 for c in 'abcdefghijklmnopqrstuvyz'}
d['version']='1.1.3'
d['refinement']+=' Constant-width W/w diagonals and stronger x; slight lowercase optical reduction for mixed-case balance.'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('Rebuilt W/w/x with constant perpendicular strokes; recorded lowercase optical compensation.')
