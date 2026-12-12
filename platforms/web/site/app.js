import { mountReader } from './reader-ui.js';
import { icon } from '../components/cut-frost/index.js';
import { chineseSpecimen, latinSpecimen, initializeTypography } from "./typography.js";
import { createWatermarkPainter } from "./watermark.js";
import { createPhotoCardPainter, photoCardWidth, photoCardHeight } from "./photo-card.js";
import { motionSpecimen, motionGuide, initializeMotion } from "./motion.js";
const $ = (s, root = document) => root.querySelector(s);
const chapters = [
  ['cover', '序章', 'The explorer'], ['identity', '标识系统', 'Identity'],
  ['color', '色彩系统', 'Color palette'], ['type', '中文字体', 'Chinese type'], ['latin', '英文字体', 'English type'],
  ['motion', '主题与章节', 'Titles'], ['motion-overlays', '信息与署名', 'Notes & outro'], ['motion-guide', '组合规范', 'Usage guide'],
  ['application', '摄影水印', 'Photography'],
  ['assets', '资产目录', 'Asset library'], ['reference', '设计原图', 'Reference'],
];
const repositoryUrl = new URL('../../../', import.meta.url);
const assetUrl = path => new URL(path, repositoryUrl).href;
let brand, preset, motionSystem;
try {
  const responses = await Promise.all([fetch(assetUrl('tokens/brand.json')), fetch(assetUrl('templates/watermark.json')), fetch(assetUrl('templates/motion-system.json'))]);
  if (responses.some(r => !r.ok)) throw new Error('Configuration unavailable');
  [brand, preset, motionSystem] = await Promise.all(responses.map(r => r.json()));
} catch {
  $('#book').textContent = '视觉配置加载失败，请通过 npm start 启动后刷新。';
  throw new Error('Could not load visual system configuration');
}
for (const [key, color] of Object.entries(brand.colors)) document.documentElement.style.setProperty(`--${key}`, color.value);
const mark = (cls = '') => `<img class="signature ${cls}" src="${assetUrl(brand.marks.signature)}" alt="Hex6 个人符号">`;
const word = `<img class="wordmark" src="${assetUrl(brand.marks.wordmark)}" alt="Hex6">`;
const chapterNumber = n => n >= 5 && n <= 7 ? `5.${n - 4}` : String(n > 7 ? n - 2 : n).padStart(2, '0');
const foot = n => `<footer class="sheet-footer"><span>HEX6 / PERSONAL VISUAL SYSTEM</span><span>${chapterNumber(n)} <span class="footer-cross">+</span></span></footer>`;
const head = (n, en, zh, sub) => `<div class="sheet-top"><span>HEX6 — VISUAL IDENTITY</span><span>${chapterNumber(n)} / ${en.toUpperCase()}</span></div><header class="section-title"><span class="eyebrow">${en}</span><h1>${zh}<span class="orange">.</span></h1><p>${sub}</p></header>`;
const sheet = (id, content, n, cls = '') => `<article class="sheet ${cls}" id="${id}" aria-label="${chapters[n][1]}" ${n ? 'hidden' : ''}>${content}${foot(n)}</article>`;
const chapterLink = ([id, zh, en], n) => `<a href="#${id}" data-chapter="${n}" ${n === 0 ? 'aria-current="page"' : ''}><span class="nav-number">${chapterNumber(n)}</span><span>${zh}<small>${en}</small></span><span class="nav-arrow">↗</span></a>`;
$('#chapter-nav').innerHTML = chapters.map((chapter, n) => {
  if (n === 5) return `<div class="nav-group"><button class="nav-group-toggle" type="button" aria-expanded="false" aria-controls="motion-chapters"><span class="nav-number">05</span><span>动态影像<small>Motion system</small></span><span class="nav-chevron" aria-hidden="true">›</span></button><div class="nav-group-children" id="motion-chapters" hidden>${chapters.slice(5, 8).map((child, i) => chapterLink(child, i + 5)).join('')}</div></div>`;
  return n === 6 || n === 7 ? '' : chapterLink(chapter, n);
}).join('');
const motionGroup = $('.nav-group'), motionToggle = $('.nav-group-toggle'), motionChildren = $('#motion-chapters');
function expandMotion(expanded) {
  motionToggle.setAttribute('aria-expanded', String(expanded));
  motionChildren.hidden = !expanded;
}
motionToggle.onclick = () => {
  expandMotion(motionToggle.getAttribute('aria-expanded') !== 'true');
  revealChapterLink();
};

$('#book').innerHTML = [
  sheet('cover', `<div class="cover-top"><div class="cover-kicker"><span>HEX6 / EXPLORER</span><span>视觉手册 NO. 001</span></div><div class="cover-word">${word}</div><div class="cover-art" aria-hidden="true"><div class="orbit"></div><div class="art-grid"></div>${mark()}<span class="art-coordinate">01 / IDENTITY<br>06 / EXPLORER</span><span class="art-caption">ALWAYS<br>IN EXPLORATION.</span></div><div class="cover-tagline">EXPLORE MORE.<br>BUILD A BETTER ME.</div></div><div class="cover-bottom"><div class="cover-caption">A PERSONAL VISUAL LANGUAGE</div><h1>探索者的<br>视觉语言<span class="orange">。</span></h1><div class="cover-description"><p>探索更多，创造更好的自己。</p><span>标识 / 色彩 / 排版 / 动态 / 资产</span></div><div class="cover-edition"><span>PERSONAL IDENTITY<br>GUIDELINES & ASSETS</span><span>VERSION 0.3<br>OCTOBER 2026</span></div></div>`, 0, 'cover'),
  sheet('identity', `${head(1, 'Identity', '标识，从这里开始', '一个名字，一个符号。在不同的画面里，留下同一个自己。')}<div class="identity-hero"><span class="panel-label">01 / WORDMARK</span>${word}<span class="panel-bottom">主标识 · 黑底组合</span></div><div class="identity-pair"><div class="mark-panel dark"><span class="panel-label">02 / SIGNATURE</span>${mark()}</div><div class="mark-panel orange-panel"><span class="panel-label">03 / MONOCHROME</span>${mark('mono')}</div></div><div class="annotation"><span class="annotation-index">↗</span><div><h2>同一个标识，适应不同画面</h2><p>四字符字标用于完整署名，个人符号用于图标与小尺寸场景。水印、封面与视频共用同一套轮廓，保持辨识度。</p></div></div><div class="rule-grid"><div><span class="micro">CLEAR SPACE / 安全距离</span><h3>让标识呼吸</h3><p>四周至少保留一个符号宽度的 ¼。小尺寸优先使用独立符号。</p></div><div><span class="micro">KEEP THE FORM</span><h3>保持识别一致</h3><p>等比缩放，不拉伸、不添加描边；复杂背景下先检查对比度。</p></div></div><p class="fine-print">深色背景使用暖白与橙，浅色背景使用探索黑与橙。</p>`, 1),
  sheet('color', `${head(2, 'Color palette', '黑白之间，一抹探索橙', '克制的底色与明确的焦点，让画面有自己的方向。')}<div class="color-composition"><div class="composition-ink"><span>THE UNKNOWN.</span><span class="composition-circle"></span><b>Go<br>further<span>.</span></b></div><div class="composition-orange"><span>THE SPARK.</span><span>↗</span></div></div><div class="swatches">${Object.entries(brand.colors).map(([key,c],i)=>`<button class="swatch ${key}" data-copy="${c.value}" aria-label="复制 ${c.name} ${c.value}"><span class="swatch-block" style="background:${c.value}"><span>0${i+1}</span><span>↗</span></span><strong>${c.name}</strong><span class="swatch-en">${c.en}</span><code>${c.value}</code></button>`).join('')}</div><div class="annotation"><span class="annotation-index">↗</span><div><h2>让橙色成为注意力的落点</h2><p>黑与暖白承载主要内容，山岩灰辅助层级。橙色用于关键字、标记与转折，不必占满每一个画面。</p></div></div><div class="color-note"><span class="micro">SOURCE / 色值来源</span><p>以上 HEX 数值按设计原图的文字标注录入。屏幕与纸张的呈现可能不同；印刷色需另做打样。</p><span class="fine-print">点击色块复制 HEX 值</span></div>`, 2),
  sheet('type', `${head(3, 'Chinese typography', '字里，有向前的动势', '得意黑承载中文标题与短句，正文保持清晰易读。')}${chineseSpecimen()}`, 3),
  sheet('latin', `${head(4, 'English typography', '让英文，也有同一种个性', 'Hex6 Sans Regular · 几何结构，鲜明个性。')}${latinSpecimen()}`, 4),
  sheet('motion', `${head(5, 'Titles & chapters', '给探索，一个动作', '先选封面、主标题或章节用途，再选实拍叠加、透明叠字或纯色 MG 背景。')}${motionSpecimen(motionSystem,{id:'motion-titles',roles:['opener','cover','chapter']})}<p class="motion-page-note">主标题负责表达，章节负责定位，封面负责一眼辨认。背景独立选择，实拍与纯色 MG 共用同一套动作。</p>`, 5),
  sheet('motion-overlays', `${head(6, 'Notes & sign-off', '每句信息，都恰到好处', '信息小标题与片尾署名，也可叠在实拍上或用于纯色 MG；按画面选择位置、配色与轮廓。')}${motionSpecimen(motionSystem,{id:'motion-footage',roles:['label','outro']})}<p class="motion-page-note">信息小标题避开底部字幕区；片尾可留在原镜头上，也可独立呈现。切换背景检查对比，位置选项用于信息小标题。</p>`, 6),
  sheet('motion-guide', `${head(7, 'Usage guide', '每种信息，都有自己的分寸', '五个层级，一套视觉词汇。以下规范与源码可以直接带到下一次视频创作。')}${motionGuide(motionSystem)}`, 7),
  sheet('application', `${head(8, 'Photography', '把风格，放进真实画面', '放入一张照片，试试署名在画面中的位置。图片仅在本机处理。')}<div class="photo-stage"><canvas id="photo-canvas" width="1600" height="1000" role="img" aria-label="摄影署名预览，默认使用雾中山路照片"></canvas><span class="demo-label" id="demo-label">示例照片 · 可替换为你的作品</span></div><div class="upload-row hx"><label class="upload-button quiet" for="photo-input">＋ 选择照片</label><input id="photo-input" type="file" accept="image/*" class="visually-hidden"><span id="photo-name">支持浏览器可读取的图片</span><button id="reset-photo" type="button" class="quiet">恢复示例照片</button></div><div class="watermark-controls"><label>水印样式<select class="hex6-field" id="watermark-style"><option value="lockup">字标 + 短句</option><option value="logo">仅字标</option><option value="text">仅文字</option><option value="photo-card">EXIF 照片卡 · 16:9</option></select></label><div id="signature-controls"><label>附加短句<input class="hex6-field" id="signature-text" maxlength="64" value="${preset.label}"></label><label>位置<select class="hex6-field" id="position"><option value="bottom-right">右下角</option><option value="bottom-left">左下角</option><option value="top-right">右上角</option><option value="top-left">左上角</option></select></label><label>颜色<select class="hex6-field" id="signature-color"><option value="brand">原版 · 暖白与橙</option><option value="paper">单色 · 暖纸白</option><option value="ink">单色 · 探索黑</option></select></label><div class="photo-sliders"><label for="size">标识宽度 <output for="size" id="size-value">${preset.sizePercent}%</output><input class="hex6-range" id="size" type="range" min="8" max="40" step="1" value="${preset.sizePercent}"></label><label for="opacity">透明度 <output for="opacity" id="opacity-value">${preset.opacityPercent}%</output><input class="hex6-range" id="opacity" type="range" min="10" max="100" value="${preset.opacityPercent}"></label><label for="margin">边距 <output for="margin" id="margin-value">${preset.marginPercent}%</output><input class="hex6-range" id="margin" type="range" min="2" max="15" value="${preset.marginPercent}"></label></div></div><div id="photo-card-controls" hidden><label>相机 / 镜头<input class="hex6-field" id="photo-card-camera" maxlength="80"></label><label>地点<input class="hex6-field" id="photo-card-location" maxlength="48"></label><label>拍摄参数<input class="hex6-field" id="photo-card-exif" maxlength="80" placeholder="焦距 / 光圈 / 快门 / ISO"></label></div></div><div class="export-row hx"><button id="export-photo" type="button" class="action">导出署名图片 PNG ${icon('down')}</button><button id="export-watermark" type="button" class="quiet">透明水印 PNG ↓</button><button id="export-preset" type="button" class="quiet">模板参数 ↓</button></div><p id="export-note" class="fine-print">预览与导出保持一致。支持 PNG 与透明水印；照片仅在本机处理。</p>`, 8),
  sheet('assets', `${head(9, 'Asset library', '可复用，也可生长', '将视觉规则留在源文件里，将资产带到下一次创作中。')}<div class="asset-list"><a class="asset-row" href="${assetUrl(brand.marks.wordmark)}" download><span class="asset-thumb dark">${word}</span><span><strong>Hex6 字标 · 深底</strong><small>暖白与橙 · 用于深色背景</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="${assetUrl(brand.marks.wordmarkOnLight)}" download><span class="asset-thumb light"><img class="wordmark" src="${assetUrl(brand.marks.wordmarkOnLight)}" alt="Hex6"></span><span><strong>Hex6 字标 · 浅底</strong><small>探索黑与橙 · 用于浅色背景</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="../../../assets/lockups/photography-light.svg" download><span class="asset-thumb dark"><img src="../../../assets/lockups/photography-light.svg" alt="摄影水印组合"></span><span><strong>摄影水印组合</strong><small>字标与 Hex6 Sans 署名短句</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="../../../assets/templates/article-cover.svg" download><span class="asset-thumb"><img src="../../../assets/templates/article-cover.svg" alt="文章封面"></span><span><strong>文章封面</strong><small>同一字标、字体与色彩</small></span><span class="asset-format">SVG ↙</span></a><a class="asset-row" href="../../../assets/motion/Hex6-Motion.zip" download><span class="asset-thumb"><img src="../../../assets/motion/stills/chapter.svg" alt="视频章节标题"></span><span><strong>视频视觉套件</strong><small>五种用途 · Remotion 组件与静态样张</small></span><span class="asset-format">ZIP ↙</span></a><a class="asset-row" href="../../../tokens/brand.json" download><span class="asset-thumb token-thumb">{ }</span><span><strong>品牌基础配置</strong><small>标识、字体、色彩与动态参数</small></span><span class="asset-format">JSON ↙</span></a></div><div class="font-source-links"><a href="../../../assets/templates/article-cover.svg" target="_blank" rel="noopener">预览文章封面 ↗</a></div><div class="library-note"><span class="micro">ONE SYSTEM. MANY EXPRESSIONS.</span><h2>让每次创作，<br>都有共同的起点。</h2><p>标识、配色和版式统一维护；摄影、文章与视频按各自媒介使用。展示文字按内容选用得意黑或 Hex6 Sans Regular，同一标题保持一致。</p></div><p class="fine-print">字体可在对应章节下载；SVG 资产可直接用于排版与创作。</p>`, 9),
  sheet('reference', `${head(10, 'Original direction', '一切，始于这个方向', '保留设计原图，让后续的每次延展都有据可循。')}<a class="reference-image" href="../../../assets/reference/hex6-visual-direction.png" target="_blank" rel="noopener"><img src="../../../assets/reference/hex6-visual-direction.png" alt="用户提供的 Hex6 探索者品牌视觉系统原图，包含标识、颜色、字体、插画与应用参考"><span>查看原尺寸 ↗</span></a><div class="reference-caption"><span>HEX6 探索者品牌视觉系统</span><span>AI 生成 / 用户提供</span></div><div class="source-status"><div><span class="source-dot established"></span><h2>沿用的设计方向</h2><p>Hex6 名称、字标与个人符号方向、黑白橙灰配色，以及探索者的主题与标语。</p></div><div><span class="source-dot proposed"></span><h2>视觉规则与应用</h2><p>中文得意黑、英文 Hex6 Sans，以及统一的安全距离、动态节奏和应用模板。</p></div><div><span class="source-dot pending"></span><h2>创作方向</h2><p>头像、插画与壁纸的色彩和氛围延续此图。图中的应用效果作为后续创作参考。</p></div></div><div class="reference-closing">探索更多，<br>创造更好的自己<span>。</span></div>`, 10),
].join('');
const motionController = initializeMotion({brand, system: motionSystem, assetUrl});

let current = 0, continuous = false;
const sheets = [...document.querySelectorAll('.sheet')];
function revealChapterLink() {
  const nav = $('#chapter-nav');
  let link = nav.querySelector('[aria-current]');
  if (link && motionChildren.hidden && motionChildren.contains(link)) link = motionToggle;
  if (!link) return;
  const n = nav.getBoundingClientRect(), l = link.getBoundingClientRect();
  if (window.innerWidth <= 760) {
    if (l.left < n.left) nav.scrollLeft += l.left - n.left - 8;
    if (l.right > n.right) nav.scrollLeft += l.right - n.right + 8;
  } else {
    if (l.top < n.top) nav.scrollTop += l.top - n.top - 8;
    if (l.bottom > n.bottom) nav.scrollTop += l.bottom - n.bottom + 8;
  }
}
function selectChapter(index, scroll = true) {
  current = Math.max(0, Math.min(chapters.length - 1, index));
  sheets.forEach((el,i) => { el.hidden = !continuous && i !== current; });
  document.querySelectorAll('[data-chapter]').forEach(a => {
    if (Number(a.dataset.chapter) === current) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
  });
  const inMotion = current >= 5 && current <= 7;
  motionGroup.classList.toggle('is-active', inMotion);
  if (inMotion) expandMotion(true);
  revealChapterLink();
  $('#page-counter').textContent = `${String(current + 1).padStart(2,'0')} / ${String(chapters.length).padStart(2,'0')}`;
  $('#previous').disabled = current === 0; $('#next').disabled = current === chapters.length - 1;
  if (fitPage) updateFit();
  if (scroll) {
    if (continuous) sheets[current].scrollIntoView({ block: 'start' }); else window.scrollTo({ top: 0 });
  }
  motionController.onChapter(chapters[current][0]);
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
  const scale = fitPage && window.innerWidth > 760
    ? Math.max(0.3, Math.min(1, (window.innerHeight - 195) / sheets[current].offsetHeight))
    : 1;
  $('#book').style.zoom = String(scale);
}
$('#fit-page').onclick = () => {
  fitPage = !fitPage;
  $('#fit-page').setAttribute('aria-pressed', String(fitPage));
  $('#fit-page').textContent = fitPage ? '实际大小' : '适合整页';
  updateFit();
  if (continuous) sheets[current].scrollIntoView({ block: 'start' });
  else window.scrollTo({ top: 0 });
};
const sheetSize = new ResizeObserver(entries => {
  if (fitPage && entries.some(entry => entry.target === sheets[current])) requestAnimationFrame(updateFit);
});
sheets.forEach(sheet => sheetSize.observe(sheet));
window.addEventListener('resize', () => {updateFit(); revealChapterLink();});
$('#print-book').onclick = () => window.print();
const toast = mountReader();
document.querySelectorAll('[data-copy]').forEach(button => button.onclick = async () => {
  try { await navigator.clipboard.writeText(button.dataset.copy); toast(`已复制 ${button.dataset.copy}`); }
  catch { toast(`色值：${button.dataset.copy}，可手动复制`); }
});
const canvas = $('#photo-canvas'), ctx = canvas.getContext('2d');
const [watermarkPainter, paintPhotoCard] = await Promise.all([
  createWatermarkPainter(brand, assetUrl), createPhotoCardPainter(brand, assetUrl),
]);
const photoMode = $('#watermark-style');
const isPhotoCard = () => photoMode.value === 'photo-card';
const settings = () => ({ ...preset, fontFamily: brand.typography.latin.family, fontWeight: 400, style: photoMode.value, label: $('#signature-text').value, position: $('#position').value, sizePercent: Number($('#size').value), opacityPercent: Number($('#opacity').value), marginPercent: Number($('#margin').value), colorToken: $('#signature-color').value, chineseFontFamily: brand.typography.chinese.primary });
const defaultPhoto = new Image();
defaultPhoto.src = assetUrl('assets/photos/mountain-road.jpg');
let photo = null;
let photoWidth = canvas.width, photoHeight = canvas.height, photoScaled = false;

function updatePhotoMode() {
  const card = isPhotoCard();
  const width = card ? photoCardWidth : photoWidth;
  const height = card ? photoCardHeight : photoHeight;
  if (canvas.width !== width) canvas.width = width;
  if (canvas.height !== height) canvas.height = height;
  $('#signature-controls').hidden = card;
  $('#photo-card-controls').hidden = !card;
  $('#export-watermark').hidden = card;
  $('#export-preset').hidden = card;
  $('#export-photo').innerHTML = (card ? '导出照片卡 PNG' : '导出署名图片 PNG') + icon('down');
  canvas.setAttribute('aria-label', card ? '16:9 EXIF 照片卡预览' : '摄影署名预览');
  $('#export-note').textContent = card
    ? '导出 3840 × 2160 PNG。可手动填写原图拍摄参数，留空则不显示。'
    : photo === defaultPhoto || !photo
      ? '预览与导出保持一致。支持 PNG 与透明水印；照片仅在本机处理。'
      : `导出 ${width} × ${height} PNG${photoScaled ? '（长边已缩至 4096 px）' : ''}。浏览器会重新编码，HDR 与原片元数据不保留；原始文件不作修改。`;
}
const photoReadiness = defaultPhoto.decode().then(() => {
  if (!photo) { photo = defaultPhoto; draw(); }
}).catch(() => toast('示例照片加载失败，请选择本机照片', 'error'));

function draw() {
  const w = canvas.width, h = canvas.height;
  ctx.clearRect(0,0,w,h);
  if (photo && isPhotoCard()) {
    paintPhotoCard(ctx, photo, {
      camera: $('#photo-card-camera').value.trim(),
      location: $('#photo-card-location').value.trim(),
      exif: $('#photo-card-exif').value.trim(),
    });
    return;
  }
  if (photo) ctx.drawImage(photo,0,0,w,h);
  else { ctx.fillStyle = brand.colors.slate.value; ctx.fillRect(0,0,w,h); }
  const size = Number($('#size').value), opacity = Number($('#opacity').value), margin = Number($('#margin').value);
  $('#size-value').value = `${size}%`; $('#opacity-value').value = `${opacity}%`; $('#margin-value').value = `${margin}%`;
  if (!isPhotoCard()) watermarkPainter.paint(ctx,w,h,settings());
}
document.querySelectorAll('#signature-controls input, #signature-controls select, #photo-card-controls input')
  .forEach(input => input.addEventListener('input', draw));
photoMode.onchange = () => { updatePhotoMode(); draw(); };
function clearPhotoCardFields() {
  for (const input of $('#photo-card-controls').querySelectorAll('input')) input.value = '';
}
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
    photo = image; photoWidth = width; photoHeight = height; photoScaled = scale < 1;
    clearPhotoCardFields();
    $('#photo-name').textContent = file.name; $('#demo-label').hidden = true;
    updatePhotoMode();
    draw(); toast('图片已在本机载入', 'success');
  } catch { if (id === uploadId) toast('图片无法读取，请选择 PNG、JPEG 或其他浏览器支持的图片。', 'error'); }
  finally { URL.revokeObjectURL(url); e.target.value = ''; }
});
$('#reset-photo').onclick = () => {
  ++uploadId; photo = defaultPhoto.complete && defaultPhoto.naturalWidth ? defaultPhoto : null; photoWidth = 1600; photoHeight = 1000; photoScaled = false;
  clearPhotoCardFields();
  $('#photo-name').textContent = '支持浏览器可读取的图片'; $('#demo-label').hidden = false;
  updatePhotoMode(); draw();
  if (photo) toast('已恢复示例照片', 'success');
};
function download(blob, filename) {
  const url = URL.createObjectURL(blob), link = document.createElement('a');
  link.href = url; link.download = filename; document.body.append(link); link.click(); link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
}
$('#export-photo').onclick = async () => {
  await Promise.all([fontReadiness, photoReadiness]);
  await document.fonts.load(`${settings().fontWeight} 24px ${JSON.stringify(settings().fontFamily)}`);
  const card = isPhotoCard();
  if (card && !photo) { toast('请先选择照片'); return; }
  draw();
  canvas.toBlob(blob => {
    if (blob) { download(blob, card ? 'hex6-photo-card.png' : 'hex6-photography.png'); toast('PNG 已生成', 'success'); }
    else toast('导出失败，请重试', 'error');
  }, 'image/png');
};
$('#export-watermark').onclick = async () => { await Promise.all([fontReadiness, photoReadiness]); await document.fonts.load(`${settings().fontWeight} 24px ${JSON.stringify(settings().fontFamily)}`); const output = watermarkPainter.transparent(settings()); output.toBlob(blob => { if (blob) { download(blob,'hex6-watermark-transparent.png'); toast('透明水印 PNG 已生成', 'success'); } },'image/png'); };
$('#export-preset').onclick = () => {
  const config = settings();
  download(new Blob([JSON.stringify(config,null,2)],{type:'application/json'}),'hex6-watermark.json'); toast('模板参数已生成', 'success');
};
const fontReadiness = initializeTypography({ toast, onChange: draw });
draw(); fromHash();
