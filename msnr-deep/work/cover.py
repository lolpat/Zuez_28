"""Cover frame for TikTok / Instagram thumbnails: a bright, readable title card that is fully visible at frame 0 and
fades out at 0.45 s (before the hook's first words), so the platforms' auto-picked first-frame cover is never a dark,
empty frame. Centred in the 3:4 grid crop (y 240-1680). Call add() after write(); it patches index.html."""
import re

FONT = "".join(f"@font-face {{ font-family: 'KanitC'; font-weight: 800; font-display: block; src: url('assets/fonts/kanit-{s}-800-normal.woff2') format('woff2'); }}\n"
               for s in ("thai", "latin"))


def add(root, lines, tag="MINDSET • TH", fade_at=0.45):
    p = f"{root}/index.html"; h = open(p).read()
    assert 'id="cover"' not in h
    l1, l2 = lines
    def fs(t):   # one line each: shrink long lines (Kanit 800 caps are about 0.68 em wide; Thai about 0.56 em)
        th = any(0x0E00 <= ord(ch) <= 0x0E7F for ch in t)
        n = sum(1 for ch in t if not (0x0E31 == ord(ch) or 0x0E34 <= ord(ch) <= 0x0E3A or 0x0E47 <= ord(ch) <= 0x0E4E))
        return min(112, int(980 / (n * (0.56 if th else 0.68))))
    css = FONT + """
#cover { position: absolute; inset: 0; z-index: 50; display: flex; flex-direction: column; align-items: center; justify-content: center;
  background: radial-gradient(ellipse at 50% 46%, #4a3812 0%, #241a08 38%, #0b0905 75%, #050403 100%); font-family: KanitC, Kanit, sans-serif; }
#cover img { width: 300px; filter: drop-shadow(0 0 34px rgba(242,199,92,0.75)); margin-bottom: 40px; }
#cover .l1 { font-size: 112px; font-weight: 800; color: #fff; line-height: 1.12; text-align: center; padding: 0 40px;
  text-shadow: 0 4px 0 #000, 0 0 30px rgba(0,0,0,0.6); }
#cover .l2 { font-size: 112px; font-weight: 800; color: #f2c75c; line-height: 1.12; text-align: center; padding: 0 40px;
  text-shadow: 0 4px 0 #000, 0 0 36px rgba(242,199,92,0.45); }
#cover .tag { margin-top: 56px; padding: 14px 38px; border: 3px solid #f2c75c; border-radius: 40px; color: #f2c75c; font-size: 40px;
  font-weight: 800; letter-spacing: 0.12em; }
"""
    div = (f'<div id="cover"><img src="assets/otm_emblem.png" alt=""/><div class="l1" style="font-size:{fs(l1)}px">{l1}</div><div class="l2" style="font-size:{fs(l2)}px">{l2}</div>'
           f'<div class="tag">{tag}</div></div>\n      ')
    h = h.replace("</style>", css + "</style>", 1)
    h = h.replace('<audio id=', div + '<audio id=', 1)
    h = re.sub(r'(\n\s*window\.__timelines\[)', f'\n        tl.to("#cover", {{opacity: 0, duration: 0.3, ease: "power1.in"}}, {fade_at});\\1', h, count=1)
    assert h.count('id="cover"') == 1 and 'tl.to("#cover"' in h
    open(p, "w").write(h)
