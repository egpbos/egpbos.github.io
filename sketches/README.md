# Vibearium glyph sketches

These are the source drawings for the Vibearium icons. Each sketch gives two
icons in `assets/vibearium/`: the drawing itself, and a coloured version that
shows when you hover the card.

Draw one glyph per tool. Pencil or marker on white paper. No shading, no fill.

Photograph each drawing flat and in good light. Save as PNG, at least 600 px
wide. Put the file in this folder with the name below. The photos are not
committed to git.

| file | glyph |
|---|---|
| `allage.png` | a layered cake with a lit candle, two planets near the flame |
| `timezonecompare.png` | two clock faces, labelled Paris and Acapulco, with a step line of the year below |
| `rseselftest.png` | the line `if coder && researcher: return "rocket"` |
| `coalitiestatengeneraal.png` | a circle split in two halves, 76 on top, 38 below |
| `ytsum.png` | a funnel with clickbait, filler and bla flowing in, tl;dw below |

## Cleaning a sketch

```
python3 sketches/clean-sketch.py sketches/ytsum.png \
    assets/vibearium/ytsum-drawing.webp --crop 20,10,1051,1220
```

The script needs Pillow. It removes the paper tone, drops marks much wider than
a pencil line, crops to the drawing, and squares the canvas. The pencil line
itself stays as you drew it. Pass `--crop` when the photo has part of another
page in the corner. `--thick` sets the widest mark to keep (default 15). Lower
it to 0 when the drawing has broad strokes you want to keep.

## The coloured version

The hover image is the drawing redrawn in flat colour by a local model. The
setup is in `~/code/local-image-gen`: `mflux` with FLUX.2 Klein 4B, and the
script `coloured.sh`, which runs all five glyphs. One glyph takes about 20
seconds.

Name every element and its count in the prompt. A short prompt makes the model
invent extra shapes. Save the result as `assets/vibearium/<glyph>-coloured.webp`
at 360 px:

```
python3 -c "from PIL import Image; im = Image.open('ytsum-coloured.png').convert('RGB'); im.thumbnail((360, 360), Image.LANCZOS); im.save('assets/vibearium/ytsum-coloured.webp', 'WEBP', quality=82)"
```
