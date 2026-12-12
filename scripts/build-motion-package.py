"""Bundle the dependency-free preview, frame engine and Remotion adapter."""
from pathlib import Path
import zipfile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/motion/Hex6-Motion.zip'
SITE='platforms/web/site'
preview_dependencies=('motion.js', 'motion.css', 'styles.css', 'reader-ui.js', 'reader-ui.css')
files=[f'{SITE}/{name}' for name in preview_dependencies]
files += ['platforms/web/components/tokens.css']
runtime = ROOT/'platforms/web/components/cut-frost'
if not (runtime/'index.js').is_file():
    raise FileNotFoundError('Run npm ci && npm run assets:ui-web before packaging')
files += [str(p.relative_to(ROOT)) for p in sorted(runtime.iterdir()) if p.suffix in ('.css', '.js')]
files += ['motion/artwork.js','tokens/brand.json','templates/motion-system.json',
       'docs/MOTION.md','remotion/README.md','remotion/Hex6Motion.js','remotion/Compositions.js','remotion/copy-assets.mjs',
       'assets/photos/mountain-road.jpg','assets/photos/sources.json',
       'assets/fonts/smiley-sans/SmileySans-Oblique.woff2','assets/fonts/smiley-sans/OFL.txt',
       'assets/fonts/hex6-sans/Hex6Sans-Regular.woff2','assets/fonts/hex6-sans/OFL-Oxanium.txt']
files += [str(p.relative_to(ROOT)) for p in sorted((ROOT/'assets/marks').glob('*.svg'))]
files += [str(p.relative_to(ROOT)) for p in sorted((ROOT/'assets/motion/stills').glob('*.svg'))]
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED) as z:
    def add(name,data):
        info=zipfile.ZipInfo(name);info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16;z.writestr(info,data)
    for name in files:add(name,(ROOT/name).read_bytes())
    preview=(ROOT/SITE/'motion-preview.html').read_text().replace('../../../','./')
    preview=preview.replace('../components/', './platforms/web/components/')
    for name in preview_dependencies:
        preview=preview.replace(f'./{name}', f'./{SITE}/{name}')
    preview=preview.replace('<a class="back" href="./index.html#motion">← Hex6 视觉手册</a>','<a class="back" href="docs/MOTION.md">动态使用规范 ↗</a>')
    add('index.html',preview.encode())
    add('README.txt',b'Hex6 Motion Kit\nServe this directory with python3 -m http.server 8000, then open http://localhost:8000.\nRemotion integration: remotion/README.md. Design rules: docs/MOTION.md.\nThe kit includes source, assets and still SVGs, not an installed Remotion project or rendered video.\n')
print(f'Built {OUT.name} with five role stills, deterministic frame source and Remotion adapter.')
