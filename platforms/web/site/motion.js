import { mountControls } from './reader-ui.js';
import {getRole, getTiming, renderMotionFrame} from '../../../motion/artwork.js';
const escape = value => String(value).replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
export function motionSpecimen(system, {id, roles}) {
  const first = getRole(system, roles[0]);
  return `<section class="motion-demo" id="${id}" data-roles="${roles.join(',')}">
    <div class="motion-role-tabs" role="group" aria-label="选择视觉用途">${roles.map(key => {const r = getRole(system, key); return `<button type="button" data-motion-role="${key}" aria-pressed="${key === first.id}">${r.name}<small>${r.en}</small></button>`;}).join('')}</div>
    <div class="motion-artwork" data-motion-artwork></div>
    <div class="motion-transport"><button type="button" data-motion-play aria-label="播放完整段落">↻ 重播</button><label class="motion-scrubber">逐帧预览<input class="hex6-range" data-motion-progress type="range" min="0" max="100" value="50" aria-label="拖动预览动画帧"></label><output data-motion-phase aria-live="off">停留</output></div>
    <div class="motion-editors"><label for="${id}-title">标题<input class="hex6-field" id="${id}-title" data-motion-title maxlength="32" value="${escape(first.title.replaceAll('\n', ' / '))}"></label><label for="${id}-subtitle">辅助文字<input class="hex6-field" id="${id}-subtitle" data-motion-subtitle maxlength="48" value="${escape(first.subtitle)}"></label></div>
    <div class="motion-overlay-controls"><label>背景形式<select class="hex6-field" data-motion-background><option value="photo">实拍叠加</option><option value="bright">明亮实拍</option><option value="dark">纯色 MG · 深</option><option value="paper">纯色 MG · 浅</option><option value="transparent">透明叠字</option></select></label><label>文字配色<select class="hex6-field" data-motion-theme><option value="paper">暖白字</option><option value="ink">探索黑字</option></select></label><label>位置<select class="hex6-field" data-motion-position><option value="lower-left">左下</option><option value="upper-left">左上</option><option value="lower-right">右下</option></select></label><label class="motion-outline"><input class="hex6-check" data-motion-outline type="checkbox" checked>极细轮廓</label></div>
    <div class="motion-role-description"><div><span class="micro" data-motion-name>${first.en}</span><p data-motion-use>${first.use}</p></div><p data-motion-behavior>${first.motion}</p></div>
    <div class="motion-timing" aria-label="段落节奏"><span>入场 <b data-motion-enter></b></span><span>停留 <b data-motion-hold></b></span><span>退场 <b data-motion-exit></b></span></div>
    <p class="motion-helper" data-motion-helper>可拖动到任意一帧；完整播放结束后回到停留画面。</p>
  </section>`;
}
export function motionGuide(system) {
  return `<div class="motion-vocabulary"><section><svg viewBox="0 0 160 72" aria-hidden="true"><path d="M18 59V25L35 8H132"/><path class="accent" d="M17 58V26L35 8"/></svg><h2>折角定位</h2><p>沿用字标的斜切，标记标题起点；不把文字围成一张牌子。</p></section><section><svg viewBox="0 0 160 72" aria-hidden="true"><path class="accent" d="M38 58L58 38V10L38 30Z"/><path d="M76 48H135M76 25H121"/></svg><h2>斜切揭示</h2><p>游标引出主标题，随后停住；正文与小字不逐字跳动。</p></section><section><svg viewBox="0 0 160 72" aria-hidden="true"><path class="accent" d="M12 55H54L84 25H144"/><path d="M125 15H145V35"/></svg><h2>路径连接</h2><p>用一条短路径连接主题与署名，不堆叠装饰和粒子。</p></section></div>
    <table class="motion-hierarchy"><thead><tr><th>层级</th><th>用途</th><th>动作强度</th></tr></thead><tbody>${system.roles.map(r => `<tr><th>${r.name}</th><td>${r.use}</td><td>${r.id === 'cover' ? '静态构图' : r.id === 'opener' ? '明确、完整' : r.id === 'label' ? '轻、短、局部' : '适度、成组'}</td></tr>`).join('')}</tbody></table>
    <div class="motion-rules"><section><span class="micro">ONE FOCUS</span><h2>用途与背景分开</h2><p>封面、主标题、章节、信息与署名都可叠在实拍上，也可用于纯色 MG；按用途选动作，按画面选背景。</p></section><section><span class="micro">CLEAR OVER FOOTAGE</span><h2>清楚，也融入画面</h2><p>先选位置，再选深字或浅字，必要时加极细轮廓。不开粒子、模糊、扩散阴影或硬底板。</p></section><section><span class="micro">SAME FRAME, SAME RESULT</span><h2>同一帧，同一种结果</h2><p>网页与 Remotion 共用逐帧画面逻辑。入场、停留和退场独立定义，停留时不持续运动。</p></section></div>
    <div class="font-source-links"><a href="./motion-preview.html">打开独立预览 ↗</a><a href="../../../assets/motion/Hex6-Motion.zip" download>下载动态套件 ↓ ZIP</a><a href="../../../docs/MOTION.md" target="_blank" rel="noopener">动态使用规范 ↗</a></div>`;
}
// Reconcile SVG nodes so photographs and logos stay mounted while frames change.
function patchNode(target, source) {
  if (target.nodeType !== source.nodeType || target.nodeName !== source.nodeName) {target.replaceWith(source.cloneNode(true)); return;}
  if (source.nodeType === Node.TEXT_NODE) {if (target.nodeValue !== source.nodeValue) target.nodeValue = source.nodeValue; return;}
  for (const attribute of [...target.attributes]) if (!source.hasAttribute(attribute.name)) target.removeAttribute(attribute.name);
  for (const attribute of source.attributes) if (target.getAttribute(attribute.name) !== attribute.value) target.setAttribute(attribute.name, attribute.value);
  const oldChildren = [...target.childNodes], newChildren = [...source.childNodes];
  for (let i = 0; i < Math.max(oldChildren.length, newChildren.length); i++) {
    if (!newChildren[i]) oldChildren[i].remove();
    else if (!oldChildren[i]) target.append(newChildren[i].cloneNode(true));
    else patchNode(oldChildren[i], newChildren[i]);
  }
}
export function initializeMotion({brand, system, root = document, assetUrl = path => path}) {
  const parser = new DOMParser();
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const demos = [...root.querySelectorAll('.motion-demo')].map(element => {
    const find = s => element.querySelector(s);
    const state = {role: element.dataset.roles.split(',')[0], frame: 0, raf: 0, playing: false, cache: {}};
    const fields = {title: find('[data-motion-title]'), subtitle: find('[data-motion-subtitle]')};
    const stage = find('[data-motion-artwork]'), range = find('[data-motion-progress]'), playButton = find('[data-motion-play]');
    const progressUI = mountControls(find('.motion-transport'));
    mountControls(find('.motion-editors'));
    mountControls(find('.motion-overlay-controls'));
    let lastFrame = -1;
    function options() {return {brand, system, assetUrl, role: state.role, fps: system.canvas.fps, title: fields.title.value.replaceAll(' / ', '\n'), subtitle: fields.subtitle.value, background: find('[data-motion-background]').value, theme: find('[data-motion-theme]')?.value, position: find('[data-motion-position]')?.value, outline: find('[data-motion-outline]')?.checked ?? true, uid: element.id};}
    function render() {
      const t = getTiming(system, state.role, system.canvas.fps);
      state.frame = Math.max(0, Math.min(t.duration - 1, state.frame));
      const result = renderMotionFrame({...options(), progress: state.frame / Math.max(1, t.duration - 1)});
      const svg = parser.parseFromString(result.svg, 'image/svg+xml').documentElement;
      if (stage.firstElementChild) patchNode(stage.firstElementChild, svg); else stage.append(svg);
      stage.dataset.frame = result.frame; stage.dataset.role = state.role; stage.dataset.phase = result.phase;
      stage.classList.toggle('is-transparent', find('[data-motion-background]')?.value === 'transparent');
      range.max = t.duration - 1; range.value = state.frame;
      progressUI.refresh();
      range.disabled = state.role === 'cover';
      playButton.disabled = state.role === 'cover' || reduced.matches;
      find('[data-motion-phase]').textContent = `${reduced.matches ? '静态' : result.phase} · ${result.frame}f`;
      find('[data-motion-helper]').textContent = result.warning ? '长标题会自动适配；建议每行控制在 6–10 个汉字。' : state.role === 'cover' ? '封面为静态构图；文字放在居中安全区，便于平台裁切。' : reduced.matches ? '已遵循系统的减少动态效果设置；仍可拖动检查单帧。' : '拖动检查任意一帧；完整播放结束后回到停留画面。';
    }
    function pause(poster = false) {
      cancelAnimationFrame(state.raf); state.playing = false; playButton.textContent = '↻ 重播'; playButton.setAttribute('aria-label','播放完整段落');
      if (poster) {state.frame = getTiming(system, state.role, system.canvas.fps).poster; render();}
    }
    function play(entranceOnly = false) {
      pause();
      const t = getTiming(system, state.role, system.canvas.fps);
      if (reduced.matches || state.role === 'cover') {pause(true); return;}
      state.playing = true; playButton.textContent = 'Ⅱ 暂停'; playButton.setAttribute('aria-label','暂停动画');
      const start = performance.now(); lastFrame = -1;
      const stop = entranceOnly ? Math.min(t.duration - 1, t.enter + 4) : t.duration;
      function tick(now) {
        if (!state.playing) return;
        state.frame = Math.floor((now - start) * system.canvas.fps / 1000);
        if (state.frame >= stop) {pause(true); return;}
        if (state.frame !== lastFrame) {render(); lastFrame = state.frame;}
        state.raf = requestAnimationFrame(tick);
      }
      state.raf = requestAnimationFrame(tick);
    }
    function select(role, animate = true) {
      pause(); state.cache[state.role] = {title: fields.title.value, subtitle: fields.subtitle.value}; state.role = role;
      const r = getRole(system, role), cached = state.cache[role];
      fields.title.value = cached?.title ?? r.title.replaceAll('\n', ' / '); fields.subtitle.value = cached?.subtitle ?? r.subtitle;
      element.querySelectorAll('[data-motion-role]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.motionRole === role)));
      find('.motion-timing').hidden = role === 'cover';
      find('[data-motion-name]').textContent = r.en; find('[data-motion-use]').textContent = r.use; find('[data-motion-behavior]').textContent = r.motion;
      find('[data-motion-enter]').textContent = `${r.enterSeconds}s`; find('[data-motion-hold]').textContent = `${r.holdSeconds}s`; find('[data-motion-exit]').textContent = `${r.exitSeconds}s`;
      const position = find('[data-motion-position]');
      position.disabled = role !== 'label'; position.closest('label').hidden = role !== 'label';
      find('.motion-overlay-controls').classList.toggle('has-position', role === 'label');
      pause(true); if (animate) play(true);
    }
    // Seed the first role without replacing its recipe with an empty cache.
    fields.title.value = getRole(system, state.role).title.replaceAll('\n', ' / '); fields.subtitle.value = getRole(system, state.role).subtitle;
    select(state.role, false);
    element.querySelectorAll('[data-motion-role]').forEach(button => button.addEventListener('click', () => select(button.dataset.motionRole)));
    playButton.addEventListener('click', () => state.playing ? pause() : play());
    range.addEventListener('input', () => {pause(); state.frame = Number(range.value); render();});
    Object.values(fields).forEach(field => field.addEventListener('input', () => {pause(true);}));
    element.querySelectorAll('.motion-overlay-controls input,.motion-overlay-controls select').forEach(control => control.addEventListener('input', () => {
      if (control.matches('[data-motion-background]')) {
        const theme = find('[data-motion-theme]');
        theme.value = ['bright','paper'].includes(control.value) ? 'ink' : 'paper';
        theme.dispatchEvent(new Event('change'));
      }
      pause(true);
    }));
    return {element, play, pause, render};
  });
  reduced.addEventListener('change', () => demos.forEach(d => d.pause(true)));
  window.addEventListener('beforeprint', () => demos.forEach(d => d.pause(true)));
  document.addEventListener('visibilitychange', () => {if (document.hidden) demos.forEach(d => d.pause(true));});
  let activeChapter = null;
  const fonts = Promise.allSettled([document.fonts.load('400 24px "Smiley Sans"'), document.fonts.load('400 24px "Hex6 Sans"'),
    ...[brand.marks.wordmark, brand.marks.wordmarkOnLight, 'assets/photos/mountain-road.jpg'].map(async path => {const image = new Image(); image.src = assetUrl(path); await image.decode();}),
  ]);
  fonts.then(() => demos.forEach(d => d.render()));
  return {onChapter(id) {activeChapter = id; demos.forEach(d => {if (d.element.closest('article')?.id === id) fonts.then(() => {if (activeChapter === id) d.play(true);}); else d.pause(true);});}};
}
