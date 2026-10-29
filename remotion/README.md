# Hex6 motion components for Remotion

Five reusable components share the same deterministic SVG frame renderer as the VI reader. This folder is an adapter for an **existing Remotion 4 project**, while `../studio/` in the full VI checkout is the local preview host. The reader remains dependency-free HTML/CSS/JS.

## Preview in this repository

In the full VI checkout, run `npm run studio` from the repository root, then open the URL printed by Remotion (normally http://localhost:3000). The installed project in `studio/` registers all five examples and automatically copies local runtime assets. Run `npm --prefix studio ci` to restore dependencies on another machine. The VI reader itself remains buildless. The downloadable motion ZIP does not include `studio/`; serve its `index.html` for a browser preview or follow the integration steps below in an existing video project.

## Add to a video project

1. Copy this folder together with `motion/artwork.js`, `tokens/brand.json` and `templates/motion-system.json` into a `hex6/` source folder in the target project, preserving their relative paths. The downloadable ZIP already groups these files.
2. In that video project, add the matching font loader if it is not already present:

   ```sh
   npx remotion add @remotion/fonts
   ```

3. From this VI repository or the extracted kit, copy the bundled runtime assets into the target public directory:

   ```sh
   node remotion/copy-assets.mjs /path/to/video/public/hex6
   ```

4. Import a component in the video project:

   ```tsx
   import {Sequence} from 'remotion';
   import {Hex6Label} from './hex6/remotion/Hex6Motion';

   // Components inside a Sequence receive a local frame, starting at zero.
   // Pass the Sequence duration so the exit occurs at the correct time.
   <Sequence from={90} durationInFrames={120}>
     <Hex6Label
       title="沿着山路，慢慢走"
       subtitle="FIELD NOTE / 01"
       durationInFrames={120}
       theme="paper"
       position="lower-left"
     />
   </Sequence>
   ```

For ready-made registrations, include `Hex6Compositions` from `Compositions.js` inside the existing Root. Each role has its own registration. The cover is a Still; other examples use 30 fps and 1920 × 1080. Keep the registration duration and `durationInFrames` prop in sync when editing them.

## Props

| Prop | Meaning |
| --- | --- |
| `title`, `subtitle` | Text; `\n` explicitly breaks a title line |
| `durationInFrames` | Total segment duration at the actual composition fps; adjusts the hold while preserving entry/exit seconds |
| `theme` | `paper` or `ink` for light/dark text; inferred from background when omitted |
| `position` | Label only: `lower-left`, `upper-left`, `lower-right` |
| `background` | `transparent`, `photo`, `bright`, `dark`, `paper`; all roles default to transparent |
| `outline` | Optional fine contrasting contour; default true; applied to footage and transparent backgrounds |
| `dim` | Optional uniform full-frame dim, 0–0.35; default 0, no diffuse shadow |
| `fontFamily` | `Smiley Sans` by default; `Hex6 Sans` for brand-led English |
| `assetRoot` | Folder inside `public/`, default `hex6` |
| `still` | Hold the settled pose for a moving role |

`Hex6Cover`, `Hex6Title`, `Hex6Chapter`, `Hex6Label` and `Hex6Outro` wrap the common `Hex6Motion` component. Every role can sit above your actual video layer; the example photograph is opt-in. Choose the role by information hierarchy, then set the background independently. For standalone MG use `background="dark"` with `theme="paper"`, or `background="paper"` with `theme="ink"`. The supplied Studio registrations use `photo` to demonstrate footage overlays; change their background/theme props for either presentation. The supplied package does not include or edit a video or audio timeline.

## Rendering contract

`useCurrentFrame()` and `useVideoConfig().fps` drive normalized frame progress through Remotion's `interpolate()`. The shared frame renderer owns the actual reveal, path drawing and exit. It uses no CSS animation, timers, randomness, particles, blur or shadow filters. Local fonts and required artwork are awaited with `delayRender` and `@remotion/fonts`.

Coordinates use a 1920 × 1080 design space and scale uniformly for 16:9, including 4K. Portrait frames require new layouts and are rejected rather than stretched. The reader offers reduced-motion support; video rendering itself is deterministic and independent of OS animation preferences.

The reference design and usage rules are in [docs/MOTION.md](../docs/MOTION.md). Validate the actual timeline and output in the consuming project before final video delivery. Local previews do not verify another project’s footage, timing, codecs or alpha channel. No MP4 export is included.
