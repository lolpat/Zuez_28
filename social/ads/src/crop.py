"""Crop the cards each beat needs from the real demo-site screenshots.
Boxes are in screenshot pixels (2x). Run from the repo root: python3 social/ads/src/crop.py"""
from PIL import Image
import os
SRC = 'social/ads/shots'
OUT = 'social/ads/src/crops'
BOX = {
  # name: (file, {lang: (x0, y0, x1, y1)})
  'calendar': ('journal', {'th': (640, 1650, 1840, 3075), 'en': (640, 1640, 1840, 3040)}),
  'kpis':     ('journal', {'th': (640, 640, 1840, 1640), 'en': (640, 640, 1840, 1640)}),
  'popup':    ('trade-popup', {'th': (660, 72, 1900, 1724), 'en': (660, 72, 1900, 1724)}),
  'podium':   ('leaderboard', {'th': (640, 160, 2520, 1740), 'en': (640, 160, 2520, 1740)}),
  'rooms':    ('landing', {'th': (150, 5210, 2410, 6600), 'en': (150, 5730, 2410, 7120)}),
}
os.makedirs(OUT, exist_ok=True)
for name, (f, boxes) in BOX.items():
    for lang, b in boxes.items():
        im = Image.open(f'{SRC}/{lang}-{f}.jpg').convert('RGB').crop(b)
        im.save(f'{OUT}/{lang}-{name}.jpg', quality=92)
        print(lang, name, im.size)
