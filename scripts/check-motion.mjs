import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {getDurationInFrames, getTiming, renderMotionFrame} from '../motion/artwork.js';
const root = new URL('../', import.meta.url);
const brand = JSON.parse(await readFile(new URL('tokens/brand.json', root)));
const system = JSON.parse(await readFile(new URL('templates/motion-system.json', root)));
assert.throws(() => getDurationInFrames(system, 'unknown'), /Unknown Hex6/);
assert.deepEqual(system.roles.map(r => r.id), ['cover','opener','chapter','label','outro']);
for (const role of system.roles) {
  for (const fps of [24,30,60]) {
    const duration = getDurationInFrames(system, role.id, fps);
    const t = getTiming(system, role.id, fps);
    assert.equal(t.duration,duration);
    const draw = progress => renderMotionFrame({brand,system,role:role.id,fps,progress,uid:'check'});
    for (const p of [0,.1,.25,.5,.8,1]) {
      const a = draw(p); assert.equal(a.svg,draw(p).svg,'Frames must be deterministic');
      assert(!/NaN|Infinity|<filter|feGaussianBlur|<animate|@keyframes|radial-gradient/.test(a.svg));
    }
    if (role.id !== 'cover') {
      assert.equal(draw(0).phase,'入场');assert.equal(draw(1).phase,'退场');
      assert.equal(draw(t.poster/(duration-1)).phase,'停留');
      assert(draw(1).svg.includes('<g opacity="0"'));
    }
  }
}
for (const role of ['label','outro']) {
  const a=renderMotionFrame({brand,system,role,background:'transparent',progress:.5});
  assert(!a.svg.includes('<rect width="1920" height="1080"'));
}
const escaped=renderMotionFrame({brand,system,role:'opener',title:'<script> & "A"',progress:.5}).svg;
assert(!escaped.includes('<script>'));assert(escaped.includes('&lt;script&gt;'));
const long=renderMotionFrame({brand,system,role:'opener',title:'沿着自己的方向继续探索每一次新的发现与生活的另一种可能'.repeat(2),progress:.5});
assert(!long.svg.includes('NaN'));assert(long.warning);
console.log('Motion: five roles, deterministic 24/30/60 fps frames, phase boundaries, transparent overlays and safe text verified.');
