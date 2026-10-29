export function chineseSpecimen() {
  return `<div class="cn-comparison">
    <section class="cn-font-sample smiley-sample"><div class="font-sample-label"><span>01 / 得意黑</span><span>SMILEY SANS</span></div><h2 data-cn-preview>探索更多，<br>创造更好的自己<span class="orange">。</span></h2><p>窄斜字身与舒展的弯钩，用于有探索感的大标题。</p></section>
    <section class="cn-font-sample ding-sample"><div class="font-sample-label"><span>02 / 钉钉进步体</span><span id="ding-status">正在载入字体</span></div><h2 data-cn-preview>探索更多，<br>创造更好的自己<span class="orange">。</span></h2><p>对照斜向动势与圆角转折。原始字体与授权说明一并收录。</p></section>
  </div><div class="cn-controls"><label for="cn-preview-input">对照文字<input id="cn-preview-input" maxlength="32" value="探索更多，创造更好的自己。"></label><div class="font-choice"><label for="cn-font">应用到全册标题<select id="cn-font"><option value="smiley">得意黑 · 试用</option><option value="ding" disabled>钉钉进步体 · 对照</option></select></label><label class="upload-button" for="ding-font-input">载入本机钉钉体</label><input type="file" id="ding-font-input" class="visually-hidden" accept=".ttf,.otf"></div><p id="cn-font-note" class="fine-print">正在载入字体。字体选择仅影响本机预览，不代表最终定稿。</p></div><div class="type-role-notes"><div><span class="micro">DISPLAY / 标题</span><p>用个性字形表达方向与情绪，保留充足留白。</p></div><div><span class="micro">BODY / 正文</span><p>长文、说明与界面继续使用清晰的系统黑体。</p></div></div><div class="font-source-links"><a href="assets/fonts/smiley-sans/SmileySans-Oblique.ttf" download>得意黑 TTF ↓</a><a href="https://github.com/atelier-anchor/smiley-sans" target="_blank" rel="noopener">得意黑官方 ↗</a><a href="assets/fonts/dingtalk/Legal-Notice.pdf" target="_blank" rel="noopener">钉钉体授权说明 ↗</a></div>`;
}

export function latinSpecimen() {
  return `<div class="latin-poster"><span class="panel-label">HEX6 MONO / FIXED-WIDTH TRIAL</span><h2>Build<br><span>Your Next</span></h2><span class="latin-poster-note">CHAMFERED / OPEN / GEOMETRIC</span></div><div class="latin-alphabet"><div><span class="micro">UPPERCASE</span><p>ABCDEFGHIJKLMNOPQRSTUVWXYZ</p></div><div><span class="micro">LOWERCASE</span><p>abcdefghijklmnopqrstuvwxyz</p></div><div><span class="micro">NUMERALS & MARKS</span><p>0123456789 / + & ! ? ( )</p></div></div><div class="latin-controls"><label for="latin-preview-input">试排英文<input id="latin-preview-input" maxlength="60" value="Explore / Create / Connect"></label><label for="latin-font">英文字体对照<select id="latin-font"><option value="Hex6 Mono">Hex6 Mono · 等宽试验</option><option value="Hex6 Sans">Hex6 Sans · 比例版 1.2</option><option value="JetBrains Mono">JetBrains Mono · 代码字体参考</option><option value="Smiley Sans">得意黑 · 英文字形</option></select></label><label for="latin-weight">字重<select id="latin-weight"><option value="300">Light</option><option value="400" selected>Regular</option><option value="500">Medium</option><option value="700">Bold</option><option value="800">ExtraBold</option></select></label></div><div id="latin-preview" class="latin-live-preview" aria-live="polite">Explore / Create / Connect</div><pre class="latin-code-proof" aria-label="等宽对齐试排">iiii llll 1111
mmmm wwww uuuu
XXXX xxxx 0000</pre><div class="font-prototype-note"><p>等宽版每字占 720 单位，重画窄格内的 m / w，并按垂直厚度校准 X。比例版同步更新；两版均含 104 个字符、五档字重。可切换 JetBrains Mono 对照实际阅读效果。</p></div><div class="font-source-links"><a data-latin-download href="assets/fonts/hex6-mono/Hex6Mono-Regular.ttf" download>安装字体 ↓ TTF</a><a data-latin-download href="assets/fonts/hex6-mono/Hex6Mono-Regular.woff2" download>网页字体 ↓ WOFF2</a><a data-latin-download href="assets/fonts/hex6-mono/specimen.json" download>字符与间距 ↓ JSON</a><a href="assets/reference/hex6-sans-sketch.png" target="_blank" rel="noopener">查看手稿 ↗</a><a href="assets/fonts/DESIGN.md" target="_blank" rel="noopener">设计依据与尺寸 ↗</a><a data-latin-download href="assets/fonts/hex6-mono/contour-proof.svg" target="_blank" rel="noopener">放大检查轮廓 ↗</a><a data-latin-download href="assets/fonts/hex6-mono/Hex6Mono-family.zip" download>全套五字重 ↓ ZIP</a></div>`;
}

// Keep original font binaries and notices together in this personal-use repository.
// The optional chooser can temporarily preview another locally supplied copy.
export async function initializeTypography({ toast, onChange }) {
  const primary = await Promise.allSettled([
    document.fonts.load('400 24px "Hex6 Sans"'),
    document.fonts.load('400 24px "Hex6 Mono"'),
    document.fonts.load('400 24px "JetBrains Mono"'),
    document.fonts.load('400 24px "Smiley Sans"'),
  ]);
  const loaded = primary.every(r => r.status === 'fulfilled' && r.value.length > 0);
  document.querySelector('#cn-font-note').textContent = loaded
    ? '已载入得意黑与 Hex6 英文标题字体。原始字体与授权说明已在仓库归档。'
    : '部分字体未载入，当前可能显示回退字体。请检查字体文件后刷新。';
  let dingReady = false;
  const setDingReady = () => {
    dingReady = true;
    document.querySelector('#ding-status').textContent = '字体已载入';
    document.querySelector('#cn-font option[value=ding]').disabled = false;
    document.querySelector('.ding-sample').classList.add('font-loaded');
  };
  try {
    const font = new FontFace('DingTalk JinBuTi', 'url("assets/fonts/dingtalk/DingTalk-JinBuTi.ttf")');
    await font.load();
    document.fonts.add(font); setDingReady();
  } catch {
    document.querySelector('#ding-status').textContent = '本机未载入 · 下方可选择字体';
    document.querySelector('.ding-sample [data-cn-preview]').textContent = '请载入官方字体文件';
  }
  document.querySelector('#cn-font').addEventListener('change', e => {
    const family = e.target.value === 'ding' ? '"DingTalk JinBuTi"' : '"Smiley Sans"';
    document.documentElement.style.setProperty('--font-display-cn', `${family}, "PingFang SC", sans-serif`);
    onChange?.();
  });
  document.querySelector('#cn-preview-input').addEventListener('input', e => {
    const text = e.target.value || '探索更多，创造更好的自己。';
    document.querySelectorAll('[data-cn-preview]').forEach((node,i) => {
      if (i === 1 && !dingReady) return;
      const split = text.indexOf('，');
      node.replaceChildren();
      if (split >= 0) node.append(document.createTextNode(text.slice(0,split+1)), document.createElement('br'), document.createTextNode(text.slice(split+1)));
      else node.textContent = text;
    });
  });
  document.querySelector('#latin-preview-input').addEventListener('input', e => {
    document.querySelector('#latin-preview').textContent = e.target.value || 'Explore / Create / Connect';
  });
  const applyLatin = async () => {
    const family = document.querySelector('#latin-font').value;
    const own = family.startsWith('Hex6');
    const weight = document.querySelector('#latin-weight');
    weight.disabled = !own;
    if (!own) weight.value = '400';
    await document.fonts.load(`${weight.value} 24px "${family}"`);
    document.documentElement.style.setProperty('--font-display-en', `"${family}", monospace`);
    document.documentElement.style.setProperty('--font-display-weight', weight.value);
    document.querySelector('.latin-poster .panel-label').textContent = `${family.toUpperCase()} / ${family === 'Hex6 Mono' ? 'FIXED-WIDTH TRIAL' : own ? 'PROPORTIONAL 1.2' : 'REFERENCE'}`;
    document.querySelectorAll('[data-latin-download]').forEach(link => {
      link.hidden = !own;
      if (own) link.href = link.getAttribute('href').replace(/hex6-(mono|sans)/g, family === 'Hex6 Mono' ? 'hex6-mono' : 'hex6-sans').replace(/Hex6(Mono|Sans)/g, family.replace(' ', ''));
    });
    onChange?.();
  };
  document.querySelector('#latin-font').addEventListener('change', applyLatin);
  document.querySelector('#latin-weight').addEventListener('change', applyLatin);
  document.querySelector('#ding-font-input').addEventListener('change', async e => {
    const file = e.target.files[0]; if (!file) return;
    try {
      const bytes = await file.arrayBuffer();
      if (!isDingTalkFont(bytes)) throw new Error('Select the official DingTalk JinBuTi font');
      const face = new FontFace('DingTalk JinBuTi',bytes);
      await face.load(); document.fonts.add(face); setDingReady();
      document.querySelector('#cn-preview-input').dispatchEvent(new Event('input'));
      toast('钉钉进步体已在本机载入');
    } catch { toast('请选择官方钉钉进步体 TTF / OTF 文件'); }
    finally { e.target.value = ''; }
  });
  onChange?.();
  return { primaryLoaded: loaded, dingLoaded: dingReady };
}

function isDingTalkFont(buffer) {
  const view = new DataView(buffer);
  const ascii = (offset,length) => new TextDecoder('ascii').decode(new Uint8Array(buffer,offset,length));
  for (let i=0;i<view.getUint16(4);i++) {
    const table = 12+i*16;
    if (ascii(table,4) !== 'name') continue;
    const start = view.getUint32(table+8), count = view.getUint16(start+2), strings = start+view.getUint16(start+4);
    for (let j=0;j<count;j++) {
      const record = start+6+j*12, platform = view.getUint16(record), id = view.getUint16(record+6);
      if (![1,4,6].includes(id)) continue;
      const length=view.getUint16(record+8), offset=strings+view.getUint16(record+10);
      const text = new TextDecoder(platform===0||platform===3 ? 'utf-16be' : 'ascii').decode(new Uint8Array(buffer,offset,length));
      if (/DingTalk.*JinBuTi|钉钉进步体/i.test(text)) return true;
    }
  }
  return false;
}
