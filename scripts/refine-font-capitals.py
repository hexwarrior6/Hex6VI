"""Apply restrained capital weight correction to the accepted 1.1.3 master."""
from pathlib import Path
import json,string
p=Path(__file__).resolve().parents[1]/'assets/fonts/hex6-sans/outlines.json'
d=json.loads(p.read_text())
if d['version']=='1.1.4':raise SystemExit('Capital correction already applied.')
assert d['version']=='1.1.3'
d['opticalOffsets'].update({c:-4 for c in string.ascii_uppercase})
d['version']='1.1.4'
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('Recorded a four-unit inward capital correction; lowercase masters unchanged.')
