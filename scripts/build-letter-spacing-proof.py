"""Measure all 52x52 letter pairs and build a native-font review matrix."""
from pathlib import Path
import csv,html,json,string
from fontTools.ttLib import TTFont
from shapely.geometry import Polygon,LineString
from shapely.affinity import translate
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/fonts/hex6-sans'
f=TTFont(OUT/'Hex6Sans-Regular.ttf');manifest=json.loads((OUT/'specimen.json').read_text());source=json.loads((OUT/'outlines.json').read_text())
letters=string.ascii_uppercase+string.ascii_lowercase
current=manifest['kerningPairs'];previous=source['pairSpacingReview']['previousPairs']
shapes={};profiles={};advances={}
for c in letters:
    name=f.getBestCmap()[ord(c)];g=f['glyf'][name];shape=Polygon();start=0
    for end in g.endPtsOfContours:shape=shape.symmetric_difference(Polygon(g.coordinates[start:end+1]));start=end+1
    shapes[c]=shape;advances[c]=f['hmtx'][name][0];profiles[c]=[]
    for y in range(80,461,20):
        cut=shape.intersection(LineString([(-500,y),(2000,y)]))
        profiles[c].append(cut.bounds if not cut.is_empty else None)
def measures(a,b,k):
    distance=shapes[a].distance(translate(shapes[b],xoff=advances[a]+k))
    gaps=[advances[a]+k+y[0]-x[2] for x,y in zip(profiles[a],profiles[b]) if x and y]
    return round(distance,3),round(sum(gaps)/len(gaps),3)
rows=[]
for a in letters:
    for b in letters:
        pair=a+b;before=previous.get(pair,0);after=current.get(pair,0)
        old_gap,old_body=measures(a,b,before);gap,body=measures(a,b,after)
        assert gap>10,(pair,'ink collision',gap)
        rows.append({'pair':pair,'beforeKerning':before,'kerning':after,'beforeInkClearance':old_gap,'inkClearance':gap,'beforeBodyGapMean':old_body,'bodyGapMean':body,'changed':before!=after})
with (OUT/'pair-spacing-audit.csv').open('w',newline='') as file:
    writer=csv.DictWriter(file,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
lookup={r['pair']:r for r in rows}
def pairs(values):return '<div class="examples">'+''.join(f'<span>{html.escape(s)}</span>' for s in values)+'</div>'
parts=['''<!doctype html><html lang="zh-CN"><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hex6 Regular · 字母组合检查</title><style>
@font-face{font-family:Hex6Proof;src:url('Hex6Sans-Regular.woff2') format('woff2');font-weight:400}*{box-sizing:border-box}body{margin:0;padding:32px;color:#080b0c;background:#f7f5ef;font:14px/1.7 system-ui,sans-serif}main{max-width:1800px;margin:auto}h1{font-size:24px;margin:0 0 12px}h2{font-size:18px;margin:30px 0 12px}p{max-width:75em;color:#64665f}a{color:#a7471f}nav{display:flex;gap:24px;flex-wrap:wrap}.examples{display:flex;flex-wrap:wrap;gap:16px 30px;margin:18px 0;font:400 38px/1.8 Hex6Proof;font-synthesis:none;font-kerning:normal}.examples span{white-space:normal;max-width:100%;overflow-wrap:anywhere}.matrix{overflow:auto;max-height:780px;border:1px solid #d9d6cd}table{border-collapse:separate;border-spacing:0;width:max-content}th,td{min-width:68px;height:48px;text-align:center;border-right:1px solid #e5e2da;border-bottom:1px solid #e5e2da;padding:4px}td{font:400 24px/1.4 Hex6Proof;font-kerning:normal;font-synthesis:none}th{background:#eeebe4;position:sticky;top:0;font:12px system-ui;z-index:1}tbody th{left:0;z-index:2}thead th:first-child{left:0;z-index:3}.changed{color:#b44920;background:#fff0e7}td.j-pair{box-shadow:inset 0 0 0 1px #d9a38b}@media(max-width:600px){body{padding:20px}.examples{font-size:30px}}
</style><main><h1>Hex6 Sans Regular · 两两字母组合</h1><p>52 × 52，共 2,704 组，包含重复字母。橙色为本轮调整，描边标出含 j 的组合。下伸钩需要空间，jj、gj、yj 等不强行压到相同数值。各矩阵可横向、纵向滚动。<a href="pair-spacing-audit.csv" download>下载完整测量表 CSV</a></p><nav><a href="#focus">j 组合</a><a href="#lower">小写 → 小写</a><a href="#upper">大写 → 大写</a><a href="#mixed">大写 → 小写</a><a href="#reverse">小写 → 大写</a></nav><section id="focus"><h2>重点组合与实际单词</h2>''']
parts.append(pairs(['ij ji ii jj il li','aj ja nj jn rj jr','gj jg pj jp qj jq yj jy','Projects / Enjoy / Adjust','Object / Major / Hajj','ijji / jijiji / fjord / bijou']))
parts.append(pairs([c+'j' for c in letters]));parts.append(pairs(['j'+c for c in letters]));parts.append('</section>')
for ident,title,left,right in [('lower','小写 → 小写',string.ascii_lowercase,string.ascii_lowercase),('upper','大写 → 大写',string.ascii_uppercase,string.ascii_uppercase),('mixed','大写 → 小写',string.ascii_uppercase,string.ascii_lowercase),('reverse','小写 → 大写',string.ascii_lowercase,string.ascii_uppercase)]:
    parts.append(f'<section id="{ident}"><h2>{title}</h2><div class="matrix"><table><thead><tr><th>前 / 后</th>'+''.join(f'<th>{c}</th>' for c in right)+'</tr></thead><tbody>')
    for a in left:
        parts.append(f'<tr><th>{a}</th>')
        for b in right:
            pair=a+b;r=lookup[pair];classes=('changed ' if r['changed'] else '')+('j-pair' if 'j' in pair else '')
            parts.append(f'<td class="{classes}" title="{pair} · kerning {r["kerning"]} · 最小留白 {r["inkClearance"]}">{pair}</td>')
        parts.append('</tr>')
    parts.append('</tbody></table></div></section>')
parts.append('</main></html>')
(OUT/'letter-pairs.html').write_text(''.join(parts))
print(f'Measured {len(rows)} letter pairs; {sum(r["changed"] for r in rows)} corrections; no ink collisions. Built native-font matrices and CSV.')
