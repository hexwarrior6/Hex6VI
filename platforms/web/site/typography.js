export function chineseSpecimen() {
  return `<div class="cn-specimen"><div class="font-sample-label"><span>得意黑</span><span>SMILEY SANS</span></div><h2 data-cn-preview>探索更多，<br>创造更好的自己<span class="orange">。</span></h2><p>斜向的字身与舒展的笔画，为标题保留向前的动势。</p></div><div class="cn-controls"><label for="cn-preview-input">预览文字<input class="hex6-field" id="cn-preview-input" maxlength="32" value="探索更多，创造更好的自己。"></label></div><div class="type-role-notes"><div><span class="micro">展示 / DISPLAY</span><p>得意黑用于中英文标题与混排，适合日常内容；保持自然字形，留足行距。</p></div><div><span class="micro">阅读 / BODY</span><p>正文与操作界面使用系统黑体，以清晰、稳定的阅读体验为先。</p></div></div><div class="type-scale"><div><span>大标题</span><span class="scale-display">探索更多</span><code>40 px</code></div><div><span>章节标题</span><span class="scale-heading">创造更好的自己</span><code>24 px</code></div><div><span>正文</span><span>记录每一次发现，留下自己的视角。</span><code>14 px</code></div></div><div class="font-source-links"><a href="../../../assets/fonts/smiley-sans/SmileySans-Oblique.ttf" download>下载得意黑 ↓ TTF</a></div>`;
}

export function latinSpecimen() {
  const symbols = `! " # $ % & ' ( ) * + , - . / : ; < = > ? @ [ \\ ] ^ _ \` { | } ~ – — ‘ ’ “ ” · •`.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
  return `<div class="latin-poster"><span class="panel-label">HEX6 SANS / REGULAR</span><h2>Build<br><span>Your Next</span></h2><span class="latin-poster-note">EXPLORE / CREATE / CONNECT</span></div><div class="latin-alphabet"><div><span class="micro">大写 / UPPERCASE</span><p>ABCDEFGHIJKLMNOPQRSTUVWXYZ</p></div><div><span class="micro">小写 / LOWERCASE</span><p>abcdefghijklmnopqrstuvwxyz</p></div><div><span class="micro">数字 / NUMERALS</span><p>0123456789</p></div><div><span class="micro">符号 / SYMBOLS</span><p class="latin-symbol-strip" tabindex="0" aria-label="特殊符号，可横向滚动">${symbols}</p></div></div><div class="latin-controls"><label for="latin-preview-input">预览文字<input class="hex6-field" id="latin-preview-input" maxlength="60" value="Explore more. Build a better me."></label></div><div id="latin-preview" class="latin-live-preview" aria-live="polite">Explore more. Build a better me.</div><div class="type-role-notes"><div><span class="micro">HEX6 SANS / REGULAR</span><p>几何字形与斜切收笔，延续字标的视觉语言。</p></div><div><span class="micro">应用 / APPLICATION</span><p>品牌感鲜明的英文标题与署名用 Hex6 Sans；日常英文也可用得意黑。</p></div></div><div class="font-source-links"><a href="../../../assets/fonts/hex6-sans/specimen.svg" target="_blank" rel="noopener">完整字体样张 ↗</a><a href="../../../assets/fonts/hex6-sans/Hex6Sans-Regular.zip" download>下载字体包 ↓ ZIP</a></div>`;
}

export async function initializeTypography({ toast, onChange }) {
  const fonts = await Promise.allSettled([
    document.fonts.load('400 24px "Hex6 Sans"'),
    document.fonts.load('400 24px "Smiley Sans"'),
  ]);
  if (fonts.some(result => result.status !== 'fulfilled' || result.value.length === 0)) toast('部分字体加载失败，请刷新重试');
  document.querySelector('#cn-preview-input').addEventListener('input', e => {
    const node = document.querySelector('[data-cn-preview]');
    const text = e.target.value || '探索更多，创造更好的自己。';
    const split = text.indexOf('，');
    node.replaceChildren();
    if (split >= 0) node.append(document.createTextNode(text.slice(0,split+1)), document.createElement('br'), document.createTextNode(text.slice(split+1)));
    else node.textContent = text;
  });
  document.querySelector('#latin-preview-input').addEventListener('input', e => {
    document.querySelector('#latin-preview').textContent = e.target.value || 'Explore more. Build a better me.';
  });
  onChange?.();
}
