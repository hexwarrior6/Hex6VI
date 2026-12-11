export const photoCardWidth = 3840;
export const photoCardHeight = 2160;

function cover(ctx, image, x, y, width, height) {
  const scale = Math.max(width / image.naturalWidth, height / image.naturalHeight);
  const sourceWidth = width / scale, sourceHeight = height / scale;
  ctx.drawImage(image, (image.naturalWidth - sourceWidth) / 2,
    (image.naturalHeight - sourceHeight) / 2, sourceWidth, sourceHeight, x, y, width, height);
}

export async function createPhotoCardPainter(brand, assetUrl) {
  const wordmark = new Image();
  wordmark.src = assetUrl(brand.marks.wordmarkOnLight);
  await wordmark.decode();

  const {ink, paper, orange, slate} = Object.fromEntries(
    Object.entries(brand.colors).map(([name, color]) => [name, color.value]));
  const backdrop = document.createElement('canvas');
  backdrop.width = 64;
  backdrop.height = 36;
  const backdropContext = backdrop.getContext('2d');
  let backdropPhoto;

  return (ctx, photo, {camera, location, exif}) => {
    const width = photoCardWidth, height = photoCardHeight;
    const inset = photo.naturalWidth <= photo.naturalHeight;
    const footerHeight = 168;
    const photoHeight = inset ? 1772 : height - footerHeight;
    const photoWidth = inset ? Math.round(photoHeight * photo.naturalWidth / photo.naturalHeight) : width;
    const x = (width - photoWidth) / 2;
    const y = inset ? 124 : 0;
    const footerY = y + photoHeight;

    ctx.save();
    if (inset) {
      if (backdropPhoto !== photo) {
        cover(backdropContext, photo, 0, 0, backdrop.width, backdrop.height);
        backdropPhoto = photo;
      }
      ctx.imageSmoothingQuality = 'high';
      ctx.drawImage(backdrop, 0, 0, width, height);
      ctx.globalAlpha = 0.56;
      ctx.fillStyle = ink;
      ctx.fillRect(0, 0, width, height);
      ctx.globalAlpha = 1;
      ctx.strokeStyle = paper;
      ctx.globalAlpha = 0.3;
      ctx.lineWidth = 2;
      ctx.beginPath();
      for (const [cx, cy, dx, dy] of [
        [96, 92, 1, 1], [width - 96, 92, -1, 1],
        [96, height - 92, 1, -1], [width - 96, height - 92, -1, -1],
      ]) {
        ctx.moveTo(cx + dx * 44, cy);
        ctx.lineTo(cx, cy);
        ctx.lineTo(cx, cy + dy * 44);
      }
      ctx.stroke();
      ctx.globalAlpha = 1;
      ctx.fillStyle = paper;
      ctx.fillRect(x - 28, y - 28, photoWidth + 56, photoHeight + footerHeight + 28);
    } else {
      ctx.fillStyle = paper;
      ctx.fillRect(0, footerY, width, footerHeight);
    }
    cover(ctx, photo, x, y, photoWidth, photoHeight);

    const footerInset = Math.min(inset ? 28 : 96, photoWidth * 0.05);
    const logoWidth = Math.min(170, photoWidth * 0.19);
    const logoHeight = logoWidth * 300 / 930;
    const logoX = x + photoWidth - footerInset - logoWidth;
    const middle = footerY + footerHeight / 2;
    const gap = Math.min(26, photoWidth * 0.03);
    const right = logoX - gap * 2 - 4;
    const left = x + footerInset;
    const textWidth = Math.max(1, (right - left - gap) / 2);
    const fontScale = Math.min(1, photoWidth / 720);

    ctx.textBaseline = 'middle';
    ctx.fillStyle = ink;
    ctx.font = `650 ${36 * fontScale}px system-ui, sans-serif`;
    if (camera) ctx.fillText(camera, left, middle - (location ? 19 : 0), textWidth);
    if (location) {
      ctx.fillStyle = slate;
      ctx.font = `400 ${24 * fontScale}px "Hex6 Sans", system-ui, sans-serif`;
      ctx.fillText(location, left, middle + (camera ? 24 : 0), textWidth);
    }
    if (exif) {
      ctx.textAlign = 'right';
      ctx.fillStyle = ink;
      ctx.font = `600 ${32 * fontScale}px system-ui, sans-serif`;
      ctx.fillText(exif, right, middle, textWidth);
    }
    ctx.fillStyle = orange;
    ctx.fillRect(logoX - gap - 4, middle - 31, 4, 62);
    ctx.drawImage(wordmark, logoX, middle - logoHeight / 2, logoWidth, logoHeight);
    ctx.restore();
  };
}
