export async function createWatermarkPainter(brand, assetUrl = path => path) {
  const files = { brand: brand.marks.wordmark, paper: brand.marks.wordmarkMonoLight, ink: brand.marks.wordmarkMonoDark };
  const images = Object.fromEntries(await Promise.all(Object.entries(files).map(async ([key,path]) => {
    const image = new Image(); image.src = assetUrl(path); await image.decode(); return [key,image];
  })));
  function font(size, settings) {
    return `${settings.fontWeight || 400} ${size}px ${JSON.stringify(settings.fontFamily || brand.typography.latin.family)}, ${JSON.stringify(settings.chineseFontFamily || 'Smiley Sans')}, sans-serif`;
  }
  function measure(ctx,short,settings) {
    const width = short*settings.sizePercent/100, logoHeight = width*300/930;
    const hasLabel = settings.style !== 'logo' && settings.label.trim().length > 0;
    let fontSize = width*(settings.style === 'text' ? .16 : .1);
    ctx.save(); ctx.fontKerning = "normal"; ctx.font = font(fontSize,settings);
    if (settings.style !== 'text' && hasLabel) {
      fontSize *= Math.min(1,width/Math.max(1,ctx.measureText(settings.label).width));
      ctx.font = font(fontSize,settings);
    }
    const textWidth=ctx.measureText(settings.label).width;
    ctx.restore();
    const gap=width*.07;
    return { width: settings.style === 'text' ? Math.max(1,textWidth) : width,
      height: settings.style === 'text' ? fontSize*1.3 : logoHeight+(hasLabel?gap+fontSize*1.3:0),
      logoHeight,fontSize,gap,hasLabel };
  }
  function paintAt(ctx,x,y,layout,settings) {
    const { width,logoHeight,fontSize,gap,hasLabel } = layout;
    ctx.save(); ctx.globalAlpha = settings.opacityPercent/100;
    if (settings.style !== 'text') ctx.drawImage(images[settings.colorToken],x,y,width,logoHeight);
    if (hasLabel) {
      ctx.fillStyle = brand.colors[settings.colorToken === 'brand' ? 'paper' : settings.colorToken].value;
      ctx.font = font(fontSize,settings); ctx.fontKerning = "normal"; ctx.textBaseline='top';
      ctx.textAlign = settings.style === 'text' ? 'left' : 'center';
      ctx.fillText(settings.label, settings.style === 'text' ? x : x+width/2, settings.style === 'text' ? y : y+logoHeight+gap);
    }
    ctx.restore();
  }
  function paint(ctx,width,height,settings) {
    const short = Math.min(width,height), inset = short*settings.marginPercent/100;
    const layout=measure(ctx,short,settings);
    if (layout.width > width-inset*2) {
      const ratio=(width-inset*2)/layout.width;
      for (const key of ['width','height','logoHeight','fontSize','gap']) layout[key] *= ratio;
    }
    const x=settings.position.endsWith('right') ? width-inset-layout.width : inset;
    const y=settings.position.startsWith('bottom') ? height-inset-layout.height : inset;
    paintAt(ctx,x,y,layout,settings);
  }
  function transparent(settings) {
    const canvas = document.createElement('canvas'), ctx=canvas.getContext('2d');
    const layout=measure(ctx,4000,settings), padding=20;
    canvas.width=Math.ceil(layout.width+padding*2);canvas.height=Math.ceil(layout.height+padding*2);
    paintAt(ctx,padding,padding,layout,settings);
    return canvas;
  }
  return { paint, transparent };
}
