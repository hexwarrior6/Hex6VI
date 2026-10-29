import React, {useEffect, useId, useMemo, useState} from 'react';
import {AbsoluteFill, cancelRender, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {loadFont} from '@remotion/fonts';
import brand from '../tokens/brand.json';
import system from '../templates/motion-system.json';
import {getDurationInFrames, renderMotionFrame} from '../motion/artwork.js';

// Keep SVG image elements stable between frames so cached artwork is not reloaded.
function reactSvg(markup) {
  const root = new DOMParser().parseFromString(markup, 'image/svg+xml').documentElement;
  const names = {'clip-path':'clipPath','font-family':'fontFamily','font-size':'fontSize','font-weight':'fontWeight',
    'font-kerning':'fontKerning','letter-spacing':'letterSpacing','text-anchor':'textAnchor','stroke-width':'strokeWidth',
    'stroke-opacity':'strokeOpacity','stroke-linejoin':'strokeLinejoin','stroke-linecap':'strokeLinecap','paint-order':'paintOrder',
    'stroke-dasharray':'strokeDasharray','stroke-dashoffset':'strokeDashoffset'};
  function convert(node, key) {
    if (node.nodeType === 3) return node.nodeValue;
    if (node.nodeType !== 1) return null;
    const props = {key};
    for (const a of node.attributes) props[names[a.name] || a.name] = a.value;
    if (node === root) props.style = {display:'block',width:'100%',height:'100%'};
    return React.createElement(node.tagName, props, ...[...node.childNodes].map((child,index) => convert(child,index)));
  }
  return convert(root,'artwork');
}

/**
 * Reusable 16:9 frame component. Place assets under public/hex6 with copy-assets.mjs.
 * Label/outro are transparent by default, ready to sit above your own footage.
 * Pass durationInFrames when using this component inside a Sequence.
 */
export function Hex6Motion({role = 'opener', title, subtitle, theme = 'paper', position = 'lower-left',
  background, outline = true, dim = 0, fontFamily = 'Smiley Sans', assetRoot = 'hex6', durationInFrames, still = false}) {
  const frame = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const uid = useId();
  const [handle] = useState(() => delayRender('Load Hex6 fonts and artwork'));
  const asset = path => staticFile([assetRoot.replace(/^\/+|\/+$/g, ''), path].filter(Boolean).join('/'));
  const selectedBackground = background ?? (['label', 'outro'].includes(role) ? 'transparent' : undefined);
  useEffect(() => {
    let active = true, released = false;
    const release = () => {if (!released) {continueRender(handle); released = true;}};
    const imagePaths = role === 'label' ? [] : [brand.marks.wordmark, brand.marks.wordmarkOnLight];
    if (['photo', 'bright'].includes(selectedBackground) || (!selectedBackground && role === 'cover')) imagePaths.push('assets/photos/mountain-road.jpg');
    Promise.all([
      loadFont({family: 'Smiley Sans', url: asset(brand.typography.chinese.woff2), weight: '400'}),
      loadFont({family: 'Hex6 Sans', url: asset(brand.typography.latin.woff2), weight: '400'}),
      ...imagePaths.map(async path => {const image = new Image(); image.src = asset(path); await image.decode();}),
    ]).then(release).catch(error => {if (active) cancelRender(error);});
    return () => {active = false; release();};
  }, [handle, assetRoot, role, selectedBackground]);
  if (Math.abs(width / height - 16 / 9) > .001) throw new Error('Hex6 motion templates support 16:9. Recompose portrait layouts instead of stretching the frame.');
  const duration = durationInFrames ?? getDurationInFrames(system, role, fps);
  const progress = duration <= 1 ? 0 : interpolate(frame, [0, duration - 1], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const artwork = renderMotionFrame({brand, system, role, title, subtitle, theme, position, background: selectedBackground, outline, dim,
    fontFamily, fps, durationInFrames: duration, progress, assetUrl: asset, uid});
  const poster = still ? renderMotionFrame({brand, system, role, title, subtitle, theme, position, background: selectedBackground, outline, dim,
    fontFamily, fps, durationInFrames: duration, progress: artwork.timing.poster / Math.max(1, duration - 1), assetUrl: asset, uid}) : artwork;
  const image = useMemo(() => reactSvg(poster.svg), [poster.svg]);
  return React.createElement(AbsoluteFill, {style: {overflow: 'hidden'}}, image);
}
export const Hex6Cover = props => React.createElement(Hex6Motion, {...props, role: 'cover'});
export const Hex6Title = props => React.createElement(Hex6Motion, {...props, role: 'opener'});
export const Hex6Chapter = props => React.createElement(Hex6Motion, {...props, role: 'chapter'});
export const Hex6Label = props => React.createElement(Hex6Motion, {...props, role: 'label'});
export const Hex6Outro = props => React.createElement(Hex6Motion, {...props, role: 'outro'});
