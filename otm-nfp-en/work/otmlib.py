"""Shared helpers for the OTM Thai news reels (black theme). A project's gen.py imports this, calls init(), builds its
scenes with S(...), then calls outro() and write(). Scenes key off token indices of work/words.json (the script's tokens
aligned to the voice by work/align.py). Writes ../index.html, work/cues.json and work/timing.json. No end card: the outro
holds, then the whole frame fades out."""
import json, os, random

LEAD = 0.3
GOLD, RED, GREEN, WHITE, GREY, LBL, BLUE = "#e8c26a", "#ff4d5e", "#3ddc97", "#ffffff", "#7d838c", "#c9ced6", "#5aa9ff"
PX, PW = 60, 960
ROOT = words = None
END_T = TOTAL = 0.0
rnd = random.Random(11)
T, CUES = [], []


def init(gen_file):
    global ROOT, words, END_T, TOTAL
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(gen_file)))
    words = json.load(open(f"{ROOT}/work/words.json"))
    END_T = round(words[-1]["end"] + LEAD + 0.6, 2)
    TOTAL = round(END_T + 1.0, 2)


def K(i, d=0.0): return round(words[i]["start"] + LEAD + d, 3)
def KE(i, d=0.0): return round(words[i]["end"] + LEAD + d, 3)
def tl(s): T.append(s)
def cue(t, snd, gain): CUES.append(dict(t=round(t, 3), snd=snd, gain=gain))


def rrect(x, y, w, h, r):
    return (f"M {x + r} {y} H {x + w - r} Q {x + w} {y} {x + w} {y + r} V {y + h - r} Q {x + w} {y + h} {x + w - r} {y + h} "
            f"H {x + r} Q {x} {y + h} {x} {y + h - r} V {y + r} Q {x} {y} {x + r} {y} Z")


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class S:
    """One scene: an SVG group plus its tweens."""
    n = 0
    scenes = []

    def __init__(self, o, c, first=False):
        S.n += 1
        self.id, self.o, self.c, self.items = f"sc{S.n}", o, c, []
        S.scenes.append(self)
        if first:
            tl(f'tl.set("#{self.id}", {{opacity: 1, visibility: "visible"}}, 0);')
        else:
            tl(f'tl.set("#{self.id}", {{visibility: "visible"}}, {o:.3f});')
            tl(f'tl.fromTo("#{self.id}", {{opacity: 0}}, {{opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false}}, {o:.3f});')
        if c < TOTAL:
            tl(f'tl.to("#{self.id}", {{opacity: 0, duration: 0.25, ease: "power2.in"}}, {c - 0.25:.3f});')
            tl(f'tl.set("#{self.id}", {{opacity: 0, visibility: "hidden"}}, {c:.3f});')

    def uid(self, p):
        S.n += 1
        return f"{p}{S.n}"

    def add(self, s, p="e"):
        i = self.uid(p)
        self.items.append(s.replace("@ID@", i))
        return i

    def label(self, x, y, text, size, col, op, weight, sp, anchor, fam="Montserrat"):
        return self.add(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
                        f'letter-spacing="{sp}em" fill="{col}" style="opacity:{op}">{esc(text)}</text>', "t")

    def path(self, d, col=WHITE, w=4, fill="none", drawn=False, style=""):
        st = ("" if drawn else "stroke-dasharray:1 1.2;stroke-dashoffset:1.1;") + style
        dash = ('' if drawn else 'pathLength="1" ') + (f'style="{st}"' if st else "")
        return self.add(f'<path id="@ID@" d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {dash}/>', "p")

    def raw(self, s, p="r"):
        return self.add(s, p)

    def draw(self, i, t, d=0.6, ease="power2.inOut"):
        tl(f'tl.fromTo("#{i}", {{strokeDashoffset: 1.1}}, {{strokeDashoffset: 0, duration: {d:.3f}, ease: "{ease}", immediateRender: false}}, {t:.3f});')

    def fade(self, i, t, d=0.35, y=0):
        a = f", y: {y}" if y else ""; b = ", y: 0" if y else ""
        tl(f'tl.fromTo("#{i}", {{opacity: 0{a}}}, {{opacity: 1{b}, duration: {d:.3f}, ease: "power2.out", immediateRender: false}}, {t:.3f});')

    def pop(self, i, t, d=0.4, frm=0.5, origin="50% 50%"):
        tl(f'tl.set("#{i}", {{opacity: 0}}, {self.o:.3f});')
        tl(f'tl.fromTo("#{i}", {{opacity: 0, scale: {frm}, transformOrigin: "{origin}"}}, {{opacity: 1, scale: 1, duration: {d:.3f}, ease: "back.out(1.8)", immediateRender: false}}, {t:.3f});')

    def tx(self, x, y, text, size=40, col=WHITE, op=0, weight=700, anchor="middle"):
        """English text in Montserrat."""
        return self.label(x, y, text, size, col, op, 700 if weight >= 700 else 600, 0, anchor, "Montserrat")

    def num(self, x, y, text, size, col, op=0, anchor="middle"):
        return self.label(x, y, text, size, col, op, 800, 0.02, anchor)

    def photo(self, href, x, y, w, h, credit, t0, t1, tag=None, focus="50% 50%"):
        """A news photo in a rounded frame, slow push-in, credit line."""
        cid = self.uid("cp"); gid = self.uid("pg"); img = self.uid("im")
        self.items.append(
            f'<defs><clipPath id="{cid}"><path d="{rrect(x, y, w, h, 28)}"/></clipPath>'
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="0.75"/></linearGradient></defs>'
            f'<g clip-path="url(#{cid})"><image id="{img}" href="{href}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})"/></g>'
            f'<path d="{rrect(x, y, w, h, 28)}" fill="none" stroke="#ffffff30" stroke-width="2"/>'
            f'<text x="{x + 24}" y="{y + h - 22}" font-family="Montserrat" font-weight="600" font-size="22" fill="#ffffffb0">{esc(credit)}</text>')
        tl(f'tl.fromTo("#{img}", {{scale: 1.0}}, {{scale: 1.12, transformOrigin: "{focus}", duration: {t1 - t0:.3f}, ease: "none", immediateRender: false}}, {t0:.3f});')
        if tag:
            w2 = 40 + len(tag) * 22
            tg = self.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(x + 24, y + 24, w2, 58, 12)}" fill="{RED}"/>'
                          f'<circle cx="{x + 50}" cy="{y + 53}" r="8" fill="#fff"/>'
                          f'<text x="{x + 68}" y="{y + 66}" font-family="Montserrat" font-weight="700" font-size="34" fill="#fff">{tag}</text></g>', "tg")
            self.pop(tg, t0 + 0.15, 0.35, 0.6, "0% 0%"); cue(t0 + 0.15, "pop_1", -18)
            tl(f'tl.to("#{tg} circle", {{opacity: 0.2, duration: 0.45, yoyo: true, repeat: {int((t1 - t0) / 0.9)}, ease: "sine.inOut"}}, {t0 + 0.5:.3f});')
        return img

    def card(self, x, y, w, h, col, fill="#10151c", glow=False):
        g = f";filter:drop-shadow(0 0 16px {col}66)" if glow else ""
        return self.raw(f'<g id="@ID@" style="opacity:0{g}"><path d="{rrect(x, y, w, h, 18)}" fill="{fill}"/>'
                        f'<rect x="{x}" y="{y + 10}" width="7" height="{h - 20}" rx="3" fill="{col}"/></g>', "cd")

    def box(self, x, y, w, h, col, fill="#10151c", r=22, sw=3, glow=False):
        g = f";filter:drop-shadow(0 0 18px {col}66)" if glow else ""
        return self.raw(f'<g id="@ID@" style="opacity:0{g}"><path d="{rrect(x, y, w, h, r)}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/></g>', "bx")

    def pill(self, cx, y, w, text, col, size=40, fill="#14110a"):
        g = self.raw(f'<g id="@ID@" style="opacity:0"><path d="{rrect(cx - w / 2, y, w, size + 36, (size + 36) / 2)}" fill="{fill}" stroke="{col}" stroke-width="3"/>'
                     f'<text x="{cx}" y="{y + size + 6}" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="{size}" fill="{col}">{esc(text)}</text></g>', "pl")
        return g

    def bullet(self, x, y, w, h, col, label, text, t, size=40, sfx="pop_2"):
        """A card with a numbered/short label on the left and a line of text."""
        c = self.card(x, y, w, h, col); self.pop(c, t, 0.35, 0.85, "0% 50%")
        if label:
            l = self.num(x + 60, y + h / 2 + 16, label, 44, col); self.fade(l, t + 0.05, 0.3)
            tx = x + 110
        else:
            tx = x + 40
        b = self.tx(tx, y + h / 2 + size * 0.36, text, size, WHITE, anchor="start"); self.fade(b, t + 0.08, 0.3)
        if sfx: cue(t, sfx, -20)
        return c


def hide(i, t, d=0.25):
    tl(f'tl.to("#{i}", {{opacity: 0, duration: {d}}}, {t:.3f});')


def arrow(x, y, up, col, s=1.0):
    """Filled arrow centred at x,y."""
    d = (f"M {x} {y - 26 * s} L {x + 22 * s} {y} L {x + 9 * s} {y} L {x + 9 * s} {y + 24 * s} L {x - 9 * s} {y + 24 * s} L {x - 9 * s} {y} L {x - 22 * s} {y} Z" if up else
         f"M {x} {y + 26 * s} L {x + 22 * s} {y} L {x + 9 * s} {y} L {x + 9 * s} {y - 24 * s} L {x - 9 * s} {y - 24 * s} L {x - 9 * s} {y} L {x - 22 * s} {y} Z")
    return f'<path d="{d}" fill="{col}"/>'


def outro(k_ord, k_dont, k_fol):
    """Emblem + ORDER THE MARKET + Thai line + FOLLOW FOR MORE + handles + disclaimer. Returns its start time."""
    K_ORD, K_DONT, K_FOL = K(k_ord), K(k_dont), K(k_fol)
    s = S(K_ORD - 0.1, TOTAL)
    gid = s.uid("gr")
    es = s.raw(f'<g id="@ID@" style="opacity:0"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
               f'<stop offset="0" stop-color="rgb(232,194,106)" stop-opacity="0.26"/><stop offset="1" stop-color="rgb(232,194,106)" stop-opacity="0.04"/></linearGradient></defs>'
               f'<path d="M 500 380 L 580 380 L 770 1240 L 310 1240 Z" fill="url(#{gid})"/></g>', "sp")
    s.fade(es, K_ORD, 0.6)
    em = s.raw('<image id="@ID@" href="assets/otm_emblem.png" x="390" y="900" width="300" height="291" style="opacity:0;filter:drop-shadow(0 0 26px rgba(232,194,106,0.6))"/>', "i")
    s.pop(em, K_ORD, 0.7, 0.6); cue(K_ORD, "bell_A4", -16)
    o1 = s.label(540, 1300, "ORDER THE MARKET", 32, GOLD, 0, 800, 0.3, "middle"); s.fade(o1, K_ORD + 0.2, 0.5)
    o2 = s.label(540, 1362, "DON'T LET THE MARKET ORDER YOU", 28, WHITE, 0, 700, 0.12, "middle"); s.fade(o2, K_DONT, 0.4)
    pw = len("FOLLOW FOR MORE") * 30 * 0.74 + 52
    o3 = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{540 - pw / 2:.0f}" y="1441" width="{pw:.0f}" height="58" rx="29" fill="{GOLD}" '
               f'style="filter:drop-shadow(0 0 12px rgba(255,255,255,0.35))"/><text x="540" y="1481" text-anchor="middle" font-family="Montserrat" '
               f'font-weight="800" font-size="30" letter-spacing="0.06em" fill="#111">FOLLOW FOR MORE</text></g>', "pl")
    s.pop(o3, K_FOL, 0.4, 0.6); cue(K_FOL, "click-confirm_1", -16)
    hx = 290
    soc = s.raw(f'<g id="@ID@" style="opacity:0">'
                f'<rect x="{hx}" y="1548" width="36" height="36" rx="10" fill="none" stroke="#fff" stroke-width="3"/>'
                f'<circle cx="{hx + 18}" cy="1566" r="8.5" fill="none" stroke="#fff" stroke-width="3"/><circle cx="{hx + 28}" cy="1556" r="2.4" fill="#fff"/>'
                f'<text x="{hx + 48}" y="1577" font-family="Montserrat" font-weight="700" font-size="30" fill="#fff">@fxzuez_28</text>'
                f'<path d="M {hx + 322} 1546 V 1574 A 9 9 0 1 1 {hx + 313} 1565 M {hx + 322} 1546 Q {hx + 326} 1557 {hx + 338} 1558" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
                f'<text x="{hx + 348}" y="1577" font-family="Montserrat" font-weight="700" font-size="30" fill="#fff">@zuez_28</text></g>', "so")
    disc = s.label(540, 1650, "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE", 28, GREY, 0, 600, 0.12, "middle")
    s.fade(soc, K_DONT + 0.6, 0.5, y=12)
    s.fade(disc, K_DONT + 0.9, 0.5)
    return K_ORD


def write(comp, mixname, header_sub, date_txt, k_ord_t):
    tl(f'tl.to("#hdr, #mark", {{opacity: 0, duration: 0.3}}, {k_ord_t - 0.3:.3f});')
    tl(f'tl.to("#root", {{opacity: 0, duration: 0.9, ease: "power1.in"}}, {TOTAL - 0.9:.3f});')
    dust = ""
    for k in range(36):
        x, y, r, op = rnd.uniform(0, 1080), rnd.uniform(0, 1920), rnd.uniform(1.2, 3.2), rnd.uniform(0.05, 0.2)
        dust += f'<circle id="d{k}" cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{op:.2f}"/>'
        tl(f'tl.fromTo("#d{k}", {{x: 0, y: 0}}, {{x: {rnd.uniform(-70, 70):.0f}, y: {-rnd.uniform(150, 480):.0f}, duration: {TOTAL}, ease: "none"}}, 0);')
    hdr = (f'<g id="hdr"><rect x="60" y="180" width="6" height="56" rx="3" fill="{GOLD}"/>'
           f'<text x="84" y="206" font-family="Montserrat" font-weight="800" font-size="26" letter-spacing="0.2em" fill="{GOLD}">ORDER THE MARKET</text>'
           f'<text x="84" y="238" font-family="Montserrat" font-weight="600" font-size="26" fill="{LBL}">{esc(header_sub)}</text>'
           f'<text x="1020" y="238" text-anchor="end" font-family="Montserrat" font-weight="600" font-size="26" fill="{GREY}">{esc(date_txt)}</text></g>')
    FONTS = "".join(
        f"@font-face {{ font-family: 'Kanit'; font-style: normal; font-weight: {w}; font-display: block; "
        f"src: url('assets/fonts/kanit-{sub}-{w}-normal.woff2') format('woff2'); unicode-range: {rng}; }}\n"
        for w in (600, 700)
        for sub, rng in (("thai", "U+02D7, U+0303, U+0331, U+0E01-0E5B, U+200C-200D, U+25CC"),
                         ("latin", "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, "
                                   "U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")))
    scenes_svg = "\n".join(f'<g id="{x.id}" style="opacity:0;visibility:hidden" data-layout-allow-overlap>' + "".join(x.items) + "</g>" for x in S.scenes)
    CSS = FONTS + """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: Montserrat, sans-serif; color: #fff; }
#stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
#vig { position: absolute; inset: 0; pointer-events: none; background: radial-gradient(ellipse at 50% 48%, rgba(40,44,52,0.35) 0%, transparent 55%, rgba(0,0,0,0.6) 100%); }
#mark { position: absolute; left: 505px; top: 1580px; width: 70px; opacity: 0.8; filter: drop-shadow(0 0 10px rgba(255,255,255,0.2)); }
"""
    html = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{CSS}</style>
  </head>
  <body>
    <div id="root" data-composition-id="{comp}" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="vig"></div>
      <svg id="stage" viewBox="0 0 1080 1920" width="1080" height="1920" data-layout-allow-overlap>
        <g id="dust">{dust}</g>
        {hdr}
{scenes_svg}
      </svg>
      <img id="mark" src="assets/otm_emblem.png" alt="OTM" />
      <audio id="{comp}-audio" class="clip" src="assets/audio/{mixname}.wav" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      (function () {{
        const tl = gsap.timeline({{ paused: true }});
{chr(10).join("        " + t for t in T)}
        window.__timelines["{comp}"] = tl;
      }})();
    </script>
  </body>
</html>
"""
    open(f"{ROOT}/index.html", "w").write(html)
    json.dump(sorted(CUES, key=lambda c: c["t"]), open(f"{ROOT}/work/cues.json", "w"), indent=0)
    json.dump(dict(total=TOTAL, lead=LEAD, end_t=END_T), open(f"{ROOT}/work/timing.json", "w"))
    print("total", TOTAL, "end", END_T, "scenes", len(S.scenes), "tl lines", len(T), "cues", len(CUES))
