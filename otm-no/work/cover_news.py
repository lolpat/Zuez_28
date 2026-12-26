"""News-style post cover (owner's choice, 26 Dec 2026: "a cover with pictures like the News session"): a bright paper page,
navy topic tag + handle pill, a navy title bar (line 1 white, line 2 yellow) and a row of framed pictures. Fully
visible at frame 0, fades out at 0.45 s like cover.add(). Landscape 1920x1080. Call after write_wide()."""
import re

FONT = "".join(f"@font-face {{ font-family: 'KanitC'; font-weight: 800; font-display: block; src: url('assets/fonts/kanit-{s}-800-normal.woff2') format('woff2'); }}\n"
               for s in ("thai", "latin"))
NAVY, YEL, RED = "#1f2d5a", "#ffd23f", "#e0322b"


def add(root, l1, l2, tag, handle, pics, fade_at=0.45, dark=True):
    """dark=True (owner's choice, 26 Dec 2026: "black"): the usual OTM dark-gold page; dark=False: the paper page"""
    p = f"{root}/index.html"; h = open(p).read()
    assert 'id="cover"' not in h
    css = FONT + f"""
#cover {{ position: absolute; inset: 0; z-index: 50; background: #ece9e2 url('assets/img/paper_w.jpg') center / cover no-repeat;
  font-family: KanitC, Kanit, Montserrat, sans-serif; }}
#cover .tg {{ position: absolute; left: 60px; top: 40px; background: {NAVY}; color: #fff; font-size: 34px; font-weight: 800;
  padding: 10px 26px; border-radius: 6px; box-shadow: 0 4px 0 rgba(0,0,0,0.18); letter-spacing: 0.04em; }}
#cover .hd {{ position: absolute; right: 60px; top: 40px; background: #fff; color: {NAVY}; font-size: 32px; font-weight: 800;
  padding: 10px 26px 10px 60px; border-radius: 6px; box-shadow: 0 4px 0 rgba(0,0,0,0.18); font-family: Montserrat, sans-serif; }}
#cover .hd::before {{ content: ""; position: absolute; left: 22px; top: 50%; width: 22px; height: 22px; margin-top: -11px; border-radius: 50%; background: {RED}; }}
#cover .bar {{ position: absolute; left: 50%; top: 120px; transform: translateX(-50%); background: {NAVY}; border-radius: 10px;
  padding: 18px 64px 22px; text-align: center; box-shadow: 0 7px 0 rgba(0,0,0,0.22); white-space: nowrap; }}
#cover .bar .a {{ color: #fff; font-size: 96px; font-weight: 800; line-height: 1.08; }}
#cover .bar .b {{ color: {YEL}; font-size: 104px; font-weight: 800; line-height: 1.08; }}
#cover .ul {{ position: absolute; left: 50%; top: 432px; width: 140px; height: 10px; margin-left: -70px; background: {RED}; }}
#cover .row {{ position: absolute; left: 0; right: 0; top: 490px; display: flex; justify-content: center; gap: 46px; }}
#cover .ph {{ width: 570px; height: 320px; background: #fff; padding: 12px; box-shadow: 0 10px 18px rgba(0,0,0,0.28); }}
#cover .ph img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
#cover .ph:nth-child(1) {{ transform: rotate(-3deg) translateY(14px); }}
#cover .ph:nth-child(3) {{ transform: rotate(3deg) translateY(14px); }}
#cover .ft {{ position: absolute; left: 0; right: 0; top: 905px; display: flex; justify-content: center; align-items: center; gap: 22px; }}
#cover .ft img {{ width: 96px; filter: drop-shadow(0 3px 4px rgba(0,0,0,0.3)); }}
#cover .ft span {{ color: #1f2d5a; font-family: Montserrat, sans-serif; font-weight: 800; font-size: 40px; letter-spacing: 0.22em; }}
"""

    if dark:
        css += """
#cover { background: radial-gradient(ellipse at 50% 46%, #4a3812 0%, #241a08 38%, #0b0905 75%, #050403 100%); }
#cover .tg { background: transparent; color: #f2c75c; border: 3px solid #f2c75c; box-shadow: none; }
#cover .hd { background: rgba(0,0,0,0.45); color: #fff; border: 2px solid rgba(242,199,92,0.7); box-shadow: none; }
#cover .bar { background: rgba(5,4,3,0.82); border: 3px solid #f2c75c; box-shadow: 0 0 40px rgba(242,199,92,0.35); }
#cover .bar .b { color: #f2c75c; }
#cover .ul { background: #f2c75c; }
#cover .ph { background: #f2c75c; padding: 6px; box-shadow: 0 0 26px rgba(242,199,92,0.35), 0 10px 18px rgba(0,0,0,0.6); }
#cover .ft span { color: #f2c75c; }
#cover .ft img { filter: drop-shadow(0 0 16px rgba(242,199,92,0.6)); }
"""
    phs = "".join(f'<div class="ph"><img src="assets/img/{n}.jpg" alt=""/></div>' for n in pics)
    div = (f'<div id="cover"><div class="tg">{tag}</div><div class="hd">{handle}</div>'
           f'<div class="bar"><div class="a">{l1}</div><div class="b">{l2}</div></div><div class="ul"></div>'
           f'<div class="row">{phs}</div><div class="ft"><img src="assets/otm_emblem.png" alt=""/><span>ORDER THE MARKET</span></div></div>\n      ')
    h = h.replace("</style>", css + "</style>", 1)
    h = h.replace('<audio id=', div + '<audio id=', 1)
    h = re.sub(r'(\n\s*window\.__timelines\[)', f'\n        tl.to("#cover", {{opacity: 0, duration: 0.3, ease: "power1.in"}}, {fade_at});\\1', h, count=1)
    assert h.count('id="cover"') == 1 and 'tl.to("#cover"' in h
    open(p, "w").write(h)
