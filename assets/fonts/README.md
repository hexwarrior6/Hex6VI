# Typography sources

## Hex6 Sans — sketch-based family

The previous Explorer Display prototype has been replaced. The new family follows the user-supplied `assets/reference/hex6-sans-sketch.png`: wide proportions, short chamfers, open counters and the supplied uppercase/lowercase structures.

- 86 glyphs are traced from explicitly identified rows in the sketch. Together with constructed punctuation and spacing characters, the family maps 104 characters.
- `hex6-sans/outlines.json` stores editable normalized contours and each traced glyph's source bounding box. The original image stays unmodified.
- Version 1.1.5 retains the proportional sketch silhouettes and locally corrects individual widths, edge spacing and U stem weight, with Oxanium as a reference. See [design decisions and actual-font audit](DESIGN.md).
- Regular follows the normalized master. Light, Medium, Bold and ExtraBold are optical contractions/expansions, with corrections to retain counters and small dots. These derived weights remain open to refinement.
- Each weight has an installable TTF and web WOFF2. `Hex6Sans-family.zip` packages all five weights; `specimen.svg` is rendered from the actual generated fonts.
- The fixed brand wordmark remains its own SVG; changing text weight does not alter the logo.

To regenerate contours from the image, run `scripts/trace-font-sketch.py` and then `scripts/refine-font-outlines.py`. For normal outline edits, modify `outlines.json`, then run `scripts/build-display-font.py`, `scripts/build-application-assets.py`, `scripts/build-font-audit.py` and `scripts/build-font-specimen.py`. Re-tracing or re-refining overwrites the normalized contour file, so keep deliberate edits in Git.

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

JetBrains Mono Regular and its original OFL are retained in `jetbrains-mono/` as an archived reference, not as the active font. The monospaced Hex6 experiment remains available in Git history. See [refinement principles](DESIGN.md).

Oxanium SemiBold is an unmodified live reference from the author’s official repository, bundled with OFL.txt. It is used for comparison; Hex6 retains its own contours. Apply `scripts/refine-font-proportions.py` after the historical refinement script only when intentionally regenerating the master.

The 1.1.3 refinement fixes x/W/w diagonal weight, Y-to-lowercase kerning and mixed-case optical balance. See `assets/fonts/hex6-sans/rhythm-proof.svg` for common-word proofs. Intentional master regeneration additionally runs `scripts/refine-font-rhythm.py` after proportion refinement.

Version 1.1.5 adds H–A pair spacing and a restrained capital optical-weight reduction. Intentional master regeneration ends with `scripts/refine-font-capitals.py`; normal builds read the saved master.

Version 1.1.5 reconstructs all 40 special symbols in five native weights, with exact mirrored pairs. The English page includes the complete symbol row; `symbols-proof.svg` contains the five-weight proof. Letters and digits retain the accepted 1.1.4 outlines and metrics. Intentional regeneration adds `scripts/refine-font-symbols.py` after the capital step.
