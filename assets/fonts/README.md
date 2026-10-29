# Typography sources

## Hex6 Explorer Display — original prototype

An original geometric display face built in this project. Basic Latin uppercase and lowercase, digits and punctuation: 104 mapped characters, one weight, 20 initial kerning pairs. Revision 0.2 uses independent, coordinated structures for `H`, `e`, `x` and `6`; the distinctive logo glyphs are kept in the fixed SVG wordmark. All display-font glyphs use original paths in `scripts/build-display-font.py`; no third-party font outlines were copied.

Use it for titles, short captions and chapter graphics. It is an experimental display prototype, not a complete multilingual or body-text family. The fixed SVG remains the source for the brand wordmark.

Installable TTF, web WOFF2 and a coverage manifest are in `hex6-explorer/`. Rebuild with Python and `scripts/requirements-fonts.txt`.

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

The custom English face is independent of both Chinese font files. The English specimen also offers Smiley Sans as a live alternative for comparison.
