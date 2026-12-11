#!/usr/bin/env python3
"""Generate simple, original, tileable textures for Roblox with Pillow and numpy.

  make_texture.py solid  -o out.png --color "#8a6f4d" [--size 512]
  make_texture.py noise  -o out.png --color "#8a6f4d" [--size 512] [--variation 0.25] [--blur 6] [--seed 1]
  make_texture.py studs  -o out.png --color "#c4281c" [--size 512] [--count 4]
  make_texture.py normal -i color.png -o normal.png [--strength 2.0]
  make_texture.py rough  -i color.png -o rough.png [--base 0.7] [--contrast 0.3]

Sizes should be powers of two. Noise, studs and the derived maps wrap around, so they tile.
"""
import argparse

import numpy as np
from PIL import Image


def parse_color(text):
    text = text.lstrip("#")
    if len(text) != 6:
        raise SystemExit("--color must look like #RRGGBB")
    return np.array([int(text[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def save_rgb(path, array):
    Image.fromarray(np.clip(array, 0, 255).astype(np.uint8), "RGB").save(path)


def tileable_noise(size, blur, seed):
    """Gaussian-filtered white noise, filtered in the frequency domain so it wraps."""
    rng = np.random.default_rng(seed)
    spectrum = np.fft.fft2(rng.standard_normal((size, size)))
    freq = np.fft.fftfreq(size)
    fx, fy = np.meshgrid(freq, freq)
    spectrum *= np.exp(-2 * (np.pi * blur) ** 2 * (fx ** 2 + fy ** 2))
    field = np.real(np.fft.ifft2(spectrum))
    return (field - field.mean()) / (field.std() + 1e-9)


def load_gray(path):
    return np.asarray(Image.open(path).convert("L"), dtype=np.float32) / 255.0


def cmd_solid(a):
    save_rgb(a.output, np.ones((a.size, a.size, 3), np.float32) * parse_color(a.color))


def cmd_noise(a):
    base = parse_color(a.color)
    field = tileable_noise(a.size, a.blur, a.seed)[..., None]
    save_rgb(a.output, base * (1 + a.variation * field))


def cmd_studs(a):
    base = parse_color(a.color)
    cell = a.size // a.count
    yy, xx = np.mgrid[0:cell, 0:cell].astype(np.float32)
    cx = cy = (cell - 1) / 2
    r = np.hypot(xx - cx, yy - cy) / (cell * 0.34)
    inside = np.clip((1.0 - r) * 8, 0, 1)
    dome = np.sqrt(np.clip(1 - np.minimum(r, 1) ** 2, 0, 1))
    shade = 0.78 + 0.32 * dome * (1 - 0.35 * ((xx - cx) + (yy - cy)) / cell)
    tile = base * (0.88 + (shade - 0.88) * inside)[..., None]
    save_rgb(a.output, np.tile(tile, (a.count, a.count, 1))[: a.size, : a.size])


def cmd_normal(a):
    height = load_gray(a.input)
    dx = (np.roll(height, -1, axis=1) - np.roll(height, 1, axis=1)) * a.strength
    dy = (np.roll(height, -1, axis=0) - np.roll(height, 1, axis=0)) * a.strength
    normal = np.dstack([-dx, -dy, np.ones_like(height)])
    normal /= np.linalg.norm(normal, axis=2, keepdims=True)
    save_rgb(a.output, (normal * 0.5 + 0.5) * 255)  # tangent space, +Y up


def cmd_rough(a):
    gray = load_gray(a.input)
    rough = a.base + a.contrast * (0.5 - gray)
    save_rgb(a.output, np.dstack([rough] * 3) * 255)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name, fn in (("solid", cmd_solid), ("noise", cmd_noise), ("studs", cmd_studs),
                     ("normal", cmd_normal), ("rough", cmd_rough)):
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        p.add_argument("-o", "--output", required=True)
        if name in ("normal", "rough"):
            p.add_argument("-i", "--input", required=True)
        else:
            p.add_argument("--color", required=True)
            p.add_argument("--size", type=int, default=512)
        if name == "noise":
            p.add_argument("--variation", type=float, default=0.25)
            p.add_argument("--blur", type=float, default=6.0)
            p.add_argument("--seed", type=int, default=1)
        if name == "studs":
            p.add_argument("--count", type=int, default=4)
        if name == "normal":
            p.add_argument("--strength", type=float, default=2.0)
        if name == "rough":
            p.add_argument("--base", type=float, default=0.7)
            p.add_argument("--contrast", type=float, default=0.3)
    args = parser.parse_args()
    if hasattr(args, "size") and (args.size < 16 or args.size & (args.size - 1)):
        raise SystemExit("--size must be a power of two, 16 or more")
    args.fn(args)


if __name__ == "__main__":
    main()
