"""Match mature symbol outlines optically to Hex6, retaining curved geometry."""
from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]/'assets/fonts/hex6-sans/outlines.json';d=json.loads(p.read_text())
if d['version']=='1.1.7':raise SystemExit('Symbol optical calibration already applied.')
assert d['version']=='1.1.6'
r=d['symbolReference']
r['weights']={'Light':300,'Regular':700,'Medium':750,'Bold':800,'ExtraBold':800}
r['embolden']={'Light':0,'Regular':8,'Medium':11,'Bold':13,'ExtraBold':22}
r['dense']={'characters':'%&@#$*','weights':{'Light':300,'Regular':650,'Medium':700,'Bold':750,'ExtraBold':800},'embolden':{'Light':0,'Regular':0,'Medium':0,'Bold':0,'ExtraBold':0}}
r['mode']='Native variable outlines with optical weight matching; curve-preserving expansion for open symbols; original margins and exact mirrored pairs.'
for c,g in d['glyphs'].items():
    if g['source']=='ofl-oxanium-symbol':g.pop('width',None);d['spacing'].pop(c,None)
d['version']='1.1.7';p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('Recorded per-weight open/dense symbol profiles with curved outline compensation.')
