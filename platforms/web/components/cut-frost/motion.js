// Reverse from the current frame so a quick dismissal never jumps to fully open.
export const exits = new WeakMap();
export function dismissLayer(layer, after) {
  if (layer.hidden || exits.has(layer)) return;
  const finish = () => {
    layer.hidden = true;
    layer.inert = false;
    exits.delete(layer);
    after?.();
  };
  const parts = layer.matches(".modal")
    ? [layer, layer.firstElementChild]
    : [layer];
  const animations = parts
    .flatMap((el) => el.getAnimations())
    .filter((a) => a.animationName?.startsWith("hx-") && a.currentTime > 0);
  if (!animations.length) {
    finish();
    return;
  }
  layer.inert = true;
  exits.set(layer, animations);
  for (const a of animations) {
    a.playbackRate = -220 / 140;
    a.play();
  }
  Promise.allSettled(animations.map((a) => a.finished)).then(() => {
    if (exits.get(layer) === animations) finish();
  });
}
