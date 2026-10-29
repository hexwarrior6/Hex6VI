"""Validate compiled font coverage, metadata, bounds and packaged files."""
from pathlib import Path
import json
import zipfile
import math
import string
from fontTools.ttLib import TTFont

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/fonts/hex6-sans'
manifest=json.loads((OUT/'specimen.json').read_text())
shapes=set()
for entry in manifest['weights']:
    style,weight=entry['style'],entry['weight']
    ttf=TTFont(OUT/f'Hex6Sans-{style}.ttf')
    web=TTFont(OUT/f'Hex6Sans-{style}.woff2')
    cmap=ttf.getBestCmap()
    assert cmap==web.getBestCmap()
    assert len(cmap)==104 and all(c in cmap for c in range(32,127))
    assert ttf['name'].getDebugName(1)=='Hex6 Sans'
    assert ttf['OS/2'].usWeightClass==weight
    for code,name in cmap.items():
        glyph=ttf['glyf'][name]
        if code not in [32,160]:assert glyph.numberOfContours>0,(style,code)
        if glyph.numberOfContours:
            assert glyph.yMax<=950 and glyph.yMin>=-300,(style,name,glyph.yMin,glyph.yMax)
            assert glyph.xMin>=0 and glyph.xMax<=ttf['hmtx'][name][0],(style,name,glyph.xMin,glyph.xMax)
            if chr(code) in string.ascii_letters+string.digits:
                assert all(flag&1 for flag in glyph.flags),(style,name,'unexpected curved segment')
                start=0
                for end in glyph.endPtsOfContours:
                    points=list(glyph.coordinates[start:end+1]);start=end+1
                    shortest=min(math.dist(a,b) for a,b in zip(points,points[1:]+points[:1]))
                    assert shortest>=12,(style,name,'micro edge',shortest)
                left,right=manifest.get('spacingMargins',{}).get(chr(code),[35,35])
                assert glyph.xMin==left and ttf['hmtx'][name][0]-glyph.xMax==right,(style,name,'incorrect optical margins')
    for char in 'UuWwXx':
        assert ttf['glyf'][cmap[ord(char)]].numberOfContours==1,(style,char,'disconnected stroke')
    assert not ttf['post'].isFixedPitch
    assert len(set(a for a,l in ttf['hmtx'].metrics.values()))>20
    shapes.add(bytes(ttf['glyf'][cmap[ord('H')]].compile(ttf['glyf'])))
    print(f'{style}: 104 characters; metadata, TTF/WOFF2 coverage and outline bounds valid')
assert len(shapes)==5
with zipfile.ZipFile(OUT/'Hex6Sans-family.zip') as archive:
    assert archive.testzip() is None
    for name in manifest['files']:
        assert archive.read(name)==(OUT/name).read_bytes()
print('Five distinct weights and complete ZIP verified.')

# Sample compiled vertical stems, away from crossbars and terminal cuts.
from shapely.geometry import Polygon,LineString
font=TTFont(OUT/'Hex6Sans-Regular.ttf')
for char,y,expected in [('H',550,165),('U',450,165),('n',300,160),('u',300,160)]:
    glyph=font['glyf'][font.getBestCmap()[ord(char)]];outline=Polygon();start=0
    for end in glyph.endPtsOfContours:
        outline=outline.symmetric_difference(Polygon(glyph.coordinates[start:end+1]));start=end+1
    measured=outline.intersection(LineString([(glyph.xMin-5,y),(glyph.xMin+220,y)])).length
    assert abs(measured-expected)<=1,(char,'stem thickness',measured)
assert len({font['hmtx'][font.getBestCmap()[ord(c)]][0] for c in 'Uuwmnix'})>4
print('Sampled H/U/n/u stems retain intended weight; proportional widths remain distinct.')
