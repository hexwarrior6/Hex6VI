"""Configure OFL Oxanium-derived symbols and a distinct dotted zero."""
from pathlib import Path
import json,string
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.boundsPen import BoundsPen
ROOT=Path(__file__).resolve().parents[1];p=ROOT/'assets/fonts/hex6-sans/outlines.json';d=json.loads(p.read_text())
if d['version']=='1.1.6':raise SystemExit('Reference symbols already configured.')
assert d['version']=='1.1.5'
ref='assets/fonts/oxanium/Oxanium-Variable.ttf'
weights={'Light':300,'Regular':550,'Medium':600,'Bold':700,'ExtraBold':800}
f=instantiateVariableFont(TTFont(ROOT/ref),{'wght':550},inplace=True)
size=700/f['OS/2'].sCapHeight
for c in string.punctuation+'–—‘’“”·•':
    glyphs=f.getGlyphSet();name=f.getBestCmap()[ord(c)];pen=BoundsPen(glyphs);glyphs[name].draw(pen)
    d['glyphs'][c]={'width':round((pen.bounds[2]-pen.bounds[0])*size,3),'contours':[],'source':'ofl-oxanium-symbol','referenceCodepoint':ord(c)}
    g=f['glyf'][name];left=round(f['hmtx'][name][1]*size);right=round(f['hmtx'][name][0]*size)-round(g.xMax*size)
    d['spacing'][c]=[left,right]
d.pop('symbolMasters',None);d.pop('symbolStrokeWeights',None)
d['symbolReference']={'font':ref,'family':'Oxanium','weights':weights,'capHeight':700,'license':'assets/fonts/oxanium/OFL.txt','scale':size,'mode':'decomposed quadratic outlines, uniform scale, original optical spacing; paired glyphs mirrored after rounding'}
d['zeroMark']={'kind':'center-dot','sizes':{'Light':50,'Regular':90,'Medium':96,'Bold':104,'ExtraBold':112}}
d['version']='1.1.6'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
(ROOT/'assets/fonts/hex6-sans/OFL-Oxanium.txt').write_bytes((ROOT/'assets/fonts/oxanium/OFL.txt').read_bytes())
print('Configured mature Oxanium symbol outlines and dotted zero; letter masters unchanged.')
