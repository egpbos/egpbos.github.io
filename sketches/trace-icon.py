#!/usr/bin/env python3
"""Turn a photo of a pencil sketch into a site icon.

Usage:
    python3 sketches/trace-icon.py sketches/allage.png assets/vibearium/allage.svg

The sketch is thresholded, cleared of speckle, widened to marker thickness,
centred in a square, traced with potrace in Docker, and written as an SVG with
a 100 by 100 viewBox and ink colour INK.
"""

import argparse
import re
import shutil
import statistics
import subprocess
import tempfile
from collections import deque
from pathlib import Path

from PIL import Image

INK = "#2b2b2b"


def load_lines(path, width, threshold_std):
    """Return a 0/1 grid of the pencil lines."""
    im = Image.open(path).convert("L")
    im = im.resize((width, int(width * im.height / im.width)), Image.LANCZOS)
    px = im.load()
    pixels = [px[x, y] for y in range(im.height) for x in range(im.width)]
    threshold = statistics.mean(pixels) - threshold_std * statistics.stdev(pixels)
    return [[1 if px[x, y] < threshold else 0 for x in range(im.width)]
            for y in range(im.height)]


def drop_speckle(grid, min_size):
    """Remove connected components smaller than min_size pixels."""
    height, width = len(grid), len(grid[0])
    seen = [[0] * width for _ in range(height)]
    out = [[0] * width for _ in range(height)]
    for y in range(height):
        for x in range(width):
            if grid[y][x] and not seen[y][x]:
                queue = deque([(x, y)])
                seen[y][x] = 1
                component = []
                while queue:
                    cx, cy = queue.popleft()
                    component.append((cx, cy))
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            nx, ny = cx + dx, cy + dy
                            if 0 <= nx < width and 0 <= ny < height:
                                if grid[ny][nx] and not seen[ny][nx]:
                                    seen[ny][nx] = 1
                                    queue.append((nx, ny))
                if len(component) >= min_size:
                    for cx, cy in component:
                        out[cy][cx] = 1
    return out


def dilate(grid, radius):
    """Widen the strokes so the icon reads at small sizes."""
    height, width = len(grid), len(grid[0])
    out = [[0] * width for _ in range(height)]
    for y in range(height):
        for x in range(width):
            if grid[y][x]:
                for dy in range(-radius, radius + 1):
                    for dx in range(-radius, radius + 1):
                        ny, nx = y + dy, x + dx
                        if 0 <= ny < height and 0 <= nx < width:
                            out[ny][nx] = 1
    return out


def crop_to_content(grid, pad):
    """Crop the grid to the drawing, with pad pixels of margin."""
    height, width = len(grid), len(grid[0])
    xs = [x for y in range(height) for x in range(width) if grid[y][x]]
    ys = [y for y in range(height) for x in range(width) if grid[y][x]]
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(width - 1, x1), min(height - 1, y1)
    return [[grid[y][x] for x in range(x0, x1 + 1)] for y in range(y0, y1 + 1)]


def write_pbm(canvas, path):
    height = len(canvas)
    width = len(canvas[0])
    with open(path, "wb") as f:
        f.write(b"P4\n%d %d\n" % (width, height))
        for y in range(height):
            row = bytearray()
            for x in range(0, width, 8):
                byte = 0
                for i in range(8):
                    if x + i < width and canvas[y][x + i]:
                        byte |= 1 << (7 - i)
                row.append(byte)
            f.write(bytes(row))


def trace_svg(pbm_path):
    """Trace a PBM with potrace, in Docker."""
    if not shutil.which("docker"):
        raise SystemExit("docker is needed to run potrace")
    subprocess.run(
        ["docker", "run", "--rm", "-v", f"{pbm_path.parent}:/work", "-w", "/work", "alpine:3.20",
         "sh", "-c", "apk add -q potrace && potrace -s -o trace.svg -k 0.4 -a 1 input.pbm"],
        check=True,
    )
    with open(pbm_path.parent / "trace.svg") as f:
        return f.read()


def icon_svg(potrace_svg):
    """Rewrite the potrace output as an icon in ink colour, keeping the aspect."""
    box = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', potrace_svg)
    transform = re.search(r'<g transform="([^"]+)"', potrace_svg).group(1)
    body = potrace_svg.split("<g transform=")[1].split(">", 1)[1].split("</g>")[0]
    paths = re.findall(r'<path[^>]*?d="([^"]+)"', body.replace("\n", " "))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {box.group(1)} {box.group(2)}" '
            f'fill="{INK}">\n'
            f'<g transform="{transform}">\n'
            + "\n".join(f'<path d="{d}"/>' for d in paths)
            + "\n</g>\n</svg>\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="photo or scan of the sketch")
    parser.add_argument("output", help="SVG icon to write")
    parser.add_argument("--width", type=int, default=1000, help="working resolution")
    parser.add_argument("--threshold", type=float, default=2.0,
                        help="how many standard deviations below the paper tone a line is")
    parser.add_argument("--min-size", type=int, default=25, help="smallest speckle to keep")
    parser.add_argument("--stroke", type=int, default=6, help="stroke dilation in pixels")
    parser.add_argument("--pad", type=int, default=10, help="margin around the drawing")
    args = parser.parse_args()

    lines = load_lines(args.source, args.width, args.threshold)
    lines = drop_speckle(lines, args.min_size)
    canvas = crop_to_content(dilate(lines, args.stroke), args.pad)
    work = Path(tempfile.mkdtemp())
    try:
        write_pbm(canvas, work / "input.pbm")
        svg = icon_svg(trace_svg(work / "input.pbm"))
    finally:
        shutil.rmtree(work)
    with open(args.output, "w") as f:
        f.write(svg)
    print(f"{args.output}: {len(canvas[0])}x{len(canvas)} drawing, {len(svg)} bytes")


if __name__ == "__main__":
    main()
