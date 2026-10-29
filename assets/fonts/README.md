# Typography sources

## Font selection

Choose display fonts by content and tone, rather than dividing them strictly by language:

- **Smiley Sans / 得意黑**: Chinese, English and mixed-language titles, covers and short captions; prefer it for everyday or lighter content and when one mixed-language title needs a consistent voice.
- **Hex6 Sans Regular**: English covers, video titles, chapter numbers and signature captions that call for a stronger Hex6 identity.
- **System fonts**: Long body text, explanatory copy and interface controls.

Keep a single title in one typeface whenever possible. Both display fonts belong to the same visual system; their use is contextual, not an exclusive Chinese/English assignment. The reader's current specimen and watermark defaults do not restrict future designs. The fixed SVG wordmark is always used independently of either typeface.

## Hex6 Sans Regular 1.2.0

The sole Hex6 weight has 104 mapped characters. `Hex6Sans-Regular.ttf` is for installation, `Hex6Sans-Regular.woff2` for websites, and `Hex6Sans-Regular.zip` packages both with the complete `specimen.svg` and the source notice.

Letters retain the supplied sketch's proportional silhouettes, diagonal cuts and optical spacing. Zero has a central dot. The fixed wordmark remains an independent SVG. Use Hex6 Sans for display text and short captions, with system fonts for long reading text.

The editable master is `hex6-sans/outlines.json`. Rebuild with `build-display-font.py`, `build-application-assets.py` and `build-font-specimen.py`, then run `check-fonts.py`. These scripts preserve Regular only. The checks cover strokes, symbols, zero, paired shapes and all 2,704 letter combinations directly from current font data.

## Smiley Sans / 得意黑 2.0.1

Unmodified release binaries from [Atelier Anchor](https://github.com/atelier-anchor/smiley-sans/releases/tag/v2.0.1). Used for Chinese, English and mixed-language display headings and short captions. The upstream SIL Open Font License remains in `smiley-sans/OFL.txt`.

## Oxanium symbol source

The unmodified variable font from the [Oxanium project](https://github.com/sevmeyer/oxanium) is required to rebuild Hex6's 40 symbols. It is a build source, not a reader font. Open symbols use an instance at 700 with an 8-unit optical expansion; dense symbols use an instance at 650 without expansion. Curves, counters and paired-symbol symmetry are preserved.

Source URLs and hashes are recorded in `sources.json`. The upstream SIL Open Font License remains in `oxanium/OFL.txt`, and `hex6-sans/OFL-Oxanium.txt` accompanies the derived font and download package.
