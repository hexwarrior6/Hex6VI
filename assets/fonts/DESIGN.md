# Hex6 Sans refinement principles

The active face is Hex6 Sans 1.1.1: the expressive proportional construction from the supplied sketch, based on the previous 1.1 contours. Preserve the wide silhouettes, diagonal cuts, asymmetric details and original character widths. The generic metric-driven and monospaced redesign was rejected; it remains recoverable in Git history.

Changes in 1.1.1 are limited to slightly stronger X/x arms within the same twelve-point silhouettes. The remaining 102 mapped characters retain their 1.1 master contours. The accepted SVG wordmark stays independent.

## How to refine without losing the design

- Repair an isolated notch or short unwanted edge at its existing join. Do not replace the whole glyph with a generic skeleton.
- Evaluate diagonal weight perpendicular to the stroke and compare its apparent darkness with neighboring letters. Optical corrections can differ between shapes.
- Keep proportional widths. Inspect word rhythm before changing individual margins or pair spacing; a uniform cell is not a design goal.
- Inspect both enlarged outlines and actual title/caption sizes. Clean geometry alone does not establish a successful typeface.

Useful primary references: [Glyphs spacing guide](https://glyphsapp.com/learn/spacing), [Glyphs stroke construction handbook](https://handbook.glyphsapp.com/strokes/) and [Glyphs sketching guide](https://glyphsapp.com/learn/sketching). Apply their methods to the chosen design; do not use them as a reason to remove its distinctive forms.

The editable source is `hex6-sans/outlines.json`. Normal rebuilds run `scripts/build-display-font.py`, `scripts/build-application-assets.py`, `scripts/build-font-specimen.py` and `scripts/check-fonts.py`. The historical trace/refine tools overwrite masters and should only be used when intentionally regenerating contours. Five weights are available as TTF/WOFF2 with actual-font SVG proofs and a ZIP. This personal display prototype maps 104 characters.
