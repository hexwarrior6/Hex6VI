# Hex6 type design rules

Hex6 Sans 1.2 is the proportional display face. Hex6 Mono 0.1 is an equal-advance experiment for comparison in the reader. Both use original geometric construction inspired by the supplied sketch. The accepted SVG wordmark is independent. JetBrains Mono is an unmodified comparison font; its outlines are not used in either Hex6 face.

## References and their application

- [Glyphs: Spacing](https://glyphsapp.com/learn/spacing): establish spacing using basic forms such as `n` and `o`, then evaluate words at their intended reading size. Optical white space matters more than equal numerical sidebearings. Use `noononno`, `minimum` and mixed-case phrases as proofs.
- [JetBrains Mono: design principles](https://www.jetbrains.com/lp/mono/): fixed character cells, clear lowercase forms and distinguishable symbols support code scanning. Our trial uses a dotted zero, a barred I and a foot on l; narrow letters retain more side space and m/w are constructed inside the cell.
- [Glyphs Handbook: strokes](https://handbook.glyphsapp.com/strokes/): stroke expansion depends on thickness, caps and joins. Hex6 diagonal thickness is measured perpendicular to its skeleton, rather than along the horizontal axis. Flat ends and deliberate straight joins avoid tracing noise.
- [Glyphs: Sketching](https://glyphsapp.com/learn/sketching): align consistent construction points and consider optical alignment. Hex6 currently uses flat tops and bottoms on its polygonal forms; there is no arbitrary curved overshoot.

These are design methods, not a universal mandatory specification for every typeface. The following dimensions are project targets and remain open to optical refinement.

## Project dimensions

`design-rules.json` is the source of dimensions, in a 1000-unit em. Capitals are 700 units high; lowercase x-height is 540. Ascenders reach the capital line; descenders extend 200 units below baseline.

| Regular metric | Units | Reason |
| --- | ---: | --- |
| Vertical stems | 130 | Shared construction for H, n, u and related stems |
| Horizontal bars | 118 | Slight optical reduction against vertical strokes |
| Ordinary diagonals | 138 | Perpendicular thickness; X no longer uses thin horizontal offsets |
| Dense diagonals in M/W | 112 | Reduce congestion where several diagonals meet |
| Mono character advance | 720 | Every glyph, space and missing-glyph box occupies exactly one cell |

All five weights have independently constructed outlines at the dimensions in the JSON. No glyph is horizontally squeezed after construction. Capitals A/M/V/W and lowercase m/w use their own skeletons to fit the Mono cell. Sans retains varying advances. Its initial 40-unit ink margins and selected kerning pairs are a starting point for further optical spacing, not a claim that equal margins alone produce finished spacing.

Mono has no pair kerning and declares fixed-pitch metadata. The actual ink widths differ: a narrow i receives more white space; m/w use more of the cell. Equality applies to cursor advance, not visible stroke width. Do not use CSS letter spacing to simulate a monospaced font.

## Review and rebuild

Inspect `specimen.svg` and `contour-proof.svg` in each family folder; both contain paths from the compiled TTF. In the reader, compare the actual installed web faces at several sizes with JetBrains Mono. Check `u n o`, `m w x X`, `I l 1`, `O 0`, uppercase and mixed-case words in all weights. Automated checks confirm fixed advance, coverage, bounds, straight contours, archive contents and sampled stem/diagonal thickness. They do not replace visual judgment of rhythm and density.

Run `scripts/design-font-masters.py`, `scripts/build-display-font.py`, `scripts/build-application-assets.py`, `scripts/build-font-specimen.py`, then `scripts/check-fonts.py` with the font-build Python environment. The master generator uses the existing supplementary punctuation repertoire; deliberate punctuation edits should be preserved before regeneration. The old trace/refine scripts are historical reconstruction tools and must not be run in the normal metric-driven build.

Both Hex6 families map 104 characters, including printable Basic Latin. This is a personal display-font experiment with code-font comparisons, not a complete programming font with broad language coverage, hinting and ligatures.
