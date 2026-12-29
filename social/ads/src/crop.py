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
  'rooms':    ('landing', {'th': (166, 5890, 1960, 6530), 'en': (166, 6408, 1960, 7045)}),  # room table + this month only
}
os.makedirs(OUT, exist_ok=True)
for name, (f, boxes) in BOX.items():
    for lang, b in boxes.items():
        src = Image.open(f'{SRC}/{lang}-{f}.jpg').convert('RGB')
        im = src.crop(b)
        if name == 'rooms':  # join the room-name column to the "this month" column; RR and total pips stay out
            left, right = src.crop((b[0], b[1], 980, b[3])), src.crop((1640, b[1], b[2], b[3]))
            im = Image.new('RGB', (left.width + right.width, left.height))
            im.paste(left, (0, 0)); im.paste(right, (left.width, 0))
        im.save(f'{OUT}/{lang}-{name}.jpg', quality=92)
        print(lang, name, im.size)
