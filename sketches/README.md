# Vibearium glyph sketches

These are the source drawings for the Vibearium icons. Each sketch gives two
icons in `assets/vibearium/`: the drawing itself, and a flat-colour version that
shows when you hover the card.

Draw one glyph per tool. Black marker on white paper, roughly 5 cm square. One
stroke per shape. No shading, no fill, no text.

Photograph each drawing flat and in good light. Save as PNG, at least 600 px
wide. Put the file in this folder with the name below.

| file | glyph |
|---|---|
| `allage.png` | a cake with a candle, planets orbiting the flame |
| `timezone-compare.png` | two clock faces side by side |
| `rse-selftest.png` | a gauge with a needle |
| `coalitiestatengeneraal.png` | a half circle of seats, like a parliament |
| `ytsum.png` | a play triangle above three short lines |

## Tracing a sketch

```
python3 sketches/flat-colour.py sketches/allage.png \
    assets/vibearium/allage-drawing.webp assets/vibearium/allage-flat.webp
```

The script needs Pillow. It removes the paper tone, crops to the drawing, and
writes both webp files at 360 px. The drawing gets a clean white paper and a
darkened pencil line. The flat version fills the closed shapes in the line work
with the palette in the script: cream and peach for the cake, teal for the
planets, ochre for the flame.

The fill rules look for the largest ink shape as the cake, the shapes left of it
as planets, and the shapes above the cake top as the candle and flame. For a
different glyph, adjust those rules.

`--stroke` widens the line before the fill (default 6). `--speckle` sets the
smallest dot the line work keeps (default 40). A lighter pencil drawing needs a
lower threshold in `crop_to_content`.

## The two coloured versions

The hover image of a card is the coloured version of the drawing. Two routes
produce it:

- `flat-colour.py`, described above. It fills the shapes in the line work with
  flat colour. Fast, no model needed.
- The local model setup in `~/code/local-image-gen`. It redraws the drawing in
  flat colour from the drawing itself, and takes about 30 seconds per image on
  this machine.

Both write to `assets/vibearium/<glyph>-coloured.webp` or
`assets/vibearium/<glyph>-coloured.svg`. Allage uses the model version. The
other four use the flat fill of the line drawings.

Only Allage comes from a paper sketch. The icons for Timezone compare, RSE
self-test, Coalitiestatengeneraal and ytsum are plain line drawings, with a hand
made `-coloured.svg` counterpart. Replace them the same way once the sketches are
in this folder.
