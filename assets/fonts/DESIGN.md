# Hex6 Sans Regular design rules

Hex6 Sans Regular 1.3.0 is the approved release. Regular (400) is the only supported weight. Use it for identity headings, video titles, covers and short watermark captions. Use system fonts for body text. The same CSS weight can look different across typefaces.

## Shape and spacing

Preserve the wide proportions, slanted terminals and diagonal cuts of the original sketch. Keep the fixed wordmark SVG independent.

In the 1.3.0 master, H, O, N, D and U are 780, 790, 775, 780 and 765 units wide, respectively. Their vertical stems measure about 157 units in the compiled font. O has a symmetrical counter. N uses a continuous diagonal between its uprights. W/w/x retain parallel diagonal strokes.

Lowercase n and u share a master width of 590 units and compiled stems of about 154 units. The bowls of b/d/p/q share the same proportions. The flat foot of f aligns with l.

Kerning adjusts the space between individual letters. H–A uses -35 units and Y–o uses -130 units.

Zero's master is 740 units wide, with a centered 90-unit dot. Its right edge and counter move together, preserving stem thickness and chamfers. O stays unmarked.

## Symbols

The original bundled Oxanium variable font supplies all 40 symbol outlines, scaled uniformly by 700/690 to match capital height. Open symbols use an instance at 700 with an 8-unit outward optical correction. Dense % & @ # $ * use an instance at 650 without expansion, preserving their white space. Symbol weight is judged beside letters and in actual words, not from matching style names.

Skia PathOps expands curved outlines without horizontal distortion. Cubic results convert to quadratic within 0.5 font units for TrueType. Advances grow with the outlines; final per-symbol metrics are recorded in the font manifest. Closing parentheses, brackets, braces, angles, slashes and curved quotes mirror opening outlines after rounding, including on/off-curve flags.

The compiled font retains Oxanium attribution and SIL OFL metadata; its license is bundled with the font and download package.

## Sources and verification

`hex6-sans/outlines.json` stores the editable glyph contours, Regular symbol configuration, optical corrections and spacing. The supplied PNG references remain unmodified. Rebuild in order:

1. `scripts/build-display-font.py`
2. `scripts/build-application-assets.py`
3. `scripts/build-font-specimen.py`
4. `scripts/check-fonts.py`

Only Regular TTF/WOFF2 files and a Regular ZIP are produced. Checks confirm coverage, bounds, kerning clearance, sampled stroke weight, dotted-zero placement, curved symbol topology, exact mirrored pairs and archive contents. Inspect the complete Regular SVG specimen at actual reading sizes and enlarged scales.

Reference methods: [Glyphs spacing guide](https://glyphsapp.com/learn/spacing), [stroke construction handbook](https://handbook.glyphsapp.com/strokes/) and [Oxanium project](https://sev.dev/fonts/oxanium/).

## Y pair review

Y with all 26 lowercase letters is explicitly recorded in the master kerning table. The six pairs Yy/Yv/Yc/Yu/Ye/Yo use -60/-60/-125/-70/-130/-130 units, respectively. These pairs have minimum ink clearances of about 103–109 units. This range describes those six pairs only. Left ascenders and dots retain independently judged spacing.

Automated tests check ink separation for 94 Y combinations, with a tighter consistency range for these six pairs.

## Full letter-pair audit and j spacing

All 52 × 52 uppercase/lowercase combinations, including repeats, are measured. The regression check computes minimum geometric ink clearance and average facing-edge gaps sampled in the 80–460-unit body band. Body-band averages expose the hidden space before j's upright stroke; they are descriptive measurements, not a target every pair must share.

Most letter+j combinations move together by 100 units through pair kerning. Y+j retains its previously reviewed correction. Descending hooks in gj/jj/qj/yj/Qj limit tightening to preserve at least 50 units of ink clearance. ji/jl/jI receive 10 additional units to balance narrow-letter rhythm. The ij/ji body gaps are about 92/87 units.

Automated checks cover all 2,704 pairs, narrow-letter rhythm, descender clearances and preservation of the approved Y table. These measurements are computed directly from compiled outlines. Only the complete specimen is retained; separate development proofs and comparisons are not generated.
