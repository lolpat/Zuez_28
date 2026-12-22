"""Landscape (16:9, 1920x1080) scene engine for the OTM money-and-mindset explainers (December 2026 batch).
Look: near-black #070605 with a faint gold dot grid, gold line icons that draw themselves, small gold figures under soft
spotlight beams, counters that count up, slow calm motion. Titles and numbers in Space Grotesk, labels and subtitles in
Inter (Kanit for Thai). Key elements stay left of x = 1690 (the right ~12% is under the TikTok / Instagram buttons);
centred items use CX = 900. One short subtitle line at a time at the bottom. No end card: the video ends on the outro
scene (emblem, ORDER THE MARKET, FOLLOW FOR MORE, handles, disclaimer) and fades out.
work/script.txt carries [key] marks; work/align.py writes work/words.json + work/marks.json; K(key) = when the voice
reaches the mark."""
import json, math, os, random

W_, H_ = 1920, 1080
CX = 900                     # visual centre (the right 12% is kept clear)
SAFE_R = 1690
FLOOR = 760
SUB_Y = 990
LEAD = 0.3
G1, G2, G3 = "#F4DC88", "#CEAC5C", "#B78E4A"
BG = "#070605"
CREAM = "#f3ead2"
DIM = "rgba(206,172,92,0.22)"
GREY = "#8a8170"
WARN = "#e0866a"             # soft warm red for "wrong" marks

T, SCENES = [], []
G = {}
rnd = random.Random(11)


def init(root, lang, comp, mix):
    G.update(ROOT=root, LANG=lang, COMP=comp, MIX=mix)
    G["words"] = json.load(open(f"{root}/work/words.json"))
    G["marks"] = json.load(open(f"{root}/work/marks.json"))
    G["END_T"] = round(G["words"][-1]["end"] + LEAD + 0.6, 2)
    G["TOTAL"] = round(G["END_T"] + 1.2, 2)
    return G["TOTAL"]


def TH(): return G["LANG"] == "th"
def L(en, th): return th if TH() else en
def W(i): return round(G["words"][i]["start"] + LEAD, 3)
def WE(i): return round(G["words"][i]["end"] + LEAD, 3)
def K(key, off=0.0): return round(W(G["marks"][key]) + off, 3)
def tl(s): T.append(s)


def FW(key, en, th, n=0, off=0.4):
    """time of the first token at/after mark `key` containing the word (falls back to the mark + off)"""
    sub = L(en, th).lower(); i0 = G["marks"][key]
    for i in range(i0, len(G["words"])):
        if sub in G["words"][i]["text"].lower():
            if n == 0:
                return W(i)
            n -= 1
    import sys
    print(f"  FW miss: {key} {sub!r}", file=sys.stderr)
    return K(key, off)


def thai(text): return any(0x0E00 <= ord(c) <= 0x0E7F for c in text)


def tw(text, size, sp=0.0, fam="inter"):
    """rough rendered width"""
    w = 0.0
    for ch in text:
        o = ord(ch)
        if 0x0E31 == o or 0x0E34 <= o <= 0x0E3A or 0x0E47 <= o <= 0x0E4E: continue
        if 0x0E00 <= o <= 0x0E7F: w += 0.62
        elif ch == " ": w += 0.28 + sp
        elif ch.isupper() or ch.isdigit() or ch in "$%": w += (0.66 if fam == "inter" else 0.62) + sp
        else: w += 0.52 + sp
    return w * size


class S:
    n = 0

    def __init__(self, o, c, first=False):
        S.n += 1
        self.id, self.o, self.c, self.items = f"sc{S.n}", o, c, []
        SCENES.append(self)
        if first:
            tl(f'tl.set("#{self.id}", {{opacity: 1, visibility: "visible"}}, 0);')
        else:
            tl(f'tl.set("#{self.id}", {{visibility: "visible"}}, {o:.3f});')
            tl(f'tl.fromTo("#{self.id}", {{opacity: 0}}, {{opacity: 1, duration: 0.45, ease: "power2.out", immediateRender: false}}, {o:.3f});')
        tl(f'tl.fromTo("#{self.id}", {{scale: 1}}, {{scale: 1.025, transformOrigin: "47% 55%", duration: {c - o:.3f}, ease: "none", immediateRender: false}}, {o:.3f});')
        tl(f'tl.to("#{self.id}", {{opacity: 0, duration: 0.35, ease: "power2.in"}}, {c - 0.35:.3f});')
        tl(f'tl.set("#{self.id}", {{opacity: 0, visibility: "hidden"}}, {c:.3f});')

    def uid(self, p):
        S.n += 1
        return f"{p}{S.n}"

    def add(self, s, p="e"):
        i = self.uid(p)
        self.items.append(s.replace("@ID@", i))
        return i

    # ---------- motion ----------
    def fade(self, i, t, d=0.6, y=0, to=1):
        a = f", y: {y}" if y else ""; b = ", y: 0" if y else ""
        tl(f'tl.fromTo("#{i}", {{opacity: 0{a}}}, {{opacity: {to}{b}, duration: {d:.3f}, ease: "power2.out", immediateRender: false}}, {t:.3f});')

    def rise(self, i, t, d=0.8):
        self.fade(i, t, d, y=18)

    def draw(self, i, t, d=1.1):
        tl(f'tl.fromTo("#{i}", {{strokeDashoffset: 1.02, opacity: 1}}, {{strokeDashoffset: 0, duration: {d:.3f}, ease: "power2.out", immediateRender: false}}, {t:.3f});')


def out(i, t, d=0.4, to=0):
    tl(f'tl.to("#{i}", {{opacity: {to}, duration: {d}}}, {t:.3f});')


def dim(i, t, to=0.3, d=0.6):
    tl(f'tl.to("#{i}", {{opacity: {to}, duration: {d}}}, {t:.3f});')


# ---------- text ----------
def lab(s, x, y, en, th, size=30, col=G2, anchor="middle", sp=0.2, weight=600):
    """small letter-spaced label (Inter; Kanit for Thai)"""
    text = L(en, th)
    if TH() and thai(text):
        fam, size, sp, weight = "Kanit", round(size * 1.12), 0.02, 600
    else:
        fam = "Inter"
    return s.add(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
                 f'letter-spacing="{sp}em" fill="{col}" style="opacity:0">{text}</text>', "t")


def num(s, x, y, text, size=96, anchor="middle", fill="url(#gold)"):
    """big gold title / number (Space Grotesk; Kanit for Thai words)"""
    fam = "Kanit" if TH() and thai(text) else "Space Grotesk"
    return s.add(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="700" font-size="{size}" '
                 f'fill="{fill}" style="opacity:0;filter:drop-shadow(0 0 18px rgba(244,220,136,0.25))">{text}</text>', "n")


def count(s, x, y, frm, to, t, d=1.6, pre="", suf="", size=96, anchor="middle"):
    """a number that counts up from frm to to (Space Grotesk, gold)"""
    i = num(s, x, y, f"{pre}{frm:,}{suf}", size, anchor)
    s.fade(i, t - 0.1, 0.4)
    tl(f'tl.fromTo({{v: {frm}}}, {{v: {frm}}}, {{v: {to}, duration: {d:.3f}, ease: "power3.out", immediateRender: false, '
       f'onUpdate: function () {{ document.getElementById("{i}").textContent = "{pre}" + Math.round(this.targets()[0].v).toLocaleString("en-US") + "{suf}"; }}}}, {t:.3f});')
    tl(f'tl.call(function () {{ document.getElementById("{i}").textContent = "{pre}{frm:,}{suf}"; }}, null, {max(0.001, t - 0.2):.3f});')
    return i


def header(s, t, en, th, y=150, col=G2):
    i = lab(s, CX, y, en, th, 30, col, sp=0.28)
    s.fade(i, t, 0.6)
    return i


# ---------- shapes ----------
def _dash(): return 'pathLength="1" style="stroke-dasharray:1 1.02;stroke-dashoffset:1.02;opacity:0"'


def line(s, d, w=3, col="url(#goldh)", glow=True):
    f = 'filter="url(#glow)"' if glow else ""
    return s.add(f'<path id="@ID@" d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {f} {_dash()}/>', "p")


def rrect(x, y, w, h, r=14):
    x0, y0 = x - w / 2, y - h / 2
    return (f"M {x0 + r} {y0} H {x0 + w - r} A {r} {r} 0 0 1 {x0 + w} {y0 + r} V {y0 + h - r} A {r} {r} 0 0 1 {x0 + w - r} {y0 + h} "
            f"H {x0 + r} A {r} {r} 0 0 1 {x0} {y0 + h - r} V {y0 + r} A {r} {r} 0 0 1 {x0 + r} {y0} Z")


def box(s, x, y, w, h, t, r=14, col="url(#goldh)", wd=3, d=1.1):
    i = line(s, rrect(x, y, w, h, r), wd, col); s.draw(i, t, d)
    return i


def circ(s, x, y, r, t, col="url(#goldh)", wd=3, d=1.2):
    i = line(s, f"M {x} {y - r} A {r} {r} 0 1 1 {x - 0.01} {y - r}", wd, col); s.draw(i, t, d)
    return i


def floor(s, t, x0=140, x1=1660, y=FLOOR):
    i = s.add(f'<line id="@ID@" x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{DIM}" stroke-width="2" stroke-dasharray="8 10" style="opacity:0"/>', "fl")
    s.fade(i, t, 0.8)
    return i


def person(s, x, t, sc=1.0, y=FLOOR, op=1.0):
    i = s.add(f'<g id="@ID@" style="opacity:0"><g transform="translate({x} {y}) scale({sc})" opacity="{op}"><use href="#person"/></g></g>', "f")
    s.rise(i, t)
    return i


def beam(s, x, t, top=300, y=FLOOR, wt=90, wb=260):
    i = s.add(f'<polygon id="@ID@" points="{x - wt / 2},{top} {x + wt / 2},{top} {x + wb / 2},{y} {x - wb / 2},{y}" fill="url(#beam)" style="opacity:0"/>', "bm")
    s.fade(i, t, 1.4)
    return i


def check(s, x, y, t, r=22, col="url(#goldh)"):
    i = line(s, f"M {x - r} {y} l {r * 0.65} {r * 0.65} l {r * 1.3} {-r * 1.3}", 4, col); s.draw(i, t, 0.5)
    return i


def cross(s, x, y, t, r=20, col=WARN):
    i = line(s, f"M {x - r} {y - r} L {x + r} {y + r} M {x + r} {y - r} L {x - r} {y + r}", 4, col, False); s.draw(i, t, 0.5)
    return i


def strike(s, x, y, w, t, col=WARN):
    i = line(s, f"M {x - w / 2} {y} L {x + w / 2} {y}", 4, col, False); s.draw(i, t, 0.6)
    return i


def arrow(s, x0, y0, x1, y1, t, d=0.8, col="url(#goldh)", bend=0):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - bend
    p = line(s, f"M {x0} {y0} Q {mx} {my} {x1} {y1}", 3, col); s.draw(p, t, d)
    ang = math.atan2(y1 - my, x1 - mx); h = 16
    pts = [(x1, y1), (x1 - h * math.cos(ang - 0.5), y1 - h * math.sin(ang - 0.5)), (x1 - h * math.cos(ang + 0.5), y1 - h * math.sin(ang + 0.5))]
    a = s.add(f'<polygon id="@ID@" points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in pts)}" fill="{G2}" style="opacity:0"/>', "ah")
    s.fade(a, t + d - 0.1, 0.3)
    return p, a


def chip(s, x, y, en, th, t, size=28, col=G2, w=None, fill="rgba(206,172,92,0.08)"):
    """outlined label pill"""
    text = L(en, th)
    ww = w or tw(text, size, 0.12) + 56
    h = size + 30
    fam, fs, sp = ("Kanit", round(size * 1.1), 0.02) if TH() and thai(text) else ("Inter", size, 0.12)
    i = s.add(f'<g id="@ID@" style="opacity:0"><rect x="{x - ww / 2:.0f}" y="{y - h / 2:.0f}" width="{ww:.0f}" height="{h}" rx="{h / 2}" fill="{fill}" '
              f'stroke="{col}" stroke-width="2"/><text x="{x}" y="{y + fs * 0.36:.0f}" text-anchor="middle" font-family="{fam}" font-weight="600" '
              f'font-size="{fs}" letter-spacing="{sp}em" fill="{col}">{text}</text></g>', "ch")
    s.rise(i, t, 0.6)
    return i


def solid(s, x, y, en, th, t, size=30):
    """filled gold pill (the key line of a scene)"""
    text = L(en, th)
    fam, fs, sp = ("Kanit", round(size * 1.1), 0.02) if TH() and thai(text) else ("Inter", size, 0.06)
    ww = tw(text, fs, sp) + 64; h = size + 34
    i = s.add(f'<g id="@ID@" style="opacity:0"><rect x="{x - ww / 2:.0f}" y="{y - h / 2:.0f}" width="{ww:.0f}" height="{h}" rx="{h / 2}" fill="url(#gold)" '
              f'style="filter:drop-shadow(0 0 16px rgba(244,220,136,0.35))"/><text x="{x}" y="{y + fs * 0.36:.0f}" text-anchor="middle" font-family="{fam}" '
              f'font-weight="700" font-size="{fs}" letter-spacing="{sp}em" fill="#1a1406">{text}</text></g>', "sd")
    s.rise(i, t, 0.6)
    return i


def bubble(s, x, y, en, th, t, size=30):
    text = L(en, th)
    fam = "Kanit" if TH() and thai(text) else "Inter"
    fs = round(size * 1.1) if fam == "Kanit" else size
    ww = tw(text, fs, 0.02) + 70; h = size + 40
    x0, y0 = x - ww / 2, y - h / 2
    i = s.add(f'<g id="@ID@" style="opacity:0"><path d="{rrect(x, y, ww, h, 18)} M {x - 30} {y0 + h - 1} l -6 26 l 34 -26 Z" fill="{CREAM}"/>'
              f'<text x="{x}" y="{y + fs * 0.36:.0f}" text-anchor="middle" font-family="{fam}" font-weight="600" font-size="{fs}" fill="#1a1406">{text}</text></g>', "bu")
    s.rise(i, t, 0.6)
    return i


# ---------- subtitles (one short line at a time) ----------
def subtitles(gold_key="close", maxw=1300, size=46):
    if TH():
        maxw = 900
    s = S(0, K("order") - 0.05, first=True)
    ws, mk = G["words"], G["marks"]
    end_i = mk["order"]; starts = set(mk.values())
    phrases, cur = [], []
    for i in range(end_i):
        w = ws[i]["text"].strip()
        if not w:
            continue
        if w == "ๆ" and cur:
            cur[-1] = (cur[-1][0], cur[-1][1] + " ๆ"); continue
        if i in starts and cur:
            phrases.append(cur); cur = []
        cur.append((i, w))
        if w[-1] in ".?!,:" and len(" ".join(x[1] for x in cur)) > 12:
            phrases.append(cur); cur = []
    if cur:
        phrases.append(cur)
    fsz = round(size * 1.1) if TH() else size

    def width(toks): return tw(" ".join(x[1] for x in toks), fsz)

    def split(toks):
        if len(toks) < 2 or width(toks) <= maxw:
            return [toks]
        k = min(range(1, len(toks)), key=lambda k: max(width(toks[:k]), width(toks[k:])))
        return split(toks[:k]) + split(toks[k:])

    items = [(W(p[0][0]), " ".join(x[1] for x in p)) for ph in phrases for p in split(ph)]
    gold_from = K(gold_key) - 0.01
    for k, (t, text) in enumerate(items):
        t_end = items[k + 1][0] if k + 1 < len(items) else K("order") - 0.1
        fam, fw = ("Kanit", 600) if TH() and thai(text) else ("Inter", 500)
        col = G1 if t >= gold_from else CREAM
        i = s.add(f'<text id="@ID@" x="{CX}" y="{SUB_Y}" text-anchor="middle" font-family="{fam}" font-weight="{fw}" font-size="{fsz}" fill="{col}" '
                  f'stroke="{BG}" stroke-width="8" stroke-linejoin="round" paint-order="stroke" style="opacity:0">{text}</text>', "cp")
        tl(f'tl.fromTo("#{i}", {{opacity: 0, y: 6}}, {{opacity: 1, y: 0, duration: 0.25, ease: "power2.out", immediateRender: false}}, {t - 0.05:.3f});')
        tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.15}}, {t_end - 0.16:.3f});')


# ---------- outro (no end card) ----------
def outro():
    o = K("order") - 0.05
    s = S(o, G["TOTAL"] + 0.5)
    ko, kd, kf = K("order"), K("dont"), K("follow")
    floor(s, o, 560, 1240, 560)
    b = beam(s, CX, ko - 0.2, 90, 560, 120, 420)
    em = s.add(f'<image id="@ID@" href="assets/otm_emblem.png" x="{CX - 105}" y="300" width="210" height="204" '
               f'style="opacity:0;filter:drop-shadow(0 0 26px rgba(244,220,136,0.55))"/>', "em")
    tl(f'tl.fromTo("#{em}", {{opacity: 0, scale: 0.7, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.8, ease: "back.out(1.6)", immediateRender: false}}, {ko:.3f});')
    t1 = s.add(f'<text id="@ID@" x="{CX}" y="625" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="52" letter-spacing="0.32em" '
               f'fill="url(#gold)" style="opacity:0">ORDER THE MARKET</text>', "ot")
    s.fade(t1, ko + 0.3, 0.6)
    t2 = lab(s, CX, 682, "Don't let the market give the orders.", "อย่าให้ตลาดเป็นฝ่ายสั่งคุณ", 32, CREAM, sp=0.04, weight=500)
    s.fade(t2, kd, 0.5)
    fb = solid(s, CX, 770, "FOLLOW FOR MORE", "FOLLOW FOR MORE", kf, 30)
    if TH():
        hs = [("ig", "@otm_rangsong28"), ("tt", "@mindset_th")]
    else:
        hs = [("ig", "@fxzuez_28"), ("tt", "@zuez_28")]
    xs = [CX - 230, CX + 150]
    soc = ""
    for (kind, h), x in zip(hs, xs):
        if kind == "ig":
            ic = (f'<rect x="{x - 64}" y="836" width="34" height="34" rx="10" fill="none" stroke="{CREAM}" stroke-width="3"/>'
                  f'<circle cx="{x - 47}" cy="853" r="8" fill="none" stroke="{CREAM}" stroke-width="3"/><circle cx="{x - 37}" cy="844" r="2.3" fill="{CREAM}"/>')
        else:
            ic = (f'<path d="M {x - 44} 838 v 20 a 8 8 0 1 1 -8 -8 M {x - 44} 838 q 2 10 12 11" fill="none" stroke="{CREAM}" stroke-width="3.2" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>')
        soc += ic + f'<text x="{x - 18}" y="864" font-family="Inter" font-weight="600" font-size="30" fill="{CREAM}">{h}</text>'
    so = s.add(f'<g id="@ID@" style="opacity:0">{soc}</g>', "so")
    s.fade(so, kd + 0.6, 0.6, y=10)
    dc = lab(s, CX, 930, "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE", "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE", 26, GREY, sp=0.16, weight=500)
    s.fade(dc, kd + 0.9, 0.6)


_FACES = [("Space Grotesk", 500, "space-grotesk-latin-500"), ("Space Grotesk", 700, "space-grotesk-latin-700"),
          ("Inter", 500, "inter-latin-500"), ("Inter", 600, "inter-latin-600"), ("Inter", 700, "inter-latin-700")]
_TH_FACES = [("Kanit", 600, "kanit-thai-600"), ("Kanit", 700, "kanit-thai-700"), ("Kanit", 800, "kanit-thai-800")]


def _fonts():
    faces = _FACES + (_TH_FACES if TH() else [])
    return "".join(f"@font-face {{ font-family: '{f}'; font-weight: {w}; font-style: normal; font-display: block; "
                   f"src: url('assets/fonts/{n}-normal.woff2') format('woff2'); }}\n" for f, w, n in faces)


def write(cover_html="", cover_css=""):
    ROOT, TOTAL, COMP = G["ROOT"], G["TOTAL"], G["COMP"]
    dust = ""
    for k in range(26):
        x, y, r, op = rnd.uniform(0, W_), rnd.uniform(0, H_), rnd.uniform(1.0, 2.4), rnd.uniform(0.06, 0.2)
        dust += f'<circle id="d{k}" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{G1}" opacity="{op:.2f}"/>'
        tl(f'tl.fromTo("#d{k}", {{x: 0, y: 0}}, {{x: {rnd.uniform(-40, 40):.0f}, y: {-rnd.uniform(60, 200):.0f}, duration: {TOTAL}, ease: "none"}}, 0);')
    tl(f'tl.to("#fadeout", {{opacity: 1, duration: 0.8, ease: "power1.in"}}, {TOTAL - 0.8:.3f});')
    scenes = "\n".join(f'<g id="{x.id}" style="opacity:0;visibility:hidden" data-layout-allow-overlap>' + "".join(x.items) + "</g>" for x in SCENES)
    css = _fonts() + f"""
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W_}px; height: {H_}px; overflow: hidden; background: {BG}; }}
#root {{ position: relative; width: {W_}px; height: {H_}px; overflow: hidden; background: {BG}; font-family: Inter, sans-serif; }}
#glowbg {{ position: absolute; inset: 0; background: radial-gradient(ellipse 58% 55% at 47% 44%, rgba(244,220,136,0.07), transparent 70%),
  radial-gradient(circle at 47% 50%, transparent 58%, rgba(0,0,0,0.85)); }}
#dots {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(206,172,92,0.11) 1px, transparent 1.3px); background-size: 36px 36px; opacity: 0.65; }}
#stage {{ position: absolute; left: 0; top: 0; width: {W_}px; height: {H_}px; }}
#brand {{ position: absolute; right: 236px; top: 42px; font: 700 20px 'Space Grotesk'; letter-spacing: 0.3em; color: rgba(206,172,92,0.6); }}
#fadeout {{ position: absolute; inset: 0; background: #000; opacity: 0; }}
""" + cover_css
    html = f"""<!doctype html>
<html lang="{G['LANG']}" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W_}, height={H_}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-composition-id="{COMP}" data-start="0" data-duration="{TOTAL}" data-width="{W_}" data-height="{H_}">
      <div id="glowbg"></div><div id="dots"></div>
      <svg id="stage" viewBox="0 0 {W_} {H_}" width="{W_}" height="{H_}" data-layout-allow-overlap>
        <defs>
          <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G1}"/><stop offset=".55" stop-color="{G2}"/><stop offset="1" stop-color="{G3}"/></linearGradient>
          <linearGradient id="goldh" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1080"><stop offset="0" stop-color="{G1}"/><stop offset=".6" stop-color="{G2}"/><stop offset="1" stop-color="{G3}"/></linearGradient>
          <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="rgba(244,220,136,0)"/><stop offset=".25" stop-color="rgba(244,220,136,0.09)"/><stop offset="1" stop-color="rgba(244,220,136,0.22)"/></linearGradient>
          <filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
          <g id="person"><circle cx="0" cy="-92" r="21" fill="url(#gold)"/><path d="M-30 -12 Q-30 -62 0 -62 Q30 -62 30 -12 L30 0 L-30 0Z" fill="url(#gold)"/></g>
        </defs>
        <g id="dust">{dust}</g>
{scenes}
      </svg>
      <div id="brand">ORDER THE MARKET</div>
      {cover_html}
      <div id="fadeout"></div>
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
    json.dump(dict(total=TOTAL, lead=LEAD, end_t=G["END_T"], voice_end=TOTAL), open(f"{ROOT}/work/timing.json", "w"))
    print(COMP, "total", TOTAL, "scenes", len(SCENES), "tl lines", len(T))
