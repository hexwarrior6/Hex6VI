# Hex6 Motion Studio

Local Remotion 4.0.539 preview for the Hex6 video visual system.

From the repository root:

```sh
npm --prefix studio ci
npm run studio
npm run studio:check
```

Open the Studio URL printed in the terminal, normally http://localhost:3000.

Five compositions cover a cover still, main title, chapter, information label and sign-off. Each role supports footage, transparency and solid MG backgrounds; registrations explicitly use the example photo. Components imported without a background default to transparent. Canonical components live in `../remotion/` and share `../motion/artwork.js` with the VI reader. Change shared artwork there when maintaining the VI. Edit `src/Root.tsx` for this host’s example text, background and duration; `../remotion/Compositions.js` is a separate portable registration example. Neither file is a complete edited video. Runtime assets in `public/hex6/` are generated on launch and ignored by Git.

See [motion rules](../docs/MOTION.md) and [component usage](../remotion/README.md). Export video explicitly when needed; previewing does not render a video file.
