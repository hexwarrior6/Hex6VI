import { chineseSpecimen, latinSpecimen, initializeTypography } from "./typography.js";
import { createWatermarkPainter } from "./watermark.js";
const $ = (s, root = document) => root.querySelector(s);
const chapters = [
  ['cover', '序章', 'The explorer'], ['identity', '标识系统', 'Identity'],
  ['color', '色彩系统', 'Color palette'], ['type', '中文字体', 'Chinese type'], ['latin', '英文标题字', 'Latin display'],
  ['motion', '动态语言', 'Motion'], ['application', '摄影试用', 'In practice'],
  ['assets', '资产目录', 'Asset library'], ['reference', '设计原图', 'Reference'],
];
let brand, preset;
try {
  const responses = await Promise.all([fetch('tokens/brand.json'), fetch('templates/watermark.json')]);
  if (responses.some(r => !r.ok)) throw new Error('Configuration unavailable');
  [brand, preset] = await Promise.all(responses.map(r => r.json()));
} catch {
  $('#book').textContent = '视觉配置加载失败，请通过 npm start 启动后刷新。';
  throw new Error('Could not load visual system configuration');
}
for (const [key, color] of Object.entries(brand.colors)) document.documentElement.style.setProperty(`--${key}`, color.value);
const m = brand.motion;
document.documentElement.style.setProperty('--enter-duration', `${m.enterMs}ms`);
document.documentElement.style.setProperty('--enter-offset', `${m.offsetPx}px`);
document.documentElement.style.setProperty('--enter-easing', `cubic-bezier(${m.easing.join(',')})`);
document.documentElement.style.setProperty('--stagger', `${m.staggerMs}ms`);
const mark = (cls = '') => `<img class="signature ${cls}" src="${brand.marks.signature}" alt="个人符号复原稿">`;
const word = `<img class="wordmark" src="${brand.marks.wordmark}" alt="Hex6">`;
const foot = n => `<footer class="sheet-footer"><span>HEX6 / PERSONAL VISUAL SYSTEM</span><span>${String(n).padStart(2, '0')} <span class="footer-cross">+</span></span></footer>`;
const head = (n, en, zh, sub) => `<div class="sheet-top"><span>HEX6 — VISUAL IDENTITY</span><span>${String(n).padStart(2, '0')} / ${en.toUpperCase()}</span></div><header class="section-title"><span class="eyebrow">${en}</span><h1>${zh}<span class="orange">.</span></h1><p>${sub}</p></header>`;
const sheet = (id, content, n, cls = '') => `<article class="sheet ${cls}" id="${id}" aria-label="${chapters[n][1]}" ${n ? 'hidden' : ''}>${content}${foot(n)}</article>`;
$('#chapter-nav').innerHTML = chapters.map(([id, zh, en], n) => `<a href="#${id}" data-chapter="${n}" ${n === 0 ? 'aria-current="page"' : ''}><span class="nav-number">${String(n).padStart(2, '0')}</span><span>${zh}<small>${en}</small></span><span class="nav-arrow">↗</span></a>`).join('');

$('#book').innerHTML = [
  sheet('cover', `<div class="cover-top"><div class="cover-kicker"><span>HEX6 / EXPLORER</span><span>视觉手册 NO. 001</span></div><div class="cover-word">${word}</div><div class="cover-art" aria-hidden="true"><div class="orbit"></div><div class="art-grid"></div>${mark()}<span class="art-coordinate">01 / IDENTITY<br>06 / EXPLORER</span><span class="art-caption">ALWAYS<br>IN EXPLORATION.</span></div><div class="cover-tagline">EXPLORE MORE.<br>BUILD A BETTER ME.</div></div><div class="cover-bottom"><div class="cover-caption">A PERSONAL VISUAL LANGUAGE</div><h1>探索者的<br>视觉语言<span class="orange">。</span></h1><div class="cover-description"><p>探索更多，创造更好的自己。</p><span>标识 / 色彩 / 排版 / 动态 / 资产</span></div><div class="cover-edition"><span>PERSONAL IDENTITY<br>GUIDELINES & ASSETS</span><span>VERSION 0.1<br>OCTOBER 2026</span></div></div>`, 0, 'cover'),
  sheet('identity', `${head(1, 'Identity', '标识，从这里开始', '一个名字，一个符号。在不同的画面里，留下同一个自己。')}<div class="identity-hero"><span class="panel-label">01 / WORDMARK</span>${word}<span class="panel-bottom">主标识 · 黑底组合</span></div><div class="identity-pair"><div class="mark-panel dark"><span class="panel-label">02 / SIGNATURE</span>${mark()}</div><div class="mark-panel orange-panel"><span class="panel-label">03 / MONOCHROME</span>${mark('mono')}</div></div><div class="annotation"><span class="annotation-index">↗</span><div><h2>沿用原图字形，独立保存轮廓</h2><p>Hex6 四字符字标依照原图中的大尺寸标志描绘为 SVG 路径，保留斜切 H、开口 e、几何 x 与棱角 6，不依赖字体。此字标已经确认，后续水印与应用均复用这份轮廓；旁边的个人符号暂沿用首版。</p></div></div><div class="rule-grid"><div><span class="micro">CLEAR SPACE / 建议</span><h3>让标识呼吸</h3><p>四周至少保留一个符号宽度的 ¼。小尺寸优先使用独立符号。</p></div><div><span class="micro">KEEP THE FORM</span><h3>保持识别一致</h3><p>等比缩放，不拉伸、不添加描边；复杂背景下先检查对比度。</p></div></div><p class="fine-print">字标状态：轮廓版已确认 · 安全距离仍为首版建议。</p>`, 1),
  sheet('color', `${head(2, 'Color palette', '黑白之间，一抹探索橙', '克制的底色与明确的焦点，让画面有自己的方向。')}<div class="color-composition"><div class="composition-ink"><span>THE UNKNOWN.</span><span class="composition-circle"></span><b>Go<br>further<span>.</span></b></div><div class="composition-orange"><span>THE SPARK.</span><span>↗</span></div></div><div class="swatches">${Object.entries(brand.colors).map(([key,c],i)=>`<button class="swatch ${key}" data-copy="${c.value}" aria-label="复制 ${c.name} ${c.value}"><span class="swatch-block" style="background:${c.value}"><span>0${i+1}</span><span>↗</span></span><strong>${c.name}</strong><span class="swatch-en">${c.en}</span><code>${c.value}</code></button>`).join('')}</div><div class="annotation"><span class="annotation-index">↗</span><div><h2>让橙色成为注意力的落点</h2><p>黑与暖白承载主要内容，山岩灰辅助层级。橙色用于关键字、标记与转折，不必占满每一个画面。</p></div></div><div class="color-note"><span class="micro">SOURCE / 色值来源</span><p>以上 HEX 数值按设计原图的文字标注录入。屏幕与纸张的呈现可能不同；印刷色需另做打样。</p><span class="fine-print">点击色块复制 HEX 值</span></div>`, 2),
  sheet('type', `${head(3, 'Chinese typography', '字里，有向前的动势', '参考得意黑与钉钉进步体，比较中文标题的姿态；正文保持清晰。')}${chineseSpecimen()}`, 3),
  sheet('latin', `${head(4, 'Sketch-based type', '让英文，也有同一种个性', 'Hex6 Mono 等宽试验 / Hex6 Sans 比例版 · 笔画与字宽校准。')}${latinSpecimen()}`, 4),
  sheet('motion', `${head(5, 'Motion language', '让风格，开始移动', '同一套视觉语言，也应该拥有同一种运动节奏。')}<div class="motion-stage" id="motion-stage"><div class="motion-guide" aria-hidden="true"></div><span class="panel-label">TITLE / 章节标题试样</span><img class="motion-wordmark" src="${brand.marks.wordmark}" alt="Hex6"><div class="motion-content"><span class="motion-kicker">01 — NOTES FROM THE JOURNEY</span><h2 id="motion-title">探索，<br>不止于此<span>。</span></h2><span class="motion-line"></span><p>EXPLORE MORE. BUILD A BETTER ME.</p></div><span class="stage-meta">16:9 / HEX6 MOTION STUDY</span><button id="replay" class="stage-replay">↻ 重播</button></div><div class="motion-controls"><label for="title-input">替换标题 <span>最多 24 字</span></label><input id="title-input" maxlength="24" value="探索，不止于此" autocomplete="off"></div><div class="motion-values"><div><span>时长</span><strong>${m.enterMs}<small>ms</small></strong></div><div><span>错峰</span><strong>${m.staggerMs}<small>ms</small></strong></div><div><span>位移</span><strong>${m.offsetPx}<small>px</small></strong></div></div><div class="annotation"><span class="annotation-index">↗</span><div><h2>有方向的移动，适时地停下</h2><p>文字从下方短距离进入，逐行展开，缓慢停稳。使用同一条减速曲线，让标题、章节与片尾保持共同节奏。</p></div></div><p class="fine-print">动态语言为新增建议，待你确认。系统减少动态效果开启时，预览保持静态。已同步确认字标和中文标题候选，可下载章节静态 SVG；当前不导出视频。</p><a class="text-link" href="tokens/brand.json" download>下载动态参数与品牌配置 <span>↓ JSON</span></a>`, 5),
  sheet('application', `${head(6, 'In practice', '把风格，放进真实画面', '放入一张照片，试试署名在画面中的位置。图片仅在本机处理。')}<div class="photo-stage"><canvas id="photo-canvas" width="1600" height="1000" role="img" aria-label="摄影署名预览，默认使用几何示意背景"></canvas><span class="demo-label" id="demo-label">几何示意背景 · 可替换为你的照片</span></div><div class="upload-row"><label class="upload-button" for="photo-input">＋ 选择照片</label><input id="photo-input" type="file" accept="image/*" class="visually-hidden"><span id="photo-name">支持浏览器可读取的图片</span><button id="reset-photo" class="quiet-button">恢复示意图</button></div><div class="watermark-controls"><label>水印样式<select id="watermark-style"><option value="lockup">字标 + 短句</option><option value="logo">仅字标</option><option value="text">仅文字</option></select></label><label>附加短句<input id="signature-text" maxlength="64" value="${preset.label}"></label><label>位置<select id="position"><option value="bottom-right">右下角</option><option value="bottom-left">左下角</option><option value="top-right">右上角</option><option value="top-left">左上角</option></select></label><label>颜色<select id="signature-color"><option value="brand">原版 · 暖白与橙</option><option value="paper">单色 · 暖纸白</option><option value="ink">单色 · 探索黑</option></select></label><label>标识宽度 <output id="size-value">${preset.sizePercent}%</output><input id="size" type="range" min="8" max="40" step="1" value="${preset.sizePercent}"></label><label>透明度 <output id="opacity-value">${preset.opacityPercent}%</output><input id="opacity" type="range" min="10" max="100" value="${preset.opacityPercent}"></label><label class="full">边距 <output id="margin-value">${preset.marginPercent}%</output><input id="margin" type="range" min="2" max="15" value="${preset.marginPercent}"></label></div><div class="export-row"><button id="export-photo" class="primary-button">导出署名图片 <span>↓ PNG</span></button><button id="export-watermark" class="quiet-button">透明水印 PNG ↓</button><button id="export-preset" class="quiet-button">模板参数 ↓</button></div><p id="export-note" class="fine-print">默认画布 1600 × 1000。预览与导出使用同一渲染逻辑；上传照片不会写入资产库。已同步确认字标与原创英文标题字体。</p>`, 6),
  sheet('assets', `${head(7, 'Asset library', '可复用，也可生长', '将视觉规则留在源文件里，将资产带到下一次创作中。')}<div class="asset-list"><a class="asset-row" href="${brand.marks.wordmark}" download><span class="asset-thumb dark">${word}</span><span><strong>Hex6 字标 · 深底</strong><small>已确认轮廓 · 暖白与橙</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="${brand.marks.wordmarkOnLight}" download><span class="asset-thumb light"><img class="wordmark" src="${brand.marks.wordmarkOnLight}" alt="Hex6"></span><span><strong>Hex6 字标 · 浅底</strong><small>同一轮廓 · 探索黑与橙</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="assets/lockups/photography-light.svg" download><span class="asset-thumb dark"><img src="assets/lockups/photography-light.svg" alt="摄影水印组合"></span><span><strong>摄影水印组合</strong><small>确认字标 + 原创英文短句</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="assets/templates/article-cover.svg" download><span class="asset-thumb"><img src="assets/templates/article-cover.svg" alt="文章封面"></span><span><strong>文章封面</strong><small>同一字标、字体与色彩</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="assets/templates/chapter-title.svg" download><span class="asset-thumb"><img src="assets/templates/chapter-title.svg" alt="视频章节标题"></span><span><strong>视频章节标题</strong><small>静态样板 · 16:9</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="tokens/brand.json" download><span class="asset-thumb token-thumb">{ }</span><span><strong>品牌基础配置</strong><small>标识、字体、色彩与动态参数</small></span><span class="asset-format">JSON ↙</span></a></div><div class="library-note"><span class="micro">ONE SYSTEM. MANY EXPRESSIONS.</span><h2>让每次创作，<br>都有共同的起点。</h2><p>标识、配色和版式统一维护；摄影、文章与视频按各自媒介使用。字标已经确认；中文标题保留两款字体对照，原创英文标题字体仍可继续精修。</p></div><p class="fine-print">英文 TTF / WOFF2 在字体章节下载。字体原文件与授权说明已收录。头像、插画、壁纸与动态视频尚未独立制作。</p>`, 7),
  sheet('reference', `${head(8, 'Original direction', '一切，始于这个方向', '保留设计原图，让后续的每次延展都有据可循。')}<a class="reference-image" href="assets/reference/hex6-visual-direction.png" target="_blank" rel="noopener"><img src="assets/reference/hex6-visual-direction.png" alt="用户提供的 Hex6 探索者品牌视觉系统原图，包含标识、颜色、字体、插画与应用参考"><span>查看原尺寸 ↗</span></a><div class="reference-caption"><span>HEX6 探索者品牌视觉系统</span><span>AI 生成 / 用户提供</span></div><div class="source-status"><div><span class="source-dot established"></span><h2>沿用的设计方向</h2><p>Hex6 名称、字标与个人符号方向、黑白橙灰配色，以及探索者的主题与标语。</p></div><div><span class="source-dot proposed"></span><h2>新增的首版建议</h2><p>中文标题候选、原创英文标题字体、安全距离、动态节奏和应用模板，均可继续精修。</p></div><div><span class="source-dot pending"></span><h2>等待独立源文件</h2><p>四字符字标已按轮廓复原并确认；原始生成图继续留作参考。头像、插画与壁纸仍只保留在原图中。</p></div></div><div class="reference-closing">探索更多，<br>创造更好的自己<span>。</span></div>`, 8),
].join('');

let current = 0, continuous = false;
const sheets = [...document.querySelectorAll('.sheet')];
function selectChapter(index, scroll = true) {
  current = Math.max(0, Math.min(chapters.length - 1, index));
  sheets.forEach((el,i) => { el.hidden = !continuous && i !== current; });
  document.querySelectorAll('[data-chapter]').forEach((a,i) => {
    if (i === current) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  });
  $('#page-counter').textContent = `${String(current + 1).padStart(2,'0')} / ${String(chapters.length).padStart(2,'0')}`;
  $('#previous').disabled = current === 0; $('#next').disabled = current === chapters.length - 1;
  if (scroll) {
    if (continuous) sheets[current].scrollIntoView({ block: 'start' }); else window.scrollTo({ top: 0 });
  }
  if (chapters[current][0] === 'motion') replay();
}
function fromHash() { if (location.hash === '#main') return; const index = chapters.findIndex(c => `#${c[0]}` === location.hash); selectChapter(index < 0 ? 0 : index); }
window.addEventListener('hashchange', fromHash);
$('#previous').onclick = () => { location.hash = chapters[current - 1][0]; };
$('#next').onclick = () => { location.hash = chapters[current + 1][0]; };
$('#reading-mode').onclick = () => {
  continuous = !continuous;
  $('#reading-mode').setAttribute('aria-pressed', String(continuous));
  $('#reading-mode').textContent = continuous ? '返回单页' : '连续阅读';
  document.body.classList.toggle('continuous', continuous);
  selectChapter(current);
};
let fitPage = false;
function updateFit() {
  const scale = fitPage && window.innerWidth > 760 ? Math.max(0.3, Math.min(1, (window.innerHeight - 195) / 1123)) : 1;
  $('#book').style.zoom = String(scale);
}
$('#fit-page').onclick = () => {
  fitPage = !fitPage;
  $('#fit-page').setAttribute('aria-pressed', String(fitPage));
  $('#fit-page').textContent = fitPage ? '实际大小' : '适合整页';
  updateFit();
  window.scrollTo({ top: 0 });
};
window.addEventListener('resize', updateFit);
$('#print-book').onclick = () => window.print();
let toastTimer;
function toast(message) { $('#toast').textContent = message; $('#toast').classList.add('visible'); clearTimeout(toastTimer); toastTimer = setTimeout(() => $('#toast').classList.remove('visible'), 2800); }
document.querySelectorAll('[data-copy]').forEach(button => button.onclick = async () => {
  try { await navigator.clipboard.writeText(button.dataset.copy); toast(`已复制 ${button.dataset.copy}`); }
  catch { toast(`色值：${button.dataset.copy}，可手动复制`); }
});
function replay() {
  const stage = $('#motion-stage');
  stage.classList.remove('playing');
  requestAnimationFrame(() => requestAnimationFrame(() => stage.classList.add('playing')));
}
$('#replay').onclick = replay;
$('#title-input').addEventListener('input', e => {
  const title = e.target.value || '探索，不止于此';
  $('#motion-stage').classList.toggle('long-title', [...title].length > 12);
  const target = $('#motion-title'); target.replaceChildren();
  const split = title.search(/[，,、。]/);
  if (split > 0) { target.append(document.createTextNode(title.slice(0, split + 1)), document.createElement('br'), document.createTextNode(title.slice(split + 1))); }
  else target.textContent = title;
  replay();
});

const canvas = $('#photo-canvas'), ctx = canvas.getContext('2d');
const watermarkPainter = await createWatermarkPainter(brand);
const settings = () => ({ ...preset, fontFamily: $('#latin-font').value, fontWeight: Number($('#latin-weight').value), style: $('#watermark-style').value, label: $('#signature-text').value, position: $('#position').value, sizePercent: Number($('#size').value), opacityPercent: Number($('#opacity').value), marginPercent: Number($('#margin').value), colorToken: $('#signature-color').value, chineseFontFamily: $('#cn-font').value === 'ding' ? 'DingTalk JinBuTi' : 'Smiley Sans' });
let photo = null;
function draw() {
  const w = canvas.width, h = canvas.height, short = Math.min(w,h);
  ctx.clearRect(0,0,w,h);
  if (photo) ctx.drawImage(photo,0,0,w,h);
  else {
    ctx.fillStyle = brand.colors.slate.value; ctx.fillRect(0,0,w,h);
    ctx.fillStyle = brand.colors.paper.value; ctx.beginPath(); ctx.arc(w*.7,h*.35,h*.25,0,Math.PI*2); ctx.fill();
    ctx.fillStyle = brand.colors.orange.value; ctx.beginPath(); ctx.moveTo(0,h*.95); ctx.lineTo(w*.35,h*.35); ctx.lineTo(w*.59,h*.7); ctx.lineTo(w*.87,h*.43); ctx.lineTo(w,h*.61); ctx.lineTo(w,h); ctx.lineTo(0,h); ctx.fill();
    ctx.fillStyle = brand.colors.ink.value; ctx.beginPath(); ctx.moveTo(0,h*.7); ctx.lineTo(w*.25,h*.55); ctx.lineTo(w*.5,h*.93); ctx.lineTo(w*.77,h*.7); ctx.lineTo(w,h*.88); ctx.lineTo(w,h); ctx.lineTo(0,h); ctx.fill();
  }
  const size = Number($('#size').value), opacity = Number($('#opacity').value), margin = Number($('#margin').value);
  $('#size-value').value = `${size}%`; $('#opacity-value').value = `${opacity}%`; $('#margin-value').value = `${margin}%`;
  watermarkPainter.paint(ctx,w,h,settings());
}
document.querySelectorAll('.watermark-controls input, .watermark-controls select').forEach(input => input.addEventListener('input', draw));
let uploadId = 0;
$('#photo-input').addEventListener('change', async e => {
  const file = e.target.files[0]; if (!file) return;
  const id = ++uploadId;
  const url = URL.createObjectURL(file), image = new Image();
  image.src = url;
  try {
    await image.decode();
    if (id !== uploadId) return;
    const maxEdge = 4096, scale = Math.min(1, maxEdge/Math.max(image.naturalWidth,image.naturalHeight));
    const width = Math.round(image.naturalWidth*scale), height = Math.round(image.naturalHeight*scale);
    if (!width || !height) throw new Error('Empty image');
    photo = image; canvas.width = width; canvas.height = height;
    $('#photo-name').textContent = file.name; $('#demo-label').hidden = true;
    $('#export-note').textContent = `导出 ${width} × ${height} PNG${scale < 1 ? '（长边已缩至 4096 px）' : ''}。浏览器会重新编码，HDR 与原片元数据不保留；原始文件不作修改。`;
    draw(); toast('图片已在本机载入');
  } catch { if (id === uploadId) toast('图片无法读取，请选择 PNG、JPEG 或其他浏览器支持的图片。'); }
  finally { URL.revokeObjectURL(url); e.target.value = ''; }
});
$('#reset-photo').onclick = () => {
  ++uploadId; photo = null; canvas.width = 1600; canvas.height = 1000;
  $('#photo-name').textContent = '支持浏览器可读取的图片'; $('#demo-label').hidden = false;
  $('#export-note').textContent = '默认画布 1600 × 1000。上传照片仅在本机处理，不写入资产库。'; draw();
};
function download(blob, filename) {
  const url = URL.createObjectURL(blob), link = document.createElement('a');
  link.href = url; link.download = filename; document.body.append(link); link.click(); link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
}
$('#export-photo').onclick = async () => { await fontReadiness; await document.fonts.load(`${settings().fontWeight} 24px ${JSON.stringify(settings().fontFamily)}`); draw(); canvas.toBlob(blob => { if (blob) { download(blob,'hex6-photography.png'); toast('PNG 已生成'); } else toast('导出失败，请重试'); },'image/png'); };
$('#export-watermark').onclick = async () => { await fontReadiness; await document.fonts.load(`${settings().fontWeight} 24px ${JSON.stringify(settings().fontFamily)}`); const output = watermarkPainter.transparent(settings()); output.toBlob(blob => { if (blob) { download(blob,'hex6-watermark-transparent.png'); toast('透明水印 PNG 已生成'); } },'image/png'); };
$('#export-preset').onclick = () => {
  const config = settings();
  download(new Blob([JSON.stringify(config,null,2)],{type:'application/json'}),'hex6-watermark.json'); toast('模板参数已生成');
};
const fontReadiness = initializeTypography({ toast, onChange: draw });
draw(); fromHash();
