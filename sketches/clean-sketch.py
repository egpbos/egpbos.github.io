#!/usr/bin/env python3
"""Clean a sketch photo into the icon of the drawing itself.

Usage:
    python3 sketches/clean-sketch.py sketches/ytsum.png \
        assets/vibearium/ytsum-drawing.webp --crop 20,10,1051,1220

The script keeps the pencil line as it is. It removes the uneven paper tone,
drops marks much wider than a pencil line, crops to the drawing and squares the
canvas. Needs Pillow. Pass --crop when the photo has part of another page in
the corner. Lower --thick when the drawing has broad strokes that you want to
keep.
"""

import argparse
from PIL import Image, ImageFilter, ImageOps


def flatten_paper(image):
    """Remove the uneven paper tone by dividing by a blurred copy of itself."""
    bg = image.filter(ImageFilter.GaussianBlur(radius=40)).load()
    src = image.load()
    out = Image.new("L", image.size, 255)
    dst = out.load()
    for y in range(image.height):
        for x in range(image.width):
            b = bg[x, y] or 1
            dst[x, y] = min(255, int(255 * src[x, y] / b))
    return out


def remove_wide_marks(canvas, width):
    """Remove marks much wider than a pencil line, such as print and creases.

    Opening with a structuring element wider than the line keeps the line and
    drops the wide blobs. Set width to 0 to keep everything.
    """
    if width <= 1:
        return canvas
    ink = canvas.point(lambda p: 255 if p < 215 else 0)
    wide = ink.filter(ImageFilter.MinFilter(width)).filter(ImageFilter.MaxFilter(width))
    src = wide.load()
    out = canvas.copy()
    dst = out.load()
    for y in range(canvas.height):
        for x in range(canvas.width):
            if src[x, y] > 128:
                dst[x, y] = 255
    return out


def crop_to_content(image, threshold, pad):
    px = image.load()
    xs = [x for y in range(image.height) for x in range(image.width) if px[x, y] < threshold]
    ys = [y for y in range(image.height) for x in range(image.width) if px[x, y] < threshold]
    if not xs:
        raise SystemExit("no ink found in the drawing")
    x0, y0 = max(0, min(xs) - pad), max(0, min(ys) - pad)
    x1, y1 = min(image.width - 1, max(xs) + pad), min(image.height - 1, max(ys) + pad)
    crop = image.crop((x0, y0, x1 + 1, y1 + 1))
    side = max(crop.width, crop.height)
    canvas = Image.new("L", (side, side), 255)
    canvas.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2))
    return canvas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="photo or scan of the sketch")
    parser.add_argument("output", help="webp of the drawing")
    parser.add_argument("--crop", help="keep only x0,y0,x1,y1 of the source photo")
    parser.add_argument("--thick", type=int, default=15, help="widest mark to keep in the line work")
    parser.add_argument("--width", type=int, default=1000, help="working resolution")
    parser.add_argument("--size", type=int, default=360, help="output size in pixels")
    args = parser.parse_args()

    image = Image.open(args.source).convert("L")
    if args.crop:
        image = image.crop(tuple(int(v) for v in args.crop.split(",")))
    image = image.resize((args.width, int(args.width * image.height / image.width)), Image.LANCZOS)
    flat = remove_wide_marks(flatten_paper(image), args.thick)
    drawing = ImageOps.autocontrast(crop_to_content(flat, 215, 12), cutoff=1)
    drawing.convert("RGB").resize((args.size, args.size), Image.LANCZOS).save(args.output, "WEBP", quality=82)
    print(f"{args.output}: {args.size}x{args.size}")


if __name__ == "__main__":
    main()
