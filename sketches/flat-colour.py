#!/usr/bin/env python3
"""Make the two icon images for one sketch.

Usage:
    python3 sketches/flat-colour.py sketches/allage.png \
        assets/vibearium/allage-drawing.webp assets/vibearium/allage-flat.webp

The first output is the drawing itself: paper flattened, cropped, square.
The second is a flat-colour version of the same drawing, filled by hand from
the closed shapes in the traced line work. Needs Pillow.
"""

import argparse
from collections import deque
from PIL import Image, ImageFilter, ImageOps

PAPER = (247, 244, 236)
INK = (43, 43, 43)
CREAM = (248, 232, 214)
FILLING = (240, 201, 172)
TEAL = (62, 112, 114)
TEAL_FILL = (122, 166, 166)
OCHRE = (214, 148, 66)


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
    return ImageOps.autocontrast(out, cutoff=1)


def crop_to_content(image, threshold, pad):
    px = image.load()
    xs = [x for y in range(image.height) for x in range(image.width) if px[x, y] < threshold]
    ys = [y for y in range(image.height) for x in range(image.width) if px[x, y] < threshold]
    x0, y0 = max(0, min(xs) - pad), max(0, min(ys) - pad)
    x1, y1 = min(image.width - 1, max(xs) + pad), min(image.height - 1, max(ys) + pad)
    crop = image.crop((x0, y0, x1 + 1, y1 + 1))
    side = max(crop.width, crop.height)
    canvas = Image.new("L", (side, side), 255)
    canvas.paste(crop, ((side - crop.width) // 2, (side - crop.height) // 2))
    return canvas


def mask(canvas, stroke):
    """Ink as a list of rows, widened by stroke pixels."""
    px = canvas.load()
    grid = [[1 if px[x, y] < 215 else 0 for x in range(canvas.width)] for y in range(canvas.height)]
    out = [[0] * canvas.width for _ in range(canvas.height)]
    for y in range(canvas.height):
        for x in range(canvas.width):
            if grid[y][x]:
                for dy in range(-stroke, stroke + 1):
                    for dx in range(-stroke, stroke + 1):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < canvas.height and 0 <= nx < canvas.width:
                            out[ny][nx] = 1
    return out


def components(mask, eight_way):
    width, height = len(mask[0]), len(mask)
    seen = [[0] * width for _ in range(height)]
    neighbours = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)) if eight_way else ((1, 0), (-1, 0), (0, 1), (0, -1))
    result = []
    for y in range(height):
        for x in range(width):
            if mask[y][x] and not seen[y][x]:
                seen[y][x] = 1
                queue = deque([(x, y)])
                comp = []
                while queue:
                    cx, cy = queue.popleft()
                    comp.append((cx, cy))
                    for dx, dy in neighbours:
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < width and 0 <= ny < height and mask[ny][nx] and not seen[ny][nx]:
                            seen[ny][nx] = 1
                            queue.append((nx, ny))
                result.append(comp)
    return result


def bounding_box(comp):
    xs = [p[0] for p in comp]
    ys = [p[1] for p in comp]
    return min(xs), max(xs), min(ys), max(ys)


def paint(mask):
    """Fill the drawing with flat colour, then draw the ink on top.

    The cake is the largest ink shape. To the left of it are the planets, above
    its top surface the candle and flame.
    """
    width, height = len(mask[0]), len(mask)
    empty = [[0 if mask[y][x] else 1 for x in range(width)] for y in range(height)]
    shapes = components(mask, eight_way=True)
    cake_min_x, cake_max_x, cake_min_y, cake_max_y = bounding_box(max(shapes, key=len))

    background = bounding_box(max(components(empty, eight_way=False), key=len))
    holes = [c for c in components(empty, eight_way=False)
             if bounding_box(c) != background and len(c) >= 8]
    top_y = min(bounding_box(c)[2] for c in holes if cake_min_x <= bounding_box(c)[0]
                and bounding_box(c)[1] <= cake_max_x and bounding_box(c)[2] > cake_min_y)
    layers = [bounding_box(c) for c in shapes
              if cake_min_x <= bounding_box(c)[0] and bounding_box(c)[1] <= cake_max_x
              and bounding_box(c)[3] - bounding_box(c)[2] < 40]
    filling = (min(b[2] for b in layers), max(b[3] for b in layers)) if layers else (0, 0)

    image = Image.new("RGB", (width, height), PAPER)
    px = image.load()

    for comp in holes:
        min_x, max_x, min_y, max_y = bounding_box(comp)
        if max_x < cake_min_x:
            colour = TEAL_FILL
        elif cake_min_x <= min_x and max_x <= cake_max_x and min_y > top_y:
            colour = FILLING if filling[0] < (min_y + max_y) / 2 < filling[1] else CREAM
        else:
            continue
        for x, y in comp:
            px[x, y] = colour

    for comp in shapes:
        min_x, max_x, min_y, max_y = bounding_box(comp)
        planet = max_x < cake_min_x
        flame = min_y < top_y and min_x <= cake_max_x and max_x >= cake_min_x
        for x, y in comp:
            if planet:
                px[x, y] = TEAL
            elif flame and y < top_y:
                px[x, y] = OCHRE
            else:
                px[x, y] = INK

    return image


def clean_paper(canvas):
    """Drop the paper noise, thicken the pencil line, darken it to ink."""
    ink = canvas.filter(ImageFilter.MinFilter(5))
    return ink.point(lambda p: 255 if p >= 200 else int(p * 0.55))


def remove_speckle(mask, min_size):
    for comp in components(mask, eight_way=True):
        if len(comp) < min_size:
            for x, y in comp:
                mask[y][x] = 0
    return mask


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="photo or scan of the sketch")
    parser.add_argument("drawing", help="webp of the drawing itself")
    parser.add_argument("flat", help="webp of the flat-colour version")
    parser.add_argument("--width", type=int, default=1000, help="working resolution")
    parser.add_argument("--size", type=int, default=360, help="output size in pixels")
    parser.add_argument("--stroke", type=int, default=6, help="line widening for the fills")
    parser.add_argument("--speckle", type=int, default=40, help="smallest dot to keep in the line work")
    args = parser.parse_args()

    image = Image.open(args.source).convert("L")
    image = image.resize((args.width, int(args.width * image.height / image.width)), Image.LANCZOS)
    canvas = crop_to_content(flatten_paper(image), 200, 14)

    clean_paper(canvas).convert("RGB").resize((args.size, args.size), Image.LANCZOS).save(
        args.drawing, "WEBP", quality=80
    )
    flat = paint(remove_speckle(mask(canvas, args.stroke), args.speckle))
    flat.resize((args.size, args.size), Image.LANCZOS).save(args.flat, "WEBP", quality=80)
    print(f"{args.drawing} and {args.flat}: {args.size}x{args.size}")


if __name__ == "__main__":
    main()
