# Hex6 · Personal Visual System

A personal visual identity and reusable asset library, presented as an interactive A4 manual. It brings together the Hex6 wordmark, color palette, typography, motion and photography signatures.

## Use this VI with an AI assistant

Start with [AGENTS.md](AGENTS.md) and the [first-use guide](docs/USAGE.md), then read the relevant shared configuration and asset rules. It explains which assets to reuse, how to adapt the system to different media, and how to verify the result. A title or directory name alone does not supply the full design context; the assistant needs access to the repository files.

For work in another repository, explicitly point the assistant to this repository's `AGENTS.md`. Supply the content, target dimensions and output format for the new work. The reference repository does not need to become the output directory.

## Documentation

| Document | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | AI entry point, preservation rules and task boundaries |
| [First-use guide](docs/USAGE.md) | Copyable task brief, asset selection and first-delivery checks |
| [Font selection](assets/fonts/README.md) | Active fonts, installation/web files and source notices |
| [Motion rules](docs/MOTION.md) | Visual roles, backgrounds, readability and timing |
| [Remotion components](remotion/README.md) | Copy components into another video project and set their props |
| [Local Studio](studio/README.md) | Run the preview host and edit its example registrations |
| [.impeccable.md](.impeccable.md) | Current design context for frontend/design assistants |
| [Font construction](assets/fonts/DESIGN.md) | Maintenance reference; needed only for font changes |

The fixed wordmark and Regular typeface are established assets. Application templates remain adaptable. Reference illustrations, avatars and wallpapers are not separately implemented assets. The motion kit contains components and examples, not a finished edited video.

## Run locally

The reader requires Node.js 20 or newer. No package installation or external service is needed for the reader.

```sh
npm start
```

Open **http://localhost:4173**. Set `PORT` to use another port. The server binds to the local machine only.

```sh
npm run check
```

## Remotion Studio

The local Studio lives in `studio/` and uses Remotion 4.0.539. It opens five ready-to-edit compositions using the same motion artwork, fonts and assets as the reader. Requires Node.js 20.19+, 22.13+ or 24+.

```sh
# First use after cloning, or when restoring dependencies.
npm --prefix studio ci
# From this repository root:
npm run studio
```

Open **http://localhost:3000** (or the port printed by Studio). `npm run studio:check` runs TypeScript and lint checks. Runtime assets are copied automatically before launch; keep source assets in their canonical directories.

## The manual

Eleven A4 pages cover the introduction, identity, color, Chinese typography, English typography, titles and chapters, information and sign-offs, motion rules, photography, assets and original visual direction. The navigation groups the three motion pages under one expandable Motion system chapter (5.1–5.3). Navigate by section, read continuously, or print the complete manual as eleven A4 pages. For PDF output, enable background graphics and disable browser headers and footers.

Display fonts are chosen by content: **Smiley Sans / 得意黑** supports Chinese, English and mixed-language titles, while **Hex6 Sans Regular** adds a stronger brand character to English display text. Keep each title in one face where possible. Body copy and controls use a shared system font stack. See the [font selection rules](assets/fonts/README.md#font-selection). The fixed SVG wordmark is independent of the fonts.

The photography chapter starts with a bundled landscape from Lorem Picsum. Upload a local photograph to adjust the signature's style, color, position, size, opacity and margin. Export a signed photo, transparent watermark or reusable JSON settings. Images stay on the local machine; uploads are not added to the repository. PNG export keeps the input aspect ratio, limits the long edge to 4096 px, and does not preserve HDR or original metadata.

The EXIF photo card mode exports a 3840 × 2160 PNG with a Hex6 footer. Camera, location and capture settings can be entered manually. Empty fields are omitted.

Three motion pages cover theme/chapter hierarchy, information/sign-offs, and reusable rules. Every role independently supports footage overlays, transparent output and dark/light standalone MG. Both interactive previews support frame scrubbing, complete entry/hold/exit playback and reduced-motion preferences. They share a deterministic frame renderer with the Remotion adapter. Both previews offer light/dark text, footage/transparent/solid backgrounds and a fine contour; information labels also offer placement controls, with no particles, blur or diffuse shadow. See [motion rules](docs/MOTION.md) and [Remotion integration](remotion/README.md). The downloadable motion kit includes source and five portable SVG stills; it does not export video or install Remotion.

## Repository layout

| Path | Contents |
| --- | --- |
| `tokens/brand.json` | Shared colors, typography, motion and mark paths |
| `templates/watermark.json` | Default photography signature settings |
| `templates/motion-system.json`, `motion/`, `remotion/` | Motion roles, shared frame renderer and Remotion components |
| `studio/` | Installed Remotion Studio, composition entry and locked dependencies |
| `assets/marks/` | Font-independent wordmark variants and personal symbol |
| `assets/lockups/`, `assets/templates/` | Photography signatures and article cover SVG |
| `assets/motion/stills/` | Canonical outlined stills for all five video roles, including the chapter image |
| `assets/fonts/` | Active fonts, editable Hex6 source, one complete specimen and source notices |
| `assets/photos/` | Bundled example photograph and source record |
| `assets/reference/` | Unmodified visual direction and font sketch supplied by the user |
| `platforms/web/site/` | Buildless Web reader and showcase, including its Canvas watermark and motion preview |
| `tokens/ui.json` | UI spacing and theme values used with the shared brand palette |
| `platforms/web/components/tokens.css` | Generated CSS variables for the reader |
| `platforms/web/components/cut-frost/` | Runtime files copied from the pinned Web UI package for the reader and offline motion kit |
| `scripts/` | Local server, asset builders and font checks |

The four-character wordmark is an accepted outline reconstruction from the reference image. The personal symbol is a geometric reconstruction. Avatars, illustrations and wallpapers in the original image remain visual references rather than separate reusable assets.

Hex6VI owns the brand assets, design tokens and reader. Platform UI libraries live in separate repositories. Maintain Cut Frost components and examples in Hex6WebUI. The reader consumes the published `@hexwarrior6/web-ui` package. Other sites should install the package directly.

## Maintenance and generated files

### Update the Web UI dependency

Keep an exact npm version in `package.json` and commit the matching `package-lock.json`. Run `npm install --save-exact @hexwarrior6/web-ui@<version>` with the chosen published version in place of `<version>`. For an existing lockfile update, run `npm ci`. Then run these commands from the repository root.

```sh
npm run assets:ui-web
npm run check:ui-web
npm run check
python3 -m zipfile -t assets/motion/Hex6-Motion.zip
```

The sync command copies the runtime JS and CSS and rebuilds the motion ZIP. The UI check compares the installed version with the lockfile and checks the runtime files byte for byte. Serve the extracted ZIP over local HTTP and verify that the motion preview loads and the frame slider stays the same width as the frame count changes. Commit the manifest, lockfile, synced files and rebuilt ZIP together.

### Rebuild affected assets

Ordinary use does not require rebuilding assets. Keep source changes in canonical files, then rebuild only the affected outputs:

| Source or change | Generated output / action |
| --- | --- |
| `tokens/ui.json` or brand colors | Run `npm run assets:ui` to regenerate `tokens.css`, then `python3 scripts/build-motion-package.py` to refresh the ZIP. |
| `tokens/brand.json`, `scripts/build-wordmark.mjs` | `npm run assets:wordmark` regenerates wordmark variants; refresh dependent application/motion assets if the logo changes. |
| `assets/fonts/hex6-sans/outlines.json` | Font builder, application builder and specimen builder regenerate Regular binaries, lockups, cover, motion stills and font package; then run font checks. |
| `scripts/build-application-assets.py` | Rebuilds photography SVG lockups and the article cover; also invokes the motion still builder. `templates/article-cover.json` currently documents the specification rather than driving this script. |
| `motion/artwork.js`, motion config, fonts or logos | Rebuild outlined motion stills and the ZIP. Changes to `platforms/web/site/motion-preview.html`, the bundled player or styles, or motion docs require refreshing the ZIP. |
| `studio/src/Root.tsx` | Local Studio example registrations and defaults; the portable examples in `remotion/Compositions.js` are separate host registrations. Shared animation stays in `motion/artwork.js`. |
| `studio/public/hex6/`, `studio/dist/` | Generated runtime copies and bundle; ignored by Git. Assets are copied automatically by Studio startup/build. Edit canonical source files instead. |

Python maintenance scripts use the small dependencies in `scripts/requirements-fonts.txt`. Reuse an existing environment; if none exists:

```sh
python3 -m venv .venv-fonts
.venv-fonts/bin/python -m pip install -r scripts/requirements-fonts.txt
```

For motion artwork changes, without rebuilding any font:

```sh
.venv-fonts/bin/python scripts/build-motion-assets.py
.venv-fonts/bin/python scripts/build-motion-package.py
npm run check
npm run studio:check
```

`npm run assets:motion` is equivalent when the development environment is activated so its `python3` is on PATH. For adapter-only or motion documentation changes, rebuilding the ZIP alone is sufficient.

Only when font sources or their build process change:

```sh
.venv-fonts/bin/python scripts/build-display-font.py
.venv-fonts/bin/python scripts/build-application-assets.py
.venv-fonts/bin/python scripts/build-font-specimen.py
.venv-fonts/bin/python scripts/build-motion-package.py
.venv-fonts/bin/python scripts/check-fonts.py
```

Only Regular is produced. The font ZIP contains the TTF, WOFF2, complete specimen and source notice. Checks measure all 2,704 letter pairs from compiled font data without keeping intermediate proofs. Keep original third-party source fonts and notices: Oxanium is a build source, not a reader font or stale experimental asset.

Run `npm run check` for web/shared-frame checks and `npm run studio:check` for Studio TypeScript/lint. After changing the video adapter or Studio configuration, `npm --prefix studio run build` validates bundling without rendering a video. Check the actual visual result at target dimensions; successful syntax checks alone do not verify typography or footage readability.

Different template versions describe different assets; they do not all need to match the project version. Historical iterations remain in local Git rather than additional draft files. The first version is preserved as `v0.1.0`.

## License

Source code, scripts, templates and documentation are released under the [MIT license](LICENSE). Brand assets (wordmark, signature, lockups, reference images) are all rights reserved, and fonts and photos keep their upstream licenses. See [assets/LICENSE.md](assets/LICENSE.md).
