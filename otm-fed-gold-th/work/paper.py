"""OTM "paper" explainer style: a light crumpled-paper background, a navy topic tag + handle pill, a navy title bar with a
yellow keyword, white cards holding pictures (generated icons in assets/pics), coloured label tags, simple bar charts and
big word-by-word captions (white with a navy outline, the spoken word in yellow). Built on the OTM engine (otm.py: S, tl,
cue, K, W, init) with its own write() (paper background instead of the dark starfield). Ends on the OTM outro on navy.
Inspired by the look of an explainer the trader shared; no images, words or audio from it are used."""
from otm import *
import otm
import os
TIKTOK = os.environ.get("PAPER_TIKTOK") == "1"     # content at 80% on a full-bleed paper page (TikTok crops the sides)

NAVY, YEL, RED2, GRN2, BLU2, INK, CARD = "#1f2d5a", "#ffd23f", "#e0322b", "#1f9d55", "#2f6fe0", "#1b1f2a", "#ffffff"


def fam(text):
    return ("Kanit", 800) if any(0x0E00 <= ord(c) <= 0x0E7F for c in text) else ("Montserrat", 800)


def txt(s, x, y, text, size=34, col=INK, anchor="middle", op=1, weight=None, sp=0.01):
    f, w = fam(text)
    return s.add(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="{anchor}" font-family="{f}" font-weight="{weight or w}" font-size="{size}" '
                 f'letter-spacing="{sp}em" fill="{col}" style="opacity:{op}">{text}</text>', "tx")


def tagbox(s, x, y, text, fill=NAVY, col="#ffffff", size=30, op=0, anchor="middle"):
    """a flat rectangular label like the reference (navy / red / green boxes)"""
    f, w = fam(text)
    tw_ = tw(text, size, 0.01) * (1.06 if f == "Kanit" else 1.0) + 34; h = size + 22
    x0 = x - tw_ / 2 if anchor == "middle" else (x if anchor == "start" else x - tw_)
    return s.add(f'<g id="@ID@" style="opacity:{op}"><rect x="{x0:.0f}" y="{y - h / 2:.0f}" width="{tw_:.0f}" height="{h}" rx="6" fill="{fill}" '
                 f'style="filter:drop-shadow(0 3px 0 rgba(0,0,0,0.18))"/><text x="{x0 + tw_ / 2:.0f}" y="{y + size * 0.36:.0f}" text-anchor="middle" '
                 f'font-family="{f}" font-weight="{w}" font-size="{size}" fill="{col}">{text}</text></g>', "tg")


def title(s, parts, t=None, y=300):
    """navy title bar; parts [(text, colour)], keyword in yellow"""
    full = "".join(p for p, _ in parts)
    f, w = fam(full)
    size = 54 if tw(full, 54) < 860 else 44
    tw_ = tw(full, size, 0.01) * (1.08 if f == "Kanit" else 1.0) + 70
    spans = "".join(f'<tspan fill="{c}">{p}</tspan>' for p, c in parts)
    g = s.add(f'<g id="@ID@" style="opacity:{0 if t is not None else 1}"><rect x="{540 - tw_ / 2:.0f}" y="{y - 52}" width="{tw_:.0f}" height="96" rx="8" fill="{NAVY}" '
              f'style="filter:drop-shadow(0 5px 0 rgba(0,0,0,0.2))"/>'
              + "".join(f'<line x1="{540 - 70 + 22 * k}" y1="{y + 62}" x2="{540 - 58 + 22 * k}" y2="{y + 50}" stroke="{BLU2}" stroke-width="5"/>' for k in range(7))
              + f'<text x="540" y="{y + size * 0.36:.0f}" text-anchor="middle" font-family="{f}" font-weight="{w}" font-size="{size}">{spans}</text></g>', "ti")
    if t is not None:
        s.pop(g, t, 0.4, 0.7)
    return g


def card(s, y0=400, h=1000, x0=70, w=940, op=1, t=None):
    c = s.add(f'<rect id="@ID@" x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="{CARD}" '
              f'style="opacity:{0 if t is not None else op};filter:drop-shadow(0 6px 10px rgba(0,0,0,0.18))"/>', "cd")
    if t is not None:
        s.fade(c, t, 0.35, y=12)
    return c


def pic(s, name, x, y, w, t=None, framed=False, op=None):
    """a picture from assets/pics, centred at (x, y)"""
    h = w
    extra = f'<rect x="{x - w / 2 - 8}" y="{y - h / 2 - 8}" width="{w + 16}" height="{h + 16}" rx="6" fill="#fff" stroke="#d7d3c8" stroke-width="2"/>' if framed else ""
    clip = ""
    if framed:
        cid = s.uid("pc")
        clip = f'<defs><clipPath id="{cid}"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="4"/></clipPath></defs>'
    g = s.add(f'<g id="@ID@" style="opacity:{0 if t is not None else 1}">{clip}{extra}<image href="assets/pics/{name}.png" x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" '
              + (f'clip-path="url(#{cid})"' if framed else "") + "/></g>", "pi")
    if t is not None:
        s.pop(g, t, 0.45, 0.5)
    return g


def arrow2(s, x0, y0, x1, y1, col, t, w=7):
    p = s.path(f"M {x0} {y0} L {x1} {y1}", col, w)
    s.draw(p, t, 0.35)
    ang = math.atan2(y1 - y0, x1 - x0); hd = 22
    pts = [(x1, y1), (x1 - hd * math.cos(ang - 0.5), y1 - hd * math.sin(ang - 0.5)), (x1 - hd * math.cos(ang + 0.5), y1 - hd * math.sin(ang + 0.5))]
    h = s.raw(f'<polygon id="@ID@" points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{col}" style="opacity:0"/>', "ah")
    s.fade(h, t + 0.3, 0.15)


def updown(s, x, y, up, col, size=26, op=0):
    """a small filled triangle arrow (no glyphs needed)"""
    d = f"M {x} {y - size} L {x + size * 0.8} {y + size * 0.4} L {x - size * 0.8} {y + size * 0.4} Z" if up else \
        f"M {x} {y + size} L {x + size * 0.8} {y - size * 0.4} L {x - size * 0.8} {y - size * 0.4} Z"
    return s.raw(f'<path id="@ID@" d="{d}" fill="{col}" style="opacity:{op}"/>', "ud")


def bar(s, x, base, h, w, col, t, label=None, lcol=INK, val=None):
    """a bar growing up from y = base"""
    r = s.raw(f'<rect id="@ID@" x="{x - w / 2}" y="{base - h}" width="{w}" height="{h}" fill="{col}"/>', "br")
    tl(f'tl.fromTo("#{r}", {{scaleY: 0, transformOrigin: "50% 100%"}}, {{scaleY: 1, duration: 0.6, ease: "power2.out", immediateRender: false}}, {t:.3f});')
    tl(f'tl.set("#{r}", {{scaleY: 0, transformOrigin: "50% 100%"}}, 0);')
    if val:
        v = tagbox(s, x, base - h - 34, val, col, "#fff", 26); s.fade(v, t + 0.5, 0.3)
    if label:
        lb = tagbox(s, x, base + 34, label, NAVY, "#fff", 24); s.fade(lb, t, 0.3)
    return r


# ------------------------------------------------------------------------------------------------- captions
def captions_big(y=1560, size=58):
    """word-by-word captions, white with a navy outline, the spoken word in yellow (phrases of up to 3 words / 2 TH chunks)"""
    o, c = 0, K("order") - 0.05
    s = S(o, c, first=True)
    T[:] = [ln for ln in T if f'"#{s.id}", {{scale: 1}}' not in ln]
    w, end = G["words"], G["marks"]["order"]
    starts = set(G["marks"].values())
    groups, cur = [], []
    for i in range(end):
        t_ = w[i]["text"]
        if cur and (i in starts or len(cur) >= (2 if TH() else 3) or (TH() and tw(" ".join(w[j]["text"] for j in cur) + t_, size) > 860)):
            groups.append(cur); cur = []
        cur.append(i)
        if not TH() and t_[-1] in ".?!,:":
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    for g_, grp in enumerate(groups):
        t0 = W(grp[0]) - 0.05
        t1 = (W(groups[g_ + 1][0]) - 0.05) if g_ + 1 < len(groups) else c - 0.1
        words = [(i, w[i]["text"] if TH() else w[i]["text"].upper()) for i in grp]
        f, fw = fam("".join(t for _, t in words))
        fs = size
        while tw(" ".join(t for _, t in words), fs, 0.01) * (1.08 if f == "Kanit" else 1) > 940: fs -= 2
        ids = []
        spans = []
        for i, t_ in words:
            wid = s.uid("cw"); ids.append((wid, i))
            spans.append(f'<tspan id="{wid}" fill="#ffffff">{t_}</tspan>')
        gid = s.raw(f'<text id="@ID@" x="540" y="{y}" text-anchor="middle" font-family="{f}" font-weight="{fw}" font-size="{fs}" '
                    f'style="opacity:0;paint-order:stroke;stroke:{NAVY};stroke-width:12px;stroke-linejoin:round" xml:space="preserve">' + " ".join(spans) + "</text>", "cg")
        d = min(0.12, max(0.04, (t1 - t0) * 0.5))
        tl(f'tl.fromTo("#{gid}", {{opacity: 0, scale: 0.9, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: {d:.3f}, ease: "power2.out", immediateRender: false}}, {t0:.3f});')
        tl(f'tl.set("#{gid}", {{opacity: 0}}, {max(t1, t0 + d + 0.01):.3f});')
        for k, (wid, i) in enumerate(ids):
            tl(f'tl.set("#{wid}", {{attr: {{fill: "{YEL}"}}}}, {W(i):.3f});')
            if k + 1 < len(ids):
                tl(f'tl.set("#{wid}", {{attr: {{fill: "#ffffff"}}}}, {W(ids[k + 1][1]):.3f});')


def chrome(topic_en, topic_th):
    """paper background + topic tag + handle pill, for the whole video up to the outro"""
    s = S(0, K("order") - 0.05, first=True)
    T[:] = [ln for ln in T if f'"#{s.id}", {{scale: 1}}' not in ln]
    if not TIKTOK:
        s.add('<image id="@ID@" href="assets/pics/paper.png" x="0" y="0" width="1080" height="1920" preserveAspectRatio="xMidYMid slice"/>', "pp")
    tagbox(s, 60, 150, L(topic_en, topic_th), NAVY, "#ffffff", 30, 1, "start")
    s.add(f'<g id="@ID@"><rect x="640" y="118" width="380" height="64" rx="32" fill="#ffffff" style="filter:drop-shadow(0 3px 6px rgba(0,0,0,0.15))"/>'
          f'<image href="assets/otm_emblem.png" x="652" y="124" width="54" height="52"/>'
          f'<text x="720" y="161" font-family="Montserrat" font-weight="800" font-size="28" fill="{INK}">@fxzuez_28</text></g>', "hp")
    return s


def outro_navy():
    o = K("order") - 0.05
    s = S(o, G["TOTAL"])
    s.add(f'<rect id="@ID@" x="-400" y="-600" width="1880" height="3120" fill="#0d1430"/>', "nv")
    outro(o)


def write_paper():
    """otm.write() with the paper look: no starfield, no vignette, no corner mark, a light page colour"""
    ROOT, TOTAL, COMP = G["ROOT"], G["TOTAL"], G["COMP"]
    scenes_svg = "\n".join(f'<g id="{x.id}" style="opacity:0;visibility:hidden" data-layout-allow-overlap>' + "".join(x.items) + "</g>" for x in S.scenes)
    fonts = "".join(
        f"@font-face {{ font-family: 'Kanit'; font-style: normal; font-weight: {wt}; font-display: block; src: url('assets/fonts/kanit-{sub}-{wt}-normal.woff2') format('woff2'); unicode-range: {rng}; }}\n"
        for wt in (700, 800) for sub, rng in (("thai", "U+0E01-0E5B, U+200C-200D, U+25CC"), ("latin", "U+0000-00FF, U+2000-206F, U+2212")))
    css = fonts + """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #e9e6df; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #e9e6df; font-family: Montserrat, sans-serif; color: #111; }
#stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }
""" + ("""#root { background: #e9e6df url('assets/pics/paper.png') center / cover no-repeat; }
#stage { transform: scale(0.8); transform-origin: 50% 50%; }
""" if TIKTOK else "")
    html = f"""<!doctype html>
<html lang="{G['LANG']}" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-composition-id="{COMP}" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920" data-layout-allow-overlap>
{scenes_svg}
      </svg>
      <audio id="{COMP}-audio" class="clip" src="assets/audio/{G['MIX']}.wav" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      (function () {{
        const tl = gsap.timeline({{ paused: true }});
{chr(10).join("        " + t for t in T)}
        window.__timelines["{COMP}"] = tl;
      }})();
    </script>
  </body>
</html>
"""
    open(f"{ROOT}/index.html", "w").write(html)
    json.dump(sorted(CUES, key=lambda c: c["t"]), open(f"{ROOT}/work/cues.json", "w"), indent=0)
    json.dump(dict(total=TOTAL, lead=otm.LEAD, end_t=G["END_T"], voice_end=G["VOICE_END"] or TOTAL), open(f"{ROOT}/work/timing.json", "w"))
    print(COMP, "total", TOTAL, "scenes", len(S.scenes), "tl lines", len(T), "cues", len(CUES))
