import { readFile, writeFile } from 'node:fs/promises';

// Hand-traced outlines from the large "01 品牌 Logo / Wordmark" specimen in
// assets/reference/hex6-visual-direction.png. Coordinates follow a 4× view of
// that specimen. These paths deliberately contain no typeset glyphs.
const brand = JSON.parse(await readFile(new URL('../tokens/brand.json', import.meta.url), 'utf8'));
const colors = Object.fromEntries(Object.entries(brand.colors).map(([key, color]) => [key, color.value]));

// Keep e/x and both x/6 diagonal gutters at the same perpendicular distance.
// Preserve the 6's short vertical chamfer at x=708 and its existing counter.
const diagonalGap = 24;
const upperSlope = (650 - 726) / (210 - 128);
const lowerSlope = (731 - 650) / (299 - 210);
const upperOffset = diagonalGap * Math.hypot(1, upperSlope);
const lowerOffset = diagonalGap * Math.hypot(1, lowerSlope);
const coordinate = value => Number(value.toFixed(3));
// The e terminal and the lower-left x edge share the upper-right x slope.
const xLowerLeftX = coordinate(572 + upperSlope * (299 - 209));
const eTerminalTopX = coordinate(572 + upperSlope * (256 - 209) - upperOffset);
const eTerminalBottomX = coordinate(xLowerLeftX - upperOffset);
const sixTopX = coordinate(650 + upperSlope * (41 - 210) + upperOffset);
const sixUpperY = coordinate(210 + (708 - 650 - upperOffset) / upperSlope);
const sixLowerY = coordinate(210 + (708 - 650 - lowerOffset) / lowerSlope);
const sixBottomX = coordinate(650 + lowerSlope * (319 - 210) + lowerOffset);

const shapes = {
  h: 'M46 106L115 56V177L230 142V110L295 43V269Q290 278 275 287L249 299H230V194L116 227V255L46 299Z',
  e: `M384 128H448C490 128 514 151 514 190C514 217 495 235 466 235H369C373 249 381 256 398 256H${eTerminalTopX}L${eTerminalBottomX} 299H384C335 299 306 268 306 217V210C306 160 336 128 384 128ZM368 194H456C456 181 452 174 443 174H386C375 174 370 181 368 194Z`,
  x: `M501 128H572L614 171L655 128H726L650 210L731 299H657L610 248L560 299H${xLowerLeftX}L572 209Z`,
  six: `M${sixTopX} 41H920L843 140H886C930 140 958 169 958 210V244C958 286 929 319 885 319H${sixBottomX}L708 ${sixLowerY}V${sixUpperY}ZM799 195L775 226V233L800 254H867C885 254 895 244 895 230V222C895 205 886 195 868 195Z`,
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
  <path fill="${accent}" fill-rule="evenodd" d="${shapes.six}"/>
</svg>
`;
}

const root = new URL('../assets/marks/', import.meta.url);
await writeFile(new URL('wordmark.svg', root), svg(colors.paper, 'light lettering for dark backgrounds'));
await writeFile(new URL('wordmark-dark.svg', root), svg(colors.ink, 'dark lettering for light backgrounds'));
await writeFile(new URL('wordmark-mono-light.svg', root), svg(colors.paper, 'single-color light', colors.paper));
await writeFile(new URL('wordmark-mono-dark.svg', root), svg(colors.ink, 'single-color dark', colors.ink));
console.log('Built four font-independent Hex6 wordmark SVGs.');
