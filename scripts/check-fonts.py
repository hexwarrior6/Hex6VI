"""Validate compiled outlines, sampled stroke thickness, pitch and archives."""
from pathlib import Path
import json,zipfile,math,string
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon,LineString

ROOT=Path(__file__).resolve().parents[1]
rules=json.loads((ROOT/'assets/fonts/design-rules.json').read_text())

def shape(font,name):
    glyph=font['glyf'][name];start=0;result=Polygon()
    for end in glyph.endPtsOfContours:
        ring=Polygon(glyph.coordinates[start:end+1]);start=end+1
        result=result.symmetric_difference(ring)
    return result

for directory,prefix in [('hex6-sans','Hex6Sans'),('hex6-mono','Hex6Mono')]:
    out=ROOT/'assets/fonts'/directory
    manifest=json.loads((out/'specimen.json').read_text())
    source=json.loads((out/'outlines.json').read_text())
    mono=directory.endswith('mono');shapes=set()
    for entry in manifest['weights']:
        style,weight=entry['style'],entry['weight']
        ttf=TTFont(out/f'{prefix}-{style}.ttf');web=TTFont(out/f'{prefix}-{style}.woff2')
        cmap=ttf.getBestCmap()
        assert cmap==web.getBestCmap()
        assert len(cmap)==104 and all(c in cmap for c in range(32,127))
        assert ttf['name'].getDebugName(1)==manifest['family']
        assert ttf['OS/2'].usWeightClass==weight
        assert ttf['OS/2'].sxHeight==540 and ttf['OS/2'].sCapHeight==700
        if mono:
            assert {advance for advance,lsb in ttf['hmtx'].metrics.values()}=={720}
            assert ttf['post'].isFixedPitch==1 and 'GPOS' not in ttf and 'kern' not in ttf
        else:assert len({a for a,l in ttf['hmtx'].metrics.values()})>10
        for code,name in cmap.items():
            glyph=ttf['glyf'][name]
            if code not in [32,160]:assert glyph.numberOfContours>0,(style,code)
            if not glyph.numberOfContours:continue
            assert glyph.yMax<=950 and glyph.yMin>=-300,(style,name,'vertical bounds')
            assert glyph.xMin>=0 and glyph.xMax<=ttf['hmtx'][name][0],(style,name,'horizontal bounds')
            if chr(code) in string.ascii_letters+string.digits:
                assert all(flag&1 for flag in glyph.flags),(style,name,'unexpected curve')
                start=0
                for end in glyph.endPtsOfContours:
                    points=list(glyph.coordinates[start:end+1]);start=end+1
                    assert min(math.dist(a,b) for a,b in zip(points,points[1:]+points[:1]))>=12,(style,name,'micro edge')
                right=ttf['hmtx'][name][0]-glyph.xMax
                assert abs(glyph.xMin-right)<=1 if mono else glyph.xMin==right==40
        # Measure actual compiled H's left stem and middle horizontal bar.
        g=ttf['glyf'][cmap[ord('H')]];outline=shape(ttf,cmap[ord('H')])
        assert abs(outline.intersection(LineString([(g.xMin-5,100),(g.xMin+entry['vertical']+5,100)])).length-entry['vertical'])<=1
        center=(g.xMin+g.xMax)/2
        assert abs(outline.intersection(LineString([(center,250),(center,450)])).length-entry['horizontal'])<=1
        # X thickness is sampled normal to its diagonal away from the crossing.
        master=source['masters'][style]['X'];w=master['width'];d=entry['diagonal']
        rawmin=min(x for ring in master['contours'] for x,y in ring)
        gx=ttf['glyf'][cmap[ord('X')]];offset=gx.xMin-rawmin
        t=.13;cx=d/2+(w-d)*t+offset;cy=700-700*t
        length=math.hypot(w-d,700);nx=700/length;ny=(w-d)/length
        probe=LineString([(cx-nx*200,cy-ny*200),(cx+nx*200,cy+ny*200)])
        assert abs(shape(ttf,cmap[ord('X')]).intersection(probe).length-d)<3,(directory,style,'diagonal thickness')
        shapes.add(bytes(ttf['glyf'][cmap[ord('H')]].compile(ttf['glyf'])))
        print(f'{manifest["family"]} {style}: coverage, bounds, pitch, clean edges and sampled stem/bar/X weights pass')
    assert len(shapes)==5
    with zipfile.ZipFile(out/f'{prefix}-family.zip') as archive:
        assert archive.testzip() is None
        for name in manifest['files']:assert archive.read(name)==(out/name).read_bytes()
print('Both families: ten distinct styles and complete archives verified.')
