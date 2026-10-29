# Typography sources

## Hex6 Sans and Hex6 Mono

Hex6 Sans 1.2 uses proportional spacing; Hex6 Mono 0.1 is a fixed 720-unit advance trial. Both have five separately constructed weights, 104 mapped characters, TTF/WOFF2 files, actual-font SVG proofs and a family ZIP. Shared metrics replace the old global outline offsets. The accepted SVG wordmark remains unchanged.

See [design rules and primary references](DESIGN.md) for stroke targets, width construction, review criteria and rebuild order. `design-rules.json` and `scripts/design-font-masters.py` define the editable design; each family’s `outlines.json` records all five masters. Do not run the historical trace/refine scripts during normal rebuilds.

## JetBrains Mono reference

The unmodified Regular TTF from [the official repository](https://github.com/JetBrains/JetBrainsMono) is bundled in `jetbrains-mono/` with its original OFL.txt. It provides a live code-font comparison in the reader. Hex6 does not copy its glyph outlines. The source URL and binary checksum are recorded in `sources.json`.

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

The sketch-based English face is independent of both Chinese font files. The English specimen also offers Smiley Sans as a live alternative for comparison.
