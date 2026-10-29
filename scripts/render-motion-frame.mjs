// Render a settled frame with embedded image assets for portable SVG export.
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve, extname} from 'node:path';
import {getTiming, renderMotionFrame} from '../motion/artwork.js';
const root = fileURLToPath(new URL('../', import.meta.url));
const brand = JSON.parse(readFileSync(resolve(root, 'tokens/brand.json')));
const system = JSON.parse(readFileSync(resolve(root, 'templates/motion-system.json')));
const role = process.argv[2] || 'opener';
if (!system.roles.some(r => r.id === role)) throw new Error(`Unknown motion role: ${role}`);
const timing = getTiming(system, role, 30);
const assetUrl = path => {
  const mime = extname(path) === '.svg' ? 'image/svg+xml' : 'image/jpeg';
  return `data:${mime};base64,${readFileSync(resolve(root, path)).toString('base64')}`;
};
const result = renderMotionFrame({brand, system, role, progress: timing.poster / Math.max(1, timing.duration - 1), background: ['label','outro'].includes(role) ? 'transparent' : undefined, assetUrl, uid: 'still'});
process.stdout.write(result.svg);
