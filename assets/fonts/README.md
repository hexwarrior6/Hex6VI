# Typography sources

## Hex6 Sans 1.1.8

The accepted Latin letter and numeral direction comes from `assets/reference/hex6-sans-sketch.png`. The family covers 104 characters in five weights, with TTF/WOFF2 files, an archive and actual-font SVG proofs.

- Alphabet silhouettes, proportional spacing and mixed-case optical corrections retain the accepted 1.1.4 design.
- Zero adds an independently sized central dot in each weight. O remains unmarked; the other nine numeral outlines stay unchanged.
- All 40 symbols now adapt actual Oxanium outlines, with uniform scaling to the Hex6 capital height and native variable-weight interpolation. Genuine quadratic curves are retained rather than approximated with polygons. Mirror pairs remain exact after rounding.
- Symbols derive from the upstream SIL OFL font. Original source binaries and OFL remain in `oxanium/`. The compiled family embeds attribution and license metadata; `OFL-Oxanium.txt` is included beside the font and in the family ZIP.
- The accepted wordmark is a separate SVG and is unchanged.

Normal rebuilds run `build-display-font.py`, `build-application-assets.py`, `build-font-audit.py`, `build-font-specimen.py` and `check-fonts.py` from `scripts/`. The saved master references the bundled variable font directly. See [design rules](DESIGN.md) for generation order when intentionally regenerating masters. The historical custom-symbol generator is superseded by `prepare-font-reference-symbols.py`.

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

## Oxanium

[Official project](https://sev.dev/fonts/oxanium/) · [Source repository](https://github.com/sevmeyer/oxanium)

The unmodified SemiBold TTF is retained as a live comparison; the unmodified variable TTF supplies symbols. Source URLs and hashes are in `sources.json`. Hex6 Light/Regular/Medium/Bold/ExtraBold use Oxanium symbol instances at 300/700/750/800/800 for open symbols, with curve-preserving expansion of 0/8/11/13/22 units. Dense symbols (% & @ # $ *) use 300/650/700/750/800 without expansion to keep counters open. These profiles match Hex6 optical weight rather than sharing numerical CSS labels.

## Archived reference

JetBrains Mono Regular and its original OFL remain in `jetbrains-mono/` as an archived comparison. The Hex6 monospaced experiment is recoverable in Git history and is not the active font.

`symbol-weight-proof.svg` compares symbols and letters in real phrases across all weights. The build-only `skia-pathops` dependency preserves curved outline geometry during optical expansion. Normal reading still requires only Node.js. Intentional master regeneration ends with `calibrate-font-symbol-weight.py`.

Zero is narrowed by about 7% in 1.1.8, with stem thickness, cut corners and centered dot retained. The correction is recorded in the saved master.
