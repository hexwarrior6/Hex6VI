# Hex6 · Personal Visual System

A personal visual identity and reusable asset library, presented as an interactive A4 manual. It brings together the Hex6 wordmark, color palette, typography, motion and photography signatures.

## Use this VI with an AI assistant

Start with [AGENTS.md](AGENTS.md), then read the shared brand configuration and font selection rules linked there. It explains which assets to reuse, how to adapt the system to different media, and how to verify the result. A title or directory name alone does not supply the full design context; the assistant needs access to the repository files.

For work in another repository, explicitly point the assistant to this repository's `AGENTS.md`. Supply the content, target dimensions and output format for the new work. The reference repository does not need to become the output directory.

## Run locally

Requires Node.js 20 or newer. No package installation or external service is needed.

```sh
npm start
```

Open **http://localhost:4173**. Set `PORT` to use another port. The server binds to the local machine only.

```sh
npm run check
```

## The manual

Nine chapters cover the introduction, identity, color, Chinese typography, English typography, motion, photography, assets and original visual direction. Navigate by chapter, read continuously, or print the complete manual as nine A4 pages. For PDF output, enable background graphics and disable browser headers and footers.

Display fonts are chosen by content: **Smiley Sans / 得意黑** supports Chinese, English and mixed-language titles, while **Hex6 Sans Regular** adds a stronger brand character to English display text. Keep each title in one face where possible. Body copy and controls use a shared system font stack. See the [font selection rules](assets/fonts/README.md#font-selection). The fixed SVG wordmark is independent of the fonts.

The photography chapter starts with a bundled landscape from Lorem Picsum. Upload a local photograph to adjust the signature's style, color, position, size, opacity and margin. Export a signed photo, transparent watermark or reusable JSON settings. Images stay on the local machine; uploads are not added to the repository. PNG export keeps the input aspect ratio, limits the long edge to 4096 px, and does not preserve HDR or original metadata.

The motion chapter provides an editable, replayable title preview and respects reduced-motion preferences. It does not export video. Reusable static SVG assets are available in the asset chapter.

## Repository layout

| Path | Contents |
| --- | --- |
| `tokens/brand.json` | Shared colors, typography, motion and mark paths |
| `templates/watermark.json` | Default photography signature settings |
| `assets/marks/` | Font-independent wordmark variants and personal symbol |
| `assets/lockups/`, `assets/templates/` | Photography signatures, article cover and video chapter SVGs |
| `assets/fonts/` | Active fonts, editable Hex6 source, one complete specimen and source notices |
| `assets/photos/` | Bundled example photograph and source record |
| `assets/reference/` | Unmodified visual direction and font sketch supplied by the user |
| `index.html`, `app.js`, `typography.js`, `watermark.js`, `styles.css` | Buildless reader and shared Canvas renderer |
| `scripts/` | Local server, asset builders and font checks |

The four-character wordmark is an accepted outline reconstruction from the reference image. The personal symbol is a geometric reconstruction. Avatars, illustrations and wallpapers in the original image remain visual references rather than separate reusable assets.

## Rebuild assets

Running the reader needs only Node.js. Rebuilding font sources requires Python and the small development dependencies in `scripts/requirements-fonts.txt`:

```sh
python3 -m venv .venv-fonts
.venv-fonts/bin/python -m pip install -r scripts/requirements-fonts.txt
npm run assets:wordmark
.venv-fonts/bin/python scripts/build-display-font.py
.venv-fonts/bin/python scripts/build-application-assets.py
.venv-fonts/bin/python scripts/build-font-specimen.py
.venv-fonts/bin/python scripts/check-fonts.py
```

The editable font master is `assets/fonts/hex6-sans/outlines.json`. Only Regular is produced. The complete sample is `specimen.svg`; the ZIP contains the installable TTF, web WOFF2, sample and required source notice. Automated checks measure all 2,704 letter pairs directly from the compiled font without retaining intermediate proof files.

See [font sources](assets/fonts/README.md) and [font construction](assets/fonts/DESIGN.md) for provenance and maintenance. Required notices remain with their font sources. The original first version is preserved in local Git as `v0.1.0`.
