# Hex6 Motion Studio

Local Remotion 4.0.539 preview for the Hex6 video visual system.

From the repository root:

```sh
npm --prefix studio ci
npm run studio
npm run studio:check
```

Open the Studio URL printed in the terminal, normally http://localhost:3000.

Five compositions cover a cover still, opener, chapter, footage label and sign-off. Canonical components live in `../remotion/` and share `../motion/artwork.js` with the VI reader. Edit the shared files to keep both previews consistent. Runtime assets in `public/hex6/` are generated on launch and ignored by Git.

See [motion rules](../docs/MOTION.md) and [component usage](../remotion/README.md). Export video explicitly when needed; previewing does not render a video file.
