import {spawnSync, spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {dirname, resolve} from 'node:path';
import {createRequire} from 'node:module';

const root = fileURLToPath(new URL('../', import.meta.url));
const require = createRequire(new URL('../studio/package.json', import.meta.url));
const cli = resolve(dirname(require.resolve('@remotion/cli/package.json')), 'remotion-cli.js');
const copy = spawnSync(process.execPath, ['remotion/copy-assets.mjs', 'studio/public/hex6'], {cwd: root, stdio: 'inherit'});
if (copy.status !== 0) process.exit(copy.status ?? 1);
const child = spawn(process.execPath, [cli, process.argv[2] ?? 'studio', 'studio/src/index.ts', '--config=studio/remotion.config.ts', '--public-dir=studio/public', ...(process.argv[2] === 'bundle' ? ['--out-dir=studio/dist'] : []), ...process.argv.slice(3)], {cwd: root, stdio: 'inherit'});
for (const signal of ['SIGINT', 'SIGTERM']) process.on(signal, () => child.kill(signal));
child.on('exit', (code) => process.exit(code ?? 1));
