#!/usr/bin/env python3
"""Generate the crumpled-paper background used by the explainer style.

Needs numpy + Pillow (only to regenerate the bundled asset; render.py does not).
    python3 make_paper.py out.jpg --size 1920 --seed 7
"""
import argparse
import numpy as np
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("--size", type=int, default=1920)
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--folds", type=int, default=70)
a = ap.parse_args()

rng = np.random.default_rng(a.seed)
n = a.size
y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n
h = np.zeros((n, n), np.float32)
# Each fold is a crease line: height ~ -|signed distance|, so the field is piecewise planar
# with sharp ridges/valleys — the faceted look of crumpled paper.
for i in range(a.folds):
    ang = rng.uniform(0, np.pi)
    nx, ny = np.cos(ang), np.sin(ang)
    cx, cy = rng.uniform(-0.1, 1.1, 2)
    d = (x - cx) * nx + (y - cy) * ny
    reach = rng.uniform(0.08, 0.6)            # how far from the crease it influences
    amp = rng.uniform(0.2, 1.0) * (1 if rng.random() < 0.5 else -1)
    # local creases: falloff along the fold so lines don't span the whole sheet
    tx, ty = -ny, nx
    along = (x - cx) * tx + (y - cy) * ty
    length = rng.uniform(0.2, 0.9)
    fall = np.clip(1 - np.abs(along) / length, 0, 1) ** 1.5
    h += amp * fall * np.clip(reach - np.abs(d), 0, None)

gy, gx = np.gradient(h * n * 0.9)
nz = 1.0 / np.sqrt(gx ** 2 + gy ** 2 + 1)
lx, ly, lz = -0.45, -0.55, 0.70                # light from top-left
shade = (-gx * lx - gy * ly + lz) * nz
shade = (shade - shade.mean()) / (shade.std() + 1e-6)

base = np.array([228, 225, 218], np.float32)    # warm light-grey paper
img = base[None, None, :] + shade[..., None] * 9.0
img += rng.normal(0, 2.2, (n, n, 1))            # grain
# soft vignette
v = 1 - 0.10 * (((x - 0.5) ** 2 + (y - 0.5) ** 2) / 0.5)
img *= v[..., None]
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
im.save(a.out, quality=88)
print(a.out)
