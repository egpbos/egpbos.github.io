#!/usr/bin/env python3
"""Clean a sketch photo into the icon of the drawing itself.

Usage:
    python3 sketches/clean-sketch.py sketches/ytsum.png \
        assets/vibearium/ytsum-drawing.webp --crop 20,10,1051,1220

The script needs Pillow. It removes the paper tone, crops to the drawing,
squares the canvas, drops speckle and marks wider than a pencil line, and
darkens the line. Pass --crop when the photo has part of another page in the
corner. --thick sets the widest mark to keep (default 15), --speckle the
smallest dot to keep (default 40). Lower --thick when the drawing has broad
strokes.
"""

import argparse
from PIL import Image, ImageFilter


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
    ink = canvas.point(lambda p: 255 if p < 200 else 0)
    wide = ink.filter(ImageFilter.MinFilter(width)).filter(ImageFilter.MaxFilter(width))
    src = wide.load()
    out = canvas.copy()
    dst = out.load()
    for y in range(canvas.height):
        for x in range(canvas.width):
            if src[x, y] > 128:
                dst[x, y] = 255
    return out


def clean_line(canvas):
    """Drop the paper noise, thicken the pencil line, darken it to ink."""
    ink = canvas.filter(ImageFilter.MinFilter(5))
    return ink.point(lambda p: 255 if p >= 200 else int(p * 0.55))


def components(mask, width, height):
    """Return the connected ink components of a boolean mask, 8-way."""
    seen = [[False] * width for _ in range(height)]
    out = []
    for y in range(height):
        for x in range(width):
            if mask[y][x] and not seen[y][x]:
                stack = [(x, y)]
                seen[y][x] = True
                comp = []
                while stack:
                    cx, cy = stack.pop()
                    comp.append((cx, cy))
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < width and 0 <= ny < height and mask[ny][nx] and not seen[ny][nx]:
                            seen[ny][nx] = True
                            stack.append((nx, ny))
                out.append(comp)
    return out


def remove_speckle(canvas, min_size):
    """Drop ink dots smaller than min_size pixels."""
    if min_size <= 0:
        return canvas
    px = canvas.load()
    mask = [[px[x, y] < 200 for x in range(canvas.width)] for y in range(canvas.height)]
    out = canvas.copy()
    dst = out.load()
    for comp in components(mask, canvas.width, canvas.height):
        if len(comp) < min_size:
            for x, y in comp:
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
    parser.add_argument("--speckle", type=int, default=40, help="smallest ink dot to keep")
    parser.add_argument("--width", type=int, default=1000, help="working resolution")
    parser.add_argument("--size", type=int, default=360, help="output size in pixels")
    args = parser.parse_args()

    image = Image.open(args.source).convert("L")
    if args.crop:
        image = image.crop(tuple(int(v) for v in args.crop.split(",")))
    image = image.resize((args.width, int(args.width * image.height / image.width)), Image.LANCZOS)
    flat = remove_speckle(remove_wide_marks(flatten_paper(image), args.thick), args.speckle)
    drawing = clean_line(crop_to_content(flat, 200, 14))
    drawing.convert("RGB").resize((args.size, args.size), Image.LANCZOS).save(args.output, "WEBP", quality=80)
    print(f"{args.output}: {args.size}x{args.size}")


if __name__ == "__main__":
    main()
