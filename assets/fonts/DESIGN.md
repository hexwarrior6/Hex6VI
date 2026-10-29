# Hex6 Sans Regular design rules

Regular is the only supported Hex6 Sans weight. Its approved 1.2.0 outlines remain unchanged. Use it for identity headings, video titles, covers and short watermark captions. Long body text keeps a mature reading font. A CSS weight value of 400 identifies this face; it does not define the same apparent thickness across different families.

## Shape and spacing

Preserve the wide proportional letter silhouettes, slanted terminals and individual spacing from the supplied sketch. Keep the fixed wordmark SVG independent. H–A has -75 units of kerning; Y–o has -130. These compensate for optical white space without changing the accepted letter skeletons. Regular H/U stems are about 157 units, n/u about 154. W/w/x use continuous parallel diagonal strokes.

Zero's master is 740 units wide, with a centered 90-unit dot. Its right edge and counter move together, preserving stem thickness and chamfers. O stays unmarked.

## Symbols

The original bundled Oxanium variable font supplies all 40 symbol outlines, scaled uniformly by 700/690 to match capital height. Open symbols use an instance at 700 with an 8-unit outward optical correction. Dense % & @ # $ * use an instance at 650 without expansion, preserving their white space. Symbol weight is judged beside letters and in actual words, not from matching style names.

Skia PathOps expands curved outlines without horizontal distortion. Cubic results convert to quadratic within 0.5 font units for TrueType. Advances grow with the outlines; final per-symbol metrics are recorded in the font manifest. Closing parentheses, brackets, braces, angles, slashes and curved quotes mirror opening outlines after rounding, including on/off-curve flags.

The compiled font retains Oxanium attribution and SIL OFL metadata; its license is bundled with the font and download package.

## Sources and verification

`hex6-sans/outlines.json` stores the editable glyph contours, Regular symbol configuration, optical corrections and spacing. The supplied PNG references remain unmodified. Rebuild in order:

1. `scripts/build-display-font.py`
2. `scripts/build-application-assets.py`
3. `scripts/build-font-audit.py`
4. `scripts/build-letter-spacing-proof.py`
5. `scripts/build-font-specimen.py`
6. `scripts/check-fonts.py`

Only Regular TTF/WOFF2 files and a Regular ZIP are produced. Checks confirm coverage, bounds, kerning clearance, sampled stroke weight, dotted-zero placement, curved symbol topology, exact mirrored pairs and archive contents. Inspect the Regular SVG specimens at actual reading sizes as well as enlarged contours.

Reference methods: [Glyphs spacing guide](https://glyphsapp.com/learn/spacing), [stroke construction handbook](https://handbook.glyphsapp.com/strokes/) and [Oxanium project](https://sev.dev/fonts/oxanium/).

## Y pair review

Y with all 26 lowercase letters is explicitly recorded in the master kerning table. The six requested pairs Yy/Yv/Yc/Yu/Ye/Yo use -60/-60/-125/-70/-130/-130 units, respectively. The previously open pairs tighten and the previously tight pairs loosen, producing minimum ink clearances of about 105–109 units. This is a local project target, not a rule that every letter pair must have identical numerical spacing. Left ascenders and dots retain independently judged spacing.

`y-spacing-proof.svg` includes all lowercase pairs, the exact requested test row, common words and uppercase/digit/punctuation controls. Automated tests check ink separation for 94 Y combinations, with a tighter consistency range for the six requested pairs. Glyph geometry and advance widths remain unchanged; only pair positioning changes.

## Full letter-pair audit and j spacing

All 52 × 52 uppercase/lowercase combinations, including repeats, are measured. The CSV records minimum geometric ink clearance and average facing-edge gaps sampled in the 80–460-unit body band. Body-band averages expose the hidden space before j's upright stroke; they are descriptive measurements, not a target every pair must share.

Most letter+j combinations move together by 100 units through pair kerning. Y+j retains its previously reviewed correction. Descending hooks in gj/jj/qj/yj/Qj limit tightening to preserve at least 50 units of ink clearance. ji/jl/jI receive 10 additional units to balance narrow-letter rhythm. The ij/ji body gaps are about 92/87 units, compared with 192/77 previously. No glyph contours or advance widths change.

`letter-pairs.html` renders four native-font matrices and focused j examples; the current 54 adjustments are highlighted. The CSV and j proof are included in the Regular package. Automated checks cover all 2,704 pairs, the narrow-letter rhythm, descender clearances and preservation of the approved Y table. Other shape-dependent spaces are recorded for review rather than mechanically normalized.
