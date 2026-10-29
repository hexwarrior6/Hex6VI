# Hex6 · Personal Visual System

A reusable personal visual identity and asset library, presented as an interactive A4 specimen book. The visual direction comes from the supplied **Hex6 探索者品牌视觉系统** reference image.

## Run locally

Requires Node.js 20 or newer. No package installation or external service is needed.

```sh
cd /Users/zhuyuhao/ZYHCodeSpace/hex6-vi
npm start
```

Open **http://localhost:4173**. Set `PORT` to use a different port. The preview binds to the local machine only.

```sh
npm run check
```

## The specimen book

- Nine chapters: cover, identity, color, Chinese typography, original Latin display type, motion, photography, assets, and original reference.
- Single-page and continuous reading; chapter links are addressable by URL hash.
- A4 print layout. The print button prints all nine pages, including chapters hidden in single-page mode. Enable background graphics and disable browser headers/footers for the intended result.
- Editable motion title and replay. Reduced-motion preferences are respected. This is a browser specimen, not a video renderer.
- Local image upload, the approved SVG wordmark with an optional original-font caption, original-color and monochrome variants, photo PNG and transparent watermark PNG exports, and downloadable template parameters. Preview and export share one Canvas renderer. Export keeps the input aspect ratio and limits the long edge to 4096 px. It re-encodes pixels and does not preserve HDR or original metadata. Files are not uploaded or added to the library.

## Sources and reuse

| Path | Purpose |
| --- | --- |
| `tokens/brand.json` | Shared palette, font candidates, proposed motion parameters and asset paths |
| `templates/watermark.json` | Default photography signature recipe |
| `assets/marks/` | Provisional SVG reconstructions, pending original vectors |
| `assets/fonts/` | Original Latin font, licensed Smiley Sans, sources and notices |
| `assets/lockups/`, `assets/templates/` | Font-independent SVG watermark, article and video chapter applications |
| `assets/reference/` | Unmodified user-supplied visual direction |
| `index.html`, `app.js`, `typography.js`, `watermark.js`, `styles.css` | Buildless interactive specimen book |

The web reader and photography renderer consume the same JSON palette. Motion specimens consume the shared timing, offset, stagger and easing values. Keep reusable files independently accessible so future video, blog and photography tools can use the system without depending on this reader.

## Asset status

The name, visual direction and palette values follow the supplied reference. Color display names are descriptive additions. The wordmark is an **outline reconstruction of the large wordmark in the reference**, with no font dependency. It preserves the custom H, e, x and 6 silhouettes; it is a manual trace from a raster reference, not the original vector master. `wordmark.svg` is for dark backgrounds and `wordmark-dark.svg` is for light backgrounds. Rebuild both from the shared paths with `node scripts/build-wordmark.mjs`. The signature remains a **geometric reconstruction**. The wordmark outline has been accepted by the user; the signature remains provisional. All applications reuse the accepted SVG. Original master files can replace these sources later without re-typesetting the logo.

Chinese display specimens now use real **Smiley Sans / 得意黑** and **DingTalk JinBuTi / 钉钉进步体**. Smiley Sans is included with its OFL license. DingTalk's unmodified font and original legal notice are archived together in `assets/fonts/dingtalk/` and tracked in this personal-use Git repository. The optional font chooser can also load a local copy into browser memory. See [font sources and conditions](assets/fonts/README.md). The comparison choice changes display headings only; body text and interface controls keep system fonts.

**Hex6 Sans** replaces the former Explorer Display prototype and is reconstructed from the new user-supplied glyph sheet. It maps 104 characters, including 86 traced glyphs. Version 1.1.5 keeps the expressive proportional sketch-based construction while refining individual widths and optical spacing against Oxanium. Regular is the refined base; Light, Medium, Bold and ExtraBold derive from it with optical corrections. Each weight is available as TTF and WOFF2, with a complete ZIP and actual-font SVG specimen. This remains a personal typeface prototype; the raster reference is not an original vector master. The approved SVG wordmark remains separate.

## Rebuild the original font and application SVGs

Running the reader requires only Node.js. Rebuilding font sources additionally requires a small Python development environment:

```sh
python3 -m venv .venv-fonts
.venv-fonts/bin/python -m pip install -r scripts/requirements-fonts.txt
npm run assets:wordmark
.venv-fonts/bin/python scripts/build-display-font.py
.venv-fonts/bin/python scripts/build-application-assets.py
.venv-fonts/bin/python scripts/build-font-audit.py
.venv-fonts/bin/python scripts/build-font-specimen.py
.venv-fonts/bin/python scripts/check-fonts.py
```

The editable master is `assets/fonts/hex6-sans/outlines.json`. Run `scripts/trace-font-sketch.py` followed by `scripts/refine-font-outlines.py` and `scripts/refine-font-proportions.py` only when intentionally regenerating that master from the supplied PNG.

The application SVGs contain actual paths, with no font installation or external resources required. Templates and font sources remain editable. Original third-party fonts and their license notices remain together in the repository.

A4 composition, typography scale, clear space, motion parameters and photography templates are first-version proposals. Avatars, illustrations, wallpapers and product mockups within the source image are references, not independently extracted assets.

This project stays local. No hosting, publication or external upload is part of this workflow. The original first version remains tagged `v0.1.0` in local Git.

The English page includes an Oxanium SemiBold comparison. Its unmodified original font and OFL are archived locally. See [font proportions and spacing](assets/fonts/DESIGN.md) for the full 104-character audit and design decisions.

The 1.1.3 refinement fixes x/W/w diagonal weight, Y-to-lowercase kerning and mixed-case optical balance. See `assets/fonts/hex6-sans/rhythm-proof.svg` for common-word proofs. Intentional master regeneration additionally runs `scripts/refine-font-rhythm.py` after proportion refinement.

Version 1.1.5 adds H–A pair spacing and a restrained capital optical-weight reduction. Intentional master regeneration ends with `scripts/refine-font-capitals.py`; normal builds read the saved master.

Version 1.1.5 reconstructs all 40 special symbols in five native weights, with exact mirrored pairs. The English page includes the complete symbol row; `symbols-proof.svg` contains the five-weight proof. Letters and digits retain the accepted 1.1.4 outlines and metrics. Intentional regeneration adds `scripts/refine-font-symbols.py` after the capital step.
