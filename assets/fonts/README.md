# Typography sources

## Hex6 Sans Regular

Regular is the sole approved weight. The installable TTF, web WOFF2 and `Hex6Sans-Regular.zip` contain the confirmed 1.2.0 design and 104 mapped characters. Letters retain the supplied sketch's proportional silhouettes, diagonal cuts and spacing; zero has a central dot. The wordmark remains a separate accepted SVG.

All 40 symbols adapt Oxanium outlines under SIL OFL 1.1. Original source binaries and OFL notices remain bundled. Font metadata and the Regular ZIP include the attribution and license. Open symbols use a 700-weight source instance with 8-unit optical expansion; dense symbols use a 650 instance without expansion. Curves, counters and paired-symbol symmetry are preserved.

The editable source is `hex6-sans/outlines.json`. Rebuild with `build-display-font.py`, `build-application-assets.py`, `build-font-audit.py`, `build-letter-spacing-proof.py`, `build-font-specimen.py` and `check-fonts.py` from `scripts/`. These produce Regular only. The reader, photography settings and shared tokens use weight 400; that number identifies this approved face and does not compare its visual thickness with other font families.

`specimen.svg`, `contour-proof.svg`, `rhythm-proof.svg` and `symbols-proof.svg` render actual Regular outlines. The proportional audit compares the current font with Oxanium. No alternate Hex6 weight binaries or multi-weight packages are retained in the current project.

## 得意黑 / Smiley Sans v2.0.1

- Official source: https://github.com/atelier-anchor/smiley-sans
- Release: https://github.com/atelier-anchor/smiley-sans/releases/tag/v2.0.1
- Files are unmodified release binaries. The bundled `smiley-sans/OFL.txt` is the upstream SIL Open Font License 1.1.
- Used for display headings; body text and controls keep readable system fonts.

## 钉钉进步体 / DingTalk JinBuTi

- Official source: https://page.dingtalk.com/wow/dingtalk/default/dingtalk/y-W5aF3_ZJwzulU0nceIl
- The original, unmodified TTF and official legal notice are archived in `dingtalk/` and tracked in this personal-use Git repository.
- The upstream legal notice remains unchanged. This is not an OFL font.
- The reader loads the repository copy directly, without requiring a system installation. The optional chooser can temporarily preview a locally supplied copy.
- A missing font is labeled as unavailable rather than silently presented as a genuine specimen.

## Oxanium source and comparison

[Official project](https://sev.dev/fonts/oxanium/) · [Source repository](https://github.com/sevmeyer/oxanium)

The unmodified variable TTF is required to generate the Regular symbols. The unmodified SemiBold TTF supplies the reader's reference-font comparison. Source URLs and hashes are in `sources.json`; the source license is `oxanium/OFL.txt`.

`y-spacing-proof.svg` reviews Y with all 26 lowercase letters and common words. Pair corrections are stored in the editable master; the Regular glyph outlines remain unchanged.

`letter-pairs.html` displays all 2,704 letter combinations using the actual WOFF2, with changed pairs highlighted. `pair-spacing-audit.csv` records measured ink clearance and body-band gaps. `j-spacing-proof.svg` shows j pairs and real words.
