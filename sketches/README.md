# Vibearium glyph sketches

These are the source drawings for the Vibearium icons. The traced icons go in
`assets/vibearium/`.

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

If you prefer a vector tool, draw in Inkscape and export SVG. The trace script
only works on a raster image, so a vector drawing needs a raster export first.

## Tracing a sketch

```
python3 sketches/trace-icon.py sketches/allage.png assets/vibearium/allage.svg
```

The script needs Pillow and Docker. It thresholds the paper, drops speckle,
widens the lines to marker thickness, crops to the drawing, traces it with
potrace, and writes an SVG in ink colour `#2b2b2b`.

Tune the result with `--stroke` (line thickness, default 6), `--min-size`
(smallest dot to keep, default 25), and `--threshold` (how dark a line is
relative to the paper, default 2.0). A lighter pencil drawing needs a lower
`--threshold`.

Only Allage comes from a paper sketch. The icons for Timezone compare, RSE
self-test, Coalitiestatengeneraal and ytsum are plain line drawings. Replace
them the same way once the sketches are in this folder.
