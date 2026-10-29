// Pure frame artwork shared by the reader and Remotion. No clock, DOM or CSS animation.
const clamp = (n, a = 0, b = 1) => Math.max(a, Math.min(b, n));
const escape = value => String(value).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&apos;');
const number = n => Number(n.toFixed(3));
const easings = {quartOut: t => 1 - (1 - clamp(t)) ** 4, cubicIn: t => clamp(t) ** 3};
export function getRole(system, id) {
  const role = system.roles.find(role => role.id === id);
  if (!role) throw new Error(`Unknown Hex6 motion role: ${id}`);
  return role;
}
export function getDurationInFrames(system, role, fps = 30) {
  const r = getRole(system, role);
  return r.id === 'cover' ? 1 : Math.max(2, Math.round((r.enterSeconds + r.holdSeconds + r.exitSeconds) * fps));
}
export function getTiming(system, role, fps = 30, durationInFrames) {
  const r = getRole(system, role);
  const enter = Math.round(r.enterSeconds * fps), exit = Math.round(r.exitSeconds * fps);
  const duration = Math.max(enter + exit + 1, durationInFrames || getDurationInFrames(system, role, fps));
  return {enter, exit, duration: r.id === 'cover' ? 1 : duration, poster: r.id === 'cover' ? 0 : Math.min(duration - 1, enter + Math.round((duration - enter - exit) / 2))};
}
const units = text => [...text].reduce((n, c) => n + (/\s/.test(c) ? .32 : /[\u0000-\u007f]/.test(c) ? .64 : 1), 0);
export function layoutTitle(value, size, width) {
  const text = String(value).trim() || '探索更多';
  let lines = text.split(/\n|\s\/\s/).filter(Boolean);
  if (lines.length === 1 && units(text) * size > width) {
    const chars = [...text]; let middle = Math.floor(chars.length / 2);
    const separator = chars.findIndex((c, i) => i > chars.length * .25 && i < chars.length * .75 && /[，,、 ]/.test(c));
    if (separator >= 0) middle = separator + 1;
    lines = [chars.slice(0, middle).join('').trim(), chars.slice(middle).join('').trim()];
  }
  const max = Math.max(...lines.map(units), 1);
  return {lines, size: Math.min(size, width / max), warning: lines.length > 2 || width / max < 84};
}
export function renderMotionFrame(options) {
  const {brand, system, role = 'opener', fps = 30, progress = 0, durationInFrames, title, subtitle,
    theme, position = 'lower-left', background, outline = true, dim = 0,
    fontFamily = 'Smiley Sans', assetUrl = path => path, uid = 'hex6'} = options;
  const r = getRole(system, role), timing = getTiming(system, r.id, fps, durationInFrames);
  const frame = clamp(progress) * (timing.duration - 1), seconds = frame / fps;
  const enterSeconds = timing.enter / fps;
  const startExit = (timing.duration - 1 - timing.exit) / fps;
  const exiting = r.id === 'cover' ? 0 : clamp((seconds - startExit) / Math.max(timing.exit / fps, .001));
  const intro = (delay = 0, scale = 1) => r.id === 'cover' ? 1 : easings[system.easing.enter]((seconds - delay) / Math.max(enterSeconds * scale, .001));
  const exitProgress = easings[system.easing.exit](exiting);
  const visible = 1 - exitProgress;
  const phase = r.id === 'cover' ? '静态封面' : frame < timing.enter ? '入场' : frame >= timing.duration - 1 - timing.exit ? '退场' : '停留';
  const colors = Object.fromEntries(Object.entries(brand.colors).map(([k, c]) => [k, c.value]));
  const {ink, paper, orange, slate} = colors;
  const photo = ['cover', 'label', 'outro'].includes(r.id);
  const bg = background || (photo ? 'photo' : r.id === 'chapter' ? 'paper' : 'dark');
  const transparent = bg === 'transparent';
  const isPhoto = ['photo', 'bright'].includes(bg);
  const foreground = (theme ?? (bg === 'paper' || bg === 'bright' ? 'ink' : 'paper')) === 'ink' ? ink : paper;
  const opposite = foreground === ink ? paper : ink;
  const stroke = (isPhoto || transparent) && outline ? ` stroke="${opposite}" stroke-opacity=".62" stroke-width="${system.legibility.outlinePx}" stroke-linejoin="round" paint-order="stroke"` : '';
  const id = String(uid + '-' + r.id).replace(/[^a-zA-Z0-9_-]/g, '');
  const content = [];
  const text = (value, x, y, size, {fill = foreground, family = 'Smiley Sans', opacity = 1, spacing = 0, edge = false, anchor = 'start'} = {}) => `<text x="${number(x)}" y="${number(y)}" font-family="${escape(family)}" font-size="${number(size)}" font-weight="400" font-kerning="normal" letter-spacing="${spacing}" text-anchor="${anchor}" fill="${fill}" opacity="${number(opacity)}"${edge ? stroke : ''}>${escape(value)}</text>`;
  const path = (d, color = orange, width = 3, p = 1, opacity = 1) => `<path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linecap="square" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${number(1 - p)}" opacity="${number(opacity)}"/>`;
  const logo = (x, y, width, p = 1) => `<image href="${escape(assetUrl(foreground === ink ? brand.marks.wordmarkOnLight : brand.marks.wordmark))}" x="${x}" y="${y}" width="${width}" height="${number(width * 300 / 930)}" opacity="${number(p)}"/>`;
  if (isPhoto) {
    content.push(`<image href="${escape(assetUrl('assets/photos/mountain-road.jpg'))}" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>`);
    if (bg === 'bright') content.push(`<rect width="1920" height="1080" fill="${paper}" opacity=".72"/>`);
    if (dim > 0) content.push(`<rect width="1920" height="1080" fill="${ink}" opacity="${number(clamp(dim, 0, system.legibility.frameDimMax))}"/>`);
  } else if (!transparent) content.push(`<rect width="1920" height="1080" fill="${bg === 'paper' ? paper : ink}"/>`);
  const artwork = [];
  let x = r.id === 'cover' ? 360 : r.id === 'chapter' ? 490 : r.id === 'label' ? 200 : 260;
  let y = r.id === 'cover' ? 440 : r.id === 'chapter' ? 345 : r.id === 'label' ? 740 : r.id === 'outro' ? 395 : 355;
  const width = r.id === 'chapter' ? 1240 : r.id === 'label' ? 1150 : r.id === 'cover' ? 1200 : 1390;
  const fitted = layoutTitle(title ?? r.title, r.fontSize, width);
  const titleHeight = fitted.lines.length * fitted.size * 1.16;
  if (r.id === 'label') {
    if (position === 'upper-left') y = 230;
    if (position === 'lower-right') x = 1920 - 200 - Math.min(width, Math.max(...fitted.lines.map(units)) * fitted.size);
    y = Math.min(y, 880 - titleHeight);
  }
  const displayFont = fontFamily === 'Hex6 Sans' ? 'Hex6 Sans, Smiley Sans' : 'Smiley Sans';
  const lineReveal = intro(.06, .84);
  const group = [];
  fitted.lines.forEach((line, i) => {
    const p = intro(i * system.staggerSeconds + (r.id === 'label' ? .03 : .12), .68);
    const revealWidth = (width + 150) * p;
    const clip = `${id}-line-${i}`;
    group.push(`<defs><clipPath id="${clip}" clipPathUnits="userSpaceOnUse"><path d="M${x - 12} ${y - fitted.size}H${number(x + revealWidth)}L${number(x + revealWidth - 84)} ${number(y + titleHeight)}H${x - 12}Z"/></clipPath></defs>`);
    group.push(`<g clip-path="url(#${clip})" transform="translate(${number(24 * (1 - p))} 0)">${text(line, x, y + fitted.size * .87 + i * fitted.size * 1.16, fitted.size, {family: displayFont, edge: true})}</g>`);
  });
  const sub = String(subtitle ?? r.subtitle);
  const subSize = r.id === 'label' ? 28 : 30;
  const subWidth = Math.max(1, units(sub) * subSize);
  const subY = y + titleHeight + (r.id === 'label' ? 38 : 55);
  const subOpacity = intro(r.id === 'label' ? .08 : .25, .6);
  const subText = text(sub, x, subY, Math.min(subSize, width / Math.max(subWidth / subSize, 1)), {family: 'Smiley Sans', opacity: subOpacity, spacing: 2, edge: true});
  if (r.id === 'cover') {
    artwork.push(path('M300 400V260L340 220H510 M1410 220H1580L1620 260V390 M300 810V860H470 M1460 860H1620V760', foreground, 3));
    artwork.push(text('06 / THE EXPLORER', 360, 310, 34, {family: 'Hex6 Sans', edge: true}));
    artwork.push(`<path d="M304 424L322 405V650L304 669Z" fill="${orange}"/>`);
    artwork.push(...group, subText, logo(1400, 770, 200));
  } else if (r.id === 'opener') {
    artwork.push(text('HEX6 / FIELD NOTES', 150, 130, 28, {opacity: intro(0, .4), edge: true}), logo(1540, 85, 230, intro(.12, .6)));
    artwork.push(`<text x="1330" y="930" font-family="Hex6 Sans" font-size="400" fill="none" stroke="${slate}" stroke-width="2" opacity=".45">06</text>`);
    artwork.push(path('M130 210H195L227 178H390 M170 300V730L210 770 M150 900H390L435 855H1190', orange, 4, lineReveal));
    artwork.push(`<path d="M${number(178 + 970 * (1 - intro(.1, .7)))} 340l18 -18v180l-18 18Z" fill="${orange}" opacity="${number(intro(0, .2))}"/>`);
    artwork.push(text('PERSONAL JOURNAL / 06', x, 265, 30, {fill: orange, opacity: intro(.05, .4), family: 'Hex6 Sans'}));
    artwork.push(...group, subText);
  } else if (r.id === 'chapter') {
    artwork.push(text(r.number, 110, 560, 200, {fill: orange, family: 'Hex6 Sans', opacity: intro(0, .6)}));
    artwork.push(path('M400 210V750L440 790H1680 M490 240H650', foreground, 3, lineReveal));
    artwork.push(`<path d="M${number(400 + 250 * (1 - intro(0, .8)))} 210l22 -22v190l-22 22Z" fill="${orange}"/>`);
    artwork.push(text('CHAPTER / ' + r.number, x, 280, 30, {fill: foreground, family: 'Hex6 Sans', opacity: intro(.05, .5), edge: true}));
    artwork.push(...group, subText, logo(1500, 885, 230, intro(.15, .6)));
  } else if (r.id === 'label') {
    artwork.push(path(`M${x - 25} ${y - 30}h-28l-20 20v${number(titleHeight + 22)}h34`, orange, 4, intro(0, .7)));
    artwork.push(...group, subText);
  } else {
    // One open corner: equal top/left inset, ending with the title block.
    // Keep the subtitle and signature clear of framing lines.
    const cornerX = x - 60, cornerY = y - 60;
    artwork.push(path(`M${x + 100} ${cornerY}H${cornerX + 24}L${cornerX} ${cornerY + 24}V${number(y + titleHeight - 12)}`, orange, 3, lineReveal));
    artwork.push(...group, subText, logo(x, Math.min(900, subY + 70), 260, intro(.4, .6)));
  }
  content.push(`<g opacity="${number(visible)}" transform="translate(${number(exitProgress * 32)} 0)">${artwork.join('')}</g>`);
  return {svg: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" role="img" aria-label="${escape(r.name + '：' + (title ?? r.title))}">${content.join('')}</svg>`, timing, frame: Math.round(frame), phase, warning: fitted.warning, role: r.id};
}
