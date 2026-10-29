import { readFile, writeFile } from 'node:fs/promises';

// Hand-traced outlines from the large "01 品牌 Logo / Wordmark" specimen in
// assets/reference/hex6-visual-direction.png. Coordinates follow a 4× view of
// that specimen. These paths deliberately contain no typeset glyphs.
const brand = JSON.parse(await readFile(new URL('../tokens/brand.json', import.meta.url), 'utf8'));
const colors = Object.fromEntries(Object.entries(brand.colors).map(([key, color]) => [key, color.value]));

// The 6 bowl, counter and short chamfer share the x crossing centre y=209.5.
const sixOffsetX = -18.172;
const shapes = {
  h: 'M46 106L115 56V177L230 142V110L295 43V269Q290 278 275 287L249 299H230V194L116 227V255L46 299Z',
  e: 'M384 128H448C490 128 514 151 514 190C514 217 495 235 466 235H369C373 249 381 256 398 256H510L474 299H384C335 299 306 268 306 217V210C306 160 336 128 384 128ZM368 194H456C456 181 452 174 443 174H386C375 174 370 181 368 194Z',
  x: 'M501 128H572L614 171L655 128H726L650 210L731 299H657L610 248L560 299H489L572 209Z',
  six: 'M839.357 41H920L858.556 120H886C930 120 958 149 958 190V229C958 270 930 299 886 299H770.634L708 227V192ZM799 180L775 206V213L799 239H868C885 239 895 229 895 218V201C895 190 885 180 868 180Z',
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
