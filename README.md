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

- Eight chapters: cover, identity, color, typography, motion, photography, assets, and original reference.
- Single-page and continuous reading; chapter links are addressable by URL hash.
- A4 print layout. The print button prints all eight pages, including chapters hidden in single-page mode. Enable background graphics and disable browser headers/footers for the intended result.
- Editable motion title and replay. Reduced-motion preferences are respected. This is a browser specimen, not a video renderer.
- Local image upload, adjustable text signature, PNG export, and downloadable template parameters. Preview and export share one Canvas renderer. Export keeps the input aspect ratio and limits the long edge to 4096 px. It re-encodes pixels and does not preserve HDR or original metadata. Files are not uploaded or added to the library.

## Sources and reuse

| Path | Purpose |
| --- | --- |
| `tokens/brand.json` | Shared palette, font candidates, proposed motion parameters and asset paths |
| `templates/watermark.json` | Default photography signature recipe |
| `assets/marks/` | Provisional SVG reconstructions, pending original vectors |
| `assets/reference/` | Unmodified user-supplied visual direction |
| `index.html`, `app.js`, `styles.css` | Buildless interactive specimen book |

The web reader and photography renderer consume the same JSON palette. Motion specimens consume the shared timing, offset, stagger and easing values. Keep reusable files independently accessible so future video, blog and photography tools can use the system without depending on this reader.

## Asset status

The name, visual direction and palette values follow the supplied reference. Color display names are descriptive additions. The wordmark is a **typeset approximation**, and the signature is a **geometric reconstruction**; neither should be treated as the approved vector master. Replace their files and update `tokens/brand.json` when original vectors are available.

Typography candidates follow the reference: Inter / Manrope, and Source Han Sans / HarmonyOS Sans. Font files are not bundled; the reader falls back to fonts available on the device. Do not treat this page as a final proof of those typefaces. Verify redistribution rights before adding any font files.

A4 composition, typography scale, clear space, motion parameters and photography templates are first-version proposals. Avatars, illustrations, wallpapers and product mockups within the source image are references, not independently extracted assets.

This project stays local. No hosting, publication, repository initialization or external upload is part of the initial setup.
