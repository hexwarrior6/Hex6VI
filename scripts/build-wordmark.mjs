import { readFile, writeFile } from 'node:fs/promises';

// Hand-traced outlines from the large "01 品牌 Logo / Wordmark" specimen in
// assets/reference/hex6-visual-direction.png. Coordinates follow a 4× view of
// that specimen. These paths deliberately contain no typeset glyphs.
const brand = JSON.parse(await readFile(new URL('../tokens/brand.json', import.meta.url), 'utf8'));
const colors = Object.fromEntries(Object.entries(brand.colors).map(([key, color]) => [key, color.value]));

// Balance upper/lower optical gaps without forcing parallel edges.
// Retain the short 35-unit chamfer; halve the balanced optical gap
// by translating the unchanged 6 another 15.25 source units left.
const sixOffsetX = -23.25;
const shapes = {
  h: 'M46 106L115 56V177L230 142V110L295 43V269Q290 278 275 287L249 299H230V194L116 227V255L46 299Z',
  e: 'M384 128H448C490 128 514 151 514 190C514 217 495 235 466 235H369C373 249 381 256 398 256H510L474 299H384C335 299 306 268 306 217V210C306 160 336 128 384 128ZM368 194H456C456 181 452 174 443 174H386C375 174 370 181 368 194Z',
  x: 'M501 128H572L614 171L655 128H726L650 210L731 299H657L610 248L560 299H489L572 209Z',
  six: 'M839.357 41H920L843 140H886C930 140 958 169 958 210V244C958 286 929 319 885 319H781.654L708 225.73V190.73ZM799 195L775 226V233L800 254H867C885 254 895 244 895 230V222C895 205 886 195 868 195Z',
};

function svg(foreground, variant, accent = colors.orange) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 30 930 300" role="img" aria-labelledby="title desc">
  <title id="title">Hex6 — ${variant}</title>
  <desc id="desc">Accepted outline reconstruction of the four-character wordmark in the supplied visual reference. No font dependency.</desc>
  <g fill="${foreground}" fill-rule="evenodd">
    <path d="${shapes.h}"/>
    <path d="${shapes.e}"/>
    <path d="${shapes.x}"/>
  </g>
  <path transform="translate(${sixOffsetX} 0)" fill="${accent}" fill-rule="evenodd" d="${shapes.six}"/>
</svg>
`;
}

const root = new URL('../assets/marks/', import.meta.url);
await writeFile(new URL('wordmark.svg', root), svg(colors.paper, 'light lettering for dark backgrounds'));
await writeFile(new URL('wordmark-dark.svg', root), svg(colors.ink, 'dark lettering for light backgrounds'));
await writeFile(new URL('wordmark-mono-light.svg', root), svg(colors.paper, 'single-color light', colors.paper));
await writeFile(new URL('wordmark-mono-dark.svg', root), svg(colors.ink, 'single-color dark', colors.ink));
console.log('Built four font-independent Hex6 wordmark SVGs.');
