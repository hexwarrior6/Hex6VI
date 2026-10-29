# Hex6 Sans proportions and spacing

Hex6 Sans 1.1.8 retains the accepted wide, proportional sketch-based silhouettes, diagonal terminals and asymmetric details. The fixed SVG wordmark is independent. Optical adjustments change individual widths and margins, not the overall alphabet skeleton.

## Reference

[Oxanium by Severin Meyer](https://sev.dev/fonts/oxanium/) is a useful comparison for square bowls, angled cuts and proportional text rhythm. The unmodified SemiBold TTF and original OFL are stored in `oxanium/`; source URLs and a checksum are in `sources.json`. Hex6 uses its own outlines. Oxanium's dimensions are comparative evidence, not values to copy mechanically. The two fonts' weight names do not imply identical visual darkness.

`hex6-sans/proportion-audit.json` records actual ink width, advance, margins, bounding height and ink coverage for all 104 mapped characters, with reference measurements where available. Letter-width ratios use H or n as an anchor within each face, so a narrower reference family is not mistaken for a reason to compress every Hex6 glyph. Ink coverage is descriptive; it cannot by itself judge optical balance.

## Current corrections

| Glyph | Prior master width | Revised master width | Decision |
| --- | ---: | ---: | --- |
| U | 845 | 730 | Narrow counter and match the upright stem more closely to H; preserve inclined tops |
| u | 659 | 565 | Move stems together while retaining their thickness |
| W | 1167 | 1080 | Moderate fit of the original zigzag |
| w | 1114 | 890 | Stronger fit because it dominated lowercase word rhythm |
| o | 682 | 620 | Reduce excess counter width |
| s | 659 | 600 | Balance against n/e without losing its cut terminals |

Values are rounded design-space units, not character advances. Forty-two letters receive individual width corrections. Other letters, numbers and punctuation were reviewed through the complete proof and retain their master geometry. Most corrections are smaller than the explicit u/w changes. M/m remain relatively wide to preserve their internal structure. Proportional widths are intentional.

Width fitting keeps outer stem zones intact and adjusts the interior space. W/w are redrawn with the same zigzag and retained terminal widths, rather than horizontally squeezing their oblique strokes. U's stems are 157 units in Regular; sampled H, n and u stems are 157, 154 and 154. These are project-specific optical choices, not a universal type standard. Tiny offset bevels are removed across all weights.

Margins now depend on edge shape: diagonal and open edges use less added space than full upright stems; narrow i/l/I retain slightly larger margins. Pair kerning is applied separately. Inspect mixed-case words and repeated letters at actual title/caption sizes, as well as enlarged outlines.

## Review and rebuild

The reader offers actual Hex6 and Oxanium comparison fonts. `proportion-proof.svg`, `specimen.svg` and `contour-proof.svg` contain paths from compiled fonts. Review `U u w W`, `minimum`, `noononno`, `AVATAR WAVE`, complete alphabets, numbers and punctuation across five weights.

Normal rebuild order:

1. `scripts/build-display-font.py`
2. `scripts/build-application-assets.py`
3. `scripts/build-font-audit.py`
4. `scripts/build-font-specimen.py`
5. `scripts/check-fonts.py`

The editable master is `hex6-sans/outlines.json`. To intentionally regenerate it, run the historical trace script, `refine-font-outlines.py`, then `refine-font-proportions.py`; these overwrite contour edits. The latter is guarded against applying width corrections twice. Routine builds use the saved master directly.

Further methodological references: [Glyphs spacing guide](https://glyphsapp.com/learn/spacing) and [stroke construction handbook](https://handbook.glyphsapp.com/strokes/). Apply optical corrections to the chosen design rather than substituting a generic skeleton. This personal display prototype covers 104 characters and five weights; further visual refinement remains possible.

## Diagonal and mixed-case corrections in 1.1.3

W/w now use parallel offsets around the retained zigzag, with flat clipped terminals and a short flat central bridge. Regular perpendicular thickness is 160/142 units. The lowercase x uses two continuous 150-unit diagonal strokes. This replaces uneven edge pairs whose separation changed down the stem. Skeleton paths and clipping bounds are recorded in the outline master for repeatable perpendicular sampling.

Most lowercase letters receive a three-unit inward optical correction before weight generation, reducing apparent heaviness by six units across a stem. The newly constructed x/w are excluded. Capitals retain their existing optical weight. This is a small mixed-case adjustment, not a new alphabet construction.

Y retains its inclined stem. Its shape needs larger pair-specific optical compensation than upright letters: Yo is -210 units (previously -45), with Ya/Ye/Yu and related pairs adjusted separately. These pairs can overlap bounding boxes because the blank area below Y's right arm is not ink. The browser and Canvas explicitly enable kerning; SVG proofs and application assets consume the same pair table.

`rhythm-proof.svg` shows actual compiled Regular and Bold outlines at headline and smaller sizes, including Your Next, Explore, Create, Build, Hello, Wave and Type. Automated tests sample diagonal thickness at two points per letter, assert stroke connectivity in all weights and check the Yo pair. Visual proofing remains necessary.

When intentionally regenerating contours, run `refine-font-rhythm.py` after `refine-font-proportions.py`. Normal builds consume the saved 1.1.3 master directly.

## H–A and capital weight in 1.1.4

H–A receives -75 units of pair kerning. A's inclined left edge creates a larger upper white wedge than its advance alone suggests; further tightening is limited by the proximity of A's lower-left foot to H. The pair is checked for actual ink clearance in every weight.

Uppercase base outlines receive a four-unit inward optical correction, reducing stem thickness by approximately eight units. Regular H changes from 165 to 157 units, close to lowercase n's 154. This is not a numerical change to the CSS weight setting; all five named weights remain available. Lowercase geometry, its optical correction, and the x/w construction remain unchanged. The wordmark is independent.

The word proof now includes HAM and HA beside mixed-case phrases. Intentional master regeneration adds `scripts/refine-font-capitals.py` after `scripts/refine-font-rhythm.py`.

## Complete symbol reconstruction in 1.1.5

All 32 printable ASCII punctuation characters and the eight existing additional marks (en/em dash, left/right single/double quotation marks, middle dot and bullet) now have native straight-edged geometry in all five weights. Letters, digits, their spacing and pair kerning retain the accepted 1.1.4 data.

`refine-font-symbols.py` records five symbol masters rather than deriving small punctuation through global offsets. Regular stems, horizontal bars and dots use 120, 100 and 110 units; each weight has explicit dimensions. Dense forms such as the percent counters and asterisk use optical reductions to avoid congestion. Brackets share an 800-unit vertical span; each closing pair is reflected from its opening master. The compiler repeats the reflection after rounding/cleanup so both final glyphs and advances are exact matches. Horizontal or diagonal terminal cuts are deliberate; raster stair steps are removed.

The complete 40-character row appears in the reader, with horizontal scrolling when needed. `symbols-proof.svg` shows the complete row, paired symbols and real text in all five weights. Tests verify 200 symbol glyphs, straight segments, absence of micro edges, exact mirror geometry/metrics and sampled vertical/horizontal thickness. Inspect complex &, @, $ and % at intended sizes as well as enlarged outlines.

To intentionally regenerate the full master, run `refine-font-symbols.py` after the capital correction step. Normal builds continue to use the saved master; no new runtime dependency is required.

## Mature symbol adaptation and dotted zero in 1.1.6

This replaces the custom 1.1.5 symbol masters described above. The current source is the bundled original Oxanium variable font, instantiated at 300/550/600/700/800 for the five Hex6 styles. Its symbols use a single uniform 700/690 scale to match capital height. Original spacing is retained, except that matched closing pairs reflect the opening geometry and metrics. DecomposingRecordingPen and TTGlyphPen preserve quadratic curves and decompose source components; curves must not be turned into short polygon segments. The compiler mirrors both coordinates and on/off-curve flags together.

The compiled family embeds Oxanium attribution and SIL OFL metadata and ships the original notice. This is an openly documented symbol adaptation, not a claim of original drawing. The alphabet, 1–9 and accepted kerning remain unchanged.

Zero keeps its original frame and receives a separate central square dot of 50/90/96/104/112 units. The dot is added after weight generation so its minimum size cannot alter the frame's weight. The dot remains inside the counter with no advance-width change. O retains its unmarked form. Tests check all weights for the extra contour, dot dimensions, source-symbol advances/widths, exact mirrored curves and monotonic symbol weight.

Normal builds read the saved configuration and source TTF. Intentional regeneration ends with `prepare-font-reference-symbols.py` after the historical custom-symbol stage. `symbols-proof.svg` shows every symbol with real text and 0/O comparisons.

## Optical symbol weight in 1.1.7

Directly importing the source style left Regular's vertical bar at 99 units against H's 157. Open symbols now use heavier native instances plus curve-preserving optical expansion, with profiles recorded in `symbolReference`. The vertical bar targets about 90% of H's stem across all five weights, rather than using a matching style label. Dense % & @ # $ * use a separate native profile to preserve white space and avoid excessive darkness.

Skia PathOps unions the original outline with an outline stroke; it does not horizontally stretch the glyph. Quadratic/cubic curve geometry is retained, with cubic results converted to quadratic within 0.5 font units for TrueType. Advances grow with outline width to retain usable margins. Exact mirrored pair generation remains the last symbol step. Tests confirm the bar-to-H stem ratio is 0.87–0.93 at all weights and reference contour counts are retained, so counters and separate marks are not merged.

The alphabet and dotted zero are unchanged. `symbol-weight-proof.svg` shows H | n + = and common mixed phrases at large sizes in every weight. Intentional regeneration adds `calibrate-font-symbol-weight.py` after reference-symbol preparation; normal builds consume the saved profiles.

## Zero width in 1.1.8

The zero master narrows from 796.552 to 740 units (about 7%). Its right outer edge and right counter edge translate together, retaining stem thickness and chamfer dimensions. The center dot is placed from the new frame center during compilation. Other glyphs and pair spacing are unchanged. The saved master records this correction; preserve it when intentionally regenerating contours.
