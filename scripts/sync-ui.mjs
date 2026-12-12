import { cp, mkdir, readFile, readdir } from 'node:fs/promises';

const source = new URL('../node_modules/@hexwarrior6/web-ui/src/', import.meta.url);
const target = new URL('../platforms/web/components/cut-frost/', import.meta.url);
const lock = JSON.parse(await readFile(new URL('../package-lock.json', import.meta.url)));
const installed = JSON.parse(await readFile(new URL('../package.json', source)));
if (installed.version !== lock.packages['node_modules/@hexwarrior6/web-ui'].version) {
  throw new Error('Run npm ci to install the locked Web UI version');
}
const checking = process.argv.includes('--check');
const runtime = name => /\.(js|css)$/.test(name);
const files = (await readdir(source)).filter(runtime);
if (!checking) await mkdir(target, { recursive: true });
for (const name of await readdir(target)) {
  if (runtime(name) && !files.includes(name)) throw new Error('Obsolete Web UI file: ' + name);
}
for (const name of files) {
  const from = new URL(name, source);
  const to = new URL(name, target);
  if (!checking) await cp(from, to);
  else if (!(await readFile(from)).equals(await readFile(to))) {
    throw new Error('Run npm run assets:ui-web to refresh ' + name);
  }
}
