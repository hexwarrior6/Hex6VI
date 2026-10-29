# Typography sources

## Hex6 Sans Regular 1.2.0

The sole Hex6 weight has 104 mapped characters. `Hex6Sans-Regular.ttf` is for installation, `Hex6Sans-Regular.woff2` for websites, and `Hex6Sans-Regular.zip` packages both with the complete `specimen.svg` and the source notice.

Letters retain the supplied sketch's proportional silhouettes, diagonal cuts and optical spacing. Zero has a central dot. The fixed wordmark remains an independent SVG. Use Hex6 Sans for display text and short captions, with system fonts for long reading text.

The editable master is `hex6-sans/outlines.json`. Rebuild with `build-display-font.py`, `build-application-assets.py` and `build-font-specimen.py`, then run `check-fonts.py`. These scripts preserve Regular only. The checks cover strokes, symbols, zero, paired shapes and all 2,704 letter combinations directly from current font data.

## Smiley Sans / 得意黑 2.0.1

Unmodified release binaries from [Atelier Anchor](https://github.com/atelier-anchor/smiley-sans/releases/tag/v2.0.1). Used for Chinese display headings and short captions. The upstream SIL Open Font License remains in `smiley-sans/OFL.txt`.

## Oxanium symbol source

The unmodified variable font from the [Oxanium project](https://github.com/sevmeyer/oxanium) is required to rebuild Hex6's 40 symbols. It is a build source, not a reader font. Open symbols use an instance at 700 with an 8-unit optical expansion; dense symbols use an instance at 650 without expansion. Curves, counters and paired-symbol symmetry are preserved.

Source URLs and hashes are recorded in `sources.json`. The upstream SIL Open Font License remains in `oxanium/OFL.txt`, and `hex6-sans/OFL-Oxanium.txt` accompanies the derived font and download package.
