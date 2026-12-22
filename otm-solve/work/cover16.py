"""Frame-0 cover for the landscape explainers: a bright card (gold glow, a key scene from the video as a faded backdrop,
OTM emblem, a two-line title kept near the centre so Instagram's grid crop keeps it, and a tag). It fades out at 0.45 s,
so the auto-picked cover is never dark. The same frame is saved as cover.jpg."""


def cover(l1, l2, tag, thai=False, fade_at=0.45):
    fam = "Kanit" if thai else "Space Grotesk"
    n = max(len(l1), len(l2))
    size = min(96, int(800 / (n * (0.66 if thai else 0.6))))
    css = f"""
#cover {{ position: absolute; inset: 0; background: #0b0906; overflow: hidden; }}
#cover .art {{ position: absolute; inset: 0; width: 1920px; height: 1080px; object-fit: cover; opacity: 0.42; filter: blur(1.5px) brightness(1.25); }}
#cover .glow {{ position: absolute; inset: 0; background: radial-gradient(ellipse 42% 60% at 50% 50%, rgba(244,220,136,0.30), rgba(206,172,92,0.10) 55%, rgba(0,0,0,0.55) 100%); }}
#cover .box {{ position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: 900px; text-align: center; }}
#cover .em {{ width: 120px; height: auto; filter: drop-shadow(0 0 20px rgba(244,220,136,0.6)); margin-bottom: 18px; }}
#cover .l1, #cover .l2 {{ font-family: '{fam}'; font-weight: 700; font-size: {size}px; line-height: 1.08; letter-spacing: 0.01em; white-space: nowrap;
  text-shadow: 0 4px 0 #000, 0 0 30px rgba(0,0,0,0.8); }}
#cover .l1 {{ color: #fbf4e0; }}
#cover .l2 {{ color: #F4DC88; }}
#cover .tag {{ display: inline-block; margin-top: 26px; padding: 10px 26px; border: 2px solid #CEAC5C; border-radius: 40px; font: 600 26px Inter;
  letter-spacing: 0.2em; color: #F4DC88; background: rgba(0,0,0,0.45); }}
"""
    html = (f'<div id="cover"><img class="art" src="assets/cover_art.png" alt=""/><div class="glow"></div><div class="box">'
            f'<img class="em" src="assets/otm_emblem.png" alt=""/><div class="l1">{l1}</div><div class="l2">{l2}</div>'
            f'<div class="tag">{tag}</div></div></div>')
    tl_line = f'tl.to("#cover", {{opacity: 0, duration: 0.3}}, {fade_at});'
    return html, css, tl_line
