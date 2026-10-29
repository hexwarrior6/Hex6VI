import {mkdir, copyFile} from 'node:fs/promises';
import {resolve, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
export const files = [
  'assets/marks/wordmark.svg', 'assets/marks/wordmark-dark.svg',
  'assets/marks/wordmark-mono-light.svg', 'assets/marks/wordmark-mono-dark.svg',
  'assets/photos/mountain-road.jpg', 'assets/photos/sources.json',
  'assets/fonts/smiley-sans/SmileySans-Oblique.woff2', 'assets/fonts/smiley-sans/OFL.txt',
  'assets/fonts/hex6-sans/Hex6Sans-Regular.woff2', 'assets/fonts/hex6-sans/OFL-Oxanium.txt',
];
if (!process.argv[2]) throw new Error('Usage: node remotion/copy-assets.mjs /your/video/public/hex6');
const root = fileURLToPath(new URL('../', import.meta.url)), target = resolve(process.argv[2]);
for (const file of files) {
  const destination = resolve(target, file);
  if (destination === resolve(root, file)) throw new Error('Choose the target video public/hex6 directory, not this VI source directory.');
  await mkdir(dirname(destination), {recursive: true}); await copyFile(resolve(root, file), destination);
}
console.log(`Copied ${files.length} Hex6 assets into ${target}`);
