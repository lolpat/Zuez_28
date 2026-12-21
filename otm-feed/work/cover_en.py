"""English cover frame (frame 0, fades out at 0.45 s) for Instagram Trial Reels: black background with a gold glow, a
small OTM emblem, a key scene from this video (assets/cover_art.png, a frame of the video's own drawings with English
labels), the title (line 1 white, line 2 gold; a one-line title is gold) and a gold-outlined "MINDSET • EN" tag.
Call add() after write(); it patches index.html."""
import re


def _size(line, base=112, width=960):
    return min(base, int(width / (len(line) * 0.74)))


def add(root, lines, tag="MINDSET • EN", fade_at=0.45):
    p = f"{root}/index.html"; h = open(p).read()
    assert 'id="cover"' not in h
    lines = [l for l in lines if l]
    if len(lines) == 1:
        rows = f'<div class="l2" style="font-size:{_size(lines[0], 132)}px">{lines[0]}</div>'
    else:
        rows = (f'<div class="l1" style="font-size:{_size(lines[0])}px">{lines[0]}</div>'
                f'<div class="l2" style="font-size:{_size(lines[1])}px">{lines[1]}</div>')
    css = """
#cover { position: absolute; inset: 0; z-index: 50; display: flex; flex-direction: column; align-items: center; justify-content: center;
  background: radial-gradient(ellipse at 50% 45%, #3d2e0e 0%, #1c1507 36%, #080604 70%, #000 100%); font-family: Montserrat, sans-serif; }
#cover .em { width: 150px; filter: drop-shadow(0 0 24px rgba(242,199,92,0.7)); margin-bottom: 18px; }
#cover .art { width: 900px; height: 720px; object-fit: cover; filter: brightness(1.35) contrast(1.05);
  -webkit-mask-image: radial-gradient(ellipse 50% 50% at 50% 50%, #000 62%, transparent 100%); mask-image: radial-gradient(ellipse 50% 50% at 50% 50%, #000 62%, transparent 100%); }
#cover .l1, #cover .l2 { font-weight: 900; line-height: 1.08; text-align: center; letter-spacing: 0.01em; white-space: nowrap; }
#cover .l1 { color: #fff; text-shadow: 0 4px 0 #000, 0 0 28px rgba(0,0,0,0.7); margin-top: 6px; }
#cover .l2 { color: #f2c75c; text-shadow: 0 4px 0 #000, 0 0 34px rgba(242,199,92,0.45); }
#cover .tag { margin-top: 44px; padding: 12px 36px; border: 3px solid #f2c75c; border-radius: 40px; color: #f2c75c; font-size: 38px;
  font-weight: 800; letter-spacing: 0.14em; }
"""
    div = (f'<div id="cover"><img class="em" src="assets/otm_emblem.png" alt=""/><img class="art" src="assets/cover_art.png" alt=""/>'
           f'{rows}<div class="tag">{tag}</div></div>\n      ')
    h = h.replace("</style>", css + "</style>", 1)
    h = h.replace('<audio id=', div + '<audio id=', 1)
    h = re.sub(r'(\n\s*window\.__timelines\[)', f'\n        tl.to("#cover", {{opacity: 0, duration: 0.3, ease: "power1.in"}}, {fade_at});\\1', h, count=1)
    assert h.count('id="cover"') == 1 and 'tl.to("#cover"' in h
    open(p, "w").write(h)
