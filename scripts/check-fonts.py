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
                assert glyph.xMin==35 and ttf['hmtx'][name][0]-glyph.xMax==35,(style,name,'unbalanced sidebearings')
    shapes.add(bytes(ttf['glyf'][cmap[ord('H')]].compile(ttf['glyf'])))
    print(f'{style}: 104 characters; metadata, TTF/WOFF2 coverage and outline bounds valid')
assert len(shapes)==5
with zipfile.ZipFile(OUT/'Hex6Sans-family.zip') as archive:
    assert archive.testzip() is None
    for name in manifest['files']:
        assert archive.read(name)==(OUT/name).read_bytes()
print('Five distinct weights and complete ZIP verified.')
