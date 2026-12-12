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
assert [(w['style'],w['weight']) for w in manifest['weights']]==[('Regular',400)]
assert {p.name for p in OUT.glob('Hex6Sans-*.ttf')}=={'Hex6Sans-Regular.ttf'}
assert {p.name for p in OUT.glob('Hex6Sans-*.woff2')}=={'Hex6Sans-Regular.woff2'}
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
    for face in (ttf,web):
        f=face['glyf'][cmap[ord('f')]]
        upright=face['glyf'][cmap[ord('l')]]
        assert (f.yMin,f.yMax)==(upright.yMin,upright.yMax)
        assert sum(y==f.yMin for x,y in f.coordinates)==2, 'f must sit flat on the baseline'
    for char in 'UuWwXx':
        assert ttf['glyf'][cmap[ord(char)]].numberOfContours==1,(style,char,'disconnected stroke')
    assert not ttf['post'].isFixedPitch
    assert len(set(a for a,l in ttf['hmtx'].metrics.values()))>20
    shapes.add(bytes(ttf['glyf'][cmap[ord('H')]].compile(ttf['glyf'])))
    print(f'{style}: 104 characters; metadata, TTF/WOFF2 coverage and outline bounds valid')
assert len(shapes)==1
with zipfile.ZipFile(OUT/'Hex6Sans-Regular.zip') as archive:
    assert archive.testzip() is None
    assert set(archive.namelist())==set(manifest['files']+['specimen.svg','OFL-Oxanium.txt','README.txt'])
    for name in manifest['files']:
        assert archive.read(name)==(OUT/name).read_bytes()
print('Regular-only font and complete ZIP verified.')

# Sample compiled vertical stems, away from crossbars and terminal cuts.
from shapely.geometry import Polygon,LineString
font=TTFont(OUT/'Hex6Sans-Regular.ttf')
for char,y,expected in [('H',550,157),('O',350,157),('N',180,157),('D',350,157),('U',450,157),('n',300,154),('u',300,154)]:
    glyph=font['glyf'][font.getBestCmap()[ord(char)]];outline=Polygon();start=0
    for end in glyph.endPtsOfContours:
        outline=outline.symmetric_difference(Polygon(glyph.coordinates[start:end+1]));start=end+1
    measured=outline.intersection(LineString([(glyph.xMin-5,y),(glyph.xMin+220,y)])).length
    assert abs(measured-expected)<=1,(char,'stem thickness',measured)
assert len({font['hmtx'][font.getBestCmap()[ord(c)]][0] for c in 'Uuwmnix'})>4
print('Sampled H/O/N/D/U/n/u stems retain intended weight; proportional widths remain distinct.')

# Measure perpendicular thickness on separate portions of the compiled legs.
source=json.loads((OUT/'outlines.json').read_text())
for char in 'wWx':
    spec=source['strokeSkeletons'][char];path=spec['paths'][0]
    a,b=path[0],path[1];dx,dy=b[0]-a[0],b[1]-a[1];length=math.hypot(dx,dy)
    glyph=font['glyf'][font.getBestCmap()[ord(char)]];outline=Polygon();start=0
    for end in glyph.endPtsOfContours:
        outline=outline.symmetric_difference(Polygon(glyph.coordinates[start:end+1]));start=end+1
    raw_min=min(x for ring in source['glyphs'][char]['contours'] for x,y in ring)
    offset=glyph.xMin-raw_min;thickness=spec['perpendicularThickness']+2*source.get('opticalOffsets',{}).get(char,0)
    for t in ([.25,.75] if char=='x' else [.35,.55]):
        cx=a[0]+dx*t+offset;cy=700-(a[1]+dy*t);nx=dy/length;ny=dx/length
        extent=thickness/2+8
        measured=outline.intersection(LineString([(cx-nx*extent,cy-ny*extent),(cx+nx*extent,cy+ny*extent)])).length
        assert abs(measured-thickness)<3,(char,t,'uneven diagonal',measured,thickness)
assert manifest['kerningPairs']['Yo']==-130
assert all('Y'+c in manifest['kerningPairs'] for c in string.ascii_lowercase)
print('W/w/x diagonal thickness sampled at two positions; Yo spacing correction verified.')

# Check actual ink separation, not just bounding-box or advance differences.
from shapely.affinity import translate
for entry in manifest['weights']:
    f=TTFont(OUT/f'Hex6Sans-{entry["style"]}.ttf')
    def ink(char):
        glyph=f['glyf'][f.getBestCmap()[ord(char)]];result=Polygon();start=0
        for end in glyph.endPtsOfContours:
            result=result.symmetric_difference(Polygon(glyph.coordinates[start:end+1]));start=end+1
        return result
    for pair in ['HA']+['Y'+c for c in string.ascii_letters+string.digits+string.punctuation]:
        left,right=pair;advance=f['hmtx'][f.getBestCmap()[ord(left)]][0]+manifest['kerningPairs'].get(pair,0)
        gap=ink(left).distance(translate(ink(right),xoff=advance))
        assert gap>10,(entry['style'],pair,'ink collision')
        if pair in ['Yy','Yv','Yc','Yu','Ye','Yo']:assert 100<=gap<=115,(pair,'inconsistent middle spacing',gap)
print('HA and 94 Y combinations verified; six requested pairs have intermediate ink clearance.')

# Mature symbol outlines retain quadratic curves and native spacing. Compare
# the compiled geometry/metrics against the source at the chosen weight.
from fontTools.varLib.instancer import instantiateVariableFont
symbols=[c for c in manifest['characters'] if not c.isalnum() and not c.isspace()]
assert len(symbols)==40
reference=manifest['symbolReference'];closing=dict((b,a) for a,b in manifest['symbolMirrorPairs'])
pipe_widths=[]
for entry in manifest['weights']:
    f=TTFont(OUT/f'Hex6Sans-{entry["style"]}.ttf')
    profiles=[reference,reference['dense']]
    refs={w:instantiateVariableFont(TTFont(ROOT/reference['font']),{'wght':w},inplace=True) for w in {p['weights'][entry['style']] for p in profiles}}
    for c in symbols:
        g=f['glyf'][f.getBestCmap()[ord(c)]]
        assert g.numberOfContours>0 and any(flag&1 for flag in g.flags)
        profile=reference['dense'] if c in reference['dense']['characters'] else reference
        expansion=profile['embolden'][entry['style']]
        ref=refs[profile['weights'][entry['style']]]
        rc=closing.get(c,c);name=ref.getBestCmap()[ord(rc)];rg=ref['glyf'][name]
        expected_advance=round(ref['hmtx'][name][0]*reference['scale']+2*expansion)
        assert f['hmtx'][f.getBestCmap()[ord(c)]][0]==expected_advance,(entry['style'],c,'reference spacing')
        if not rg.isComposite():
            base_width=(rg.xMax-rg.xMin)*reference['scale']
            actual=g.xMax-g.xMin
            if not expansion:assert abs(actual-base_width)<=2,(entry['style'],c,'reference width')
            else:assert base_width+expansion-2<=actual<=base_width+5*expansion+3,(entry['style'],c,'optical expansion')
            assert g.numberOfContours==rg.numberOfContours,(entry['style'],c,'closed counter or joined marks')
    for a,b in manifest['symbolMirrorPairs']:
        left=f['glyf'][f.getBestCmap()[ord(a)]];right=f['glyf'][f.getBestCmap()[ord(b)]]
        start=0;points=[];flags=[]
        for end in left.endPtsOfContours:
            points.extend((left.xMin+left.xMax-x,y) for x,y in reversed(left.coordinates[start:end+1]))
            flags.extend(reversed(left.flags[start:end+1]));start=end+1
        assert points==list(right.coordinates) and flags==list(right.flags),(entry['style'],a+b,'mirror curve')
        assert f['hmtx'][f.getBestCmap()[ord(a)]]==f['hmtx'][f.getBestCmap()[ord(b)]],(a,b,'paired metrics')
    pipe=f['glyf'][f.getBestCmap()[ord('|')]];pipe_widths.append(pipe.xMax-pipe.xMin)
    h=ink('H');left=h.bounds[0];stem=h.intersection(LineString([(left-5,550),(left+300,550)])).length
    assert .87<=(pipe.xMax-pipe.xMin)/stem<=.93,(entry['style'],'symbol/letter weight mismatch',pipe.xMax-pipe.xMin,stem)
    zero=f['glyf'][f.getBestCmap()[ord('0')]];letter=f['glyf'][f.getBestCmap()[ord('O')]]
    assert zero.numberOfContours==3 and letter.numberOfContours==2,(entry['style'],'zero mark')
    start=0;areas=[]
    for end in zero.endPtsOfContours:
        ring=Polygon(zero.coordinates[start:end+1]);areas.append(ring);start=end+1
    dot=min(areas,key=lambda r:r.area);expected=manifest['zeroMark']['sizes'][entry['style']]
    assert dot.bounds[2]-dot.bounds[0]==dot.bounds[3]-dot.bounds[1]==expected
    assert abs(dot.centroid.y-350)<=1
    assert abs(dot.centroid.x-(zero.xMin+zero.xMax)/2)<=1
    assert (zero.xMax-zero.xMin)<.95*(letter.xMax-letter.xMin)
assert pipe_widths==sorted(set(pipe_widths))
print('All 40 symbols retain reference topology and mirror curves; symbol stems track Regular letter weight; dotted 0 remains distinct from O.')

# Full alphabet Cartesian-product regression, including repeated letters.
profiles={};shapes={};advances={}
for char in string.ascii_letters:
    shape=ink(char);shapes[char]=shape
    advances[char]=font['hmtx'][font.getBestCmap()[ord(char)]][0]
    profiles[char]=[]
    for y in range(80,461,20):
        cut=shape.intersection(LineString([(-500,y),(2000,y)]))
        profiles[char].append(cut.bounds if not cut.is_empty else None)
rows=[]
for a in string.ascii_letters:
    for b in string.ascii_letters:
        offset=advances[a]+manifest['kerningPairs'].get(a+b,0)
        gaps=[offset+y[0]-x[2] for x,y in zip(profiles[a],profiles[b]) if x and y]
        rows.append({'pair':a+b,'inkClearance':shapes[a].distance(translate(shapes[b],xoff=offset)),'bodyGapMean':sum(gaps)/len(gaps)})
assert len(rows)==52*52 and len({r['pair'] for r in rows})==52*52
assert all(float(r['inkClearance'])>10 for r in rows)
lookup={r['pair']:r for r in rows}
for pair in ['AV','VA','AT','TA','WA','AY','YA','FA','LT','LV']:
    assert 75<=lookup[pair]['inkClearance']<=130,(pair,lookup[pair])
assert 55<=lookup['HA']['inkClearance']<=75
assert 85<=float(lookup['ij']['bodyGapMean'])<=100
assert 80<=float(lookup['ji']['bodyGapMean'])<=95
for pair in ['gj','jj','qj','yj','Qj']:assert float(lookup[pair]['inkClearance'])>=50
for char in string.ascii_lowercase:
    pair='Y'+char
    assert manifest['kerningPairs'][pair]==manifest['pairSpacingReview']['previousPairs'].get(pair,0)
print('All 2,704 letter pairs measured without collisions; ij/ji rhythm and descender-hook exceptions verified; Y corrections retained.')
