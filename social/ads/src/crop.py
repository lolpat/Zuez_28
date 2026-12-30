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
  'news':     ('news-direction', {'th': (620, 150, 2490, 9480), 'en': (620, 150, 2490, 9480)}),  # the whole page, it scrolls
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
            # hide each room's grey "xx% win · N signals" line: only the room name and this month's figure stay
            px = im.load(); runs, cur = [], None
            for y in range(120, im.height):
                m = max(sum(px[x, y]) // 3 for x in range(150, 900, 3))
                if m > 60: cur = [y, y, m] if cur is None else [cur[0], y, max(cur[2], m)]
                elif cur: runs.append(cur); cur = None
            for y0, y1, m in runs:
                if m < 215:
                    for y in range(y0 - 4, y1 + 5):   # copy the row just above the line, so the card's gradient carries on
                        for x in range(145, 980): px[x, y] = px[x, y0 - 6]
        if name == 'news': im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
        im.save(f'{OUT}/{lang}-{name}.jpg', quality=92)
        print(lang, name, im.size)
