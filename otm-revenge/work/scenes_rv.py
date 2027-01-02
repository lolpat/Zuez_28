"""OTM Scale Method test, version 1 (vertical 9:16, voice-free): "The trade after the loss".
Our own script and code-made drawings; big word-by-word text (technique from a reference clip, nothing copied).
Layout per REELS-LAYOUT.md: tag in the title band, the big word on the upper-third line, drawings below, safe box x 130-975."""
import os, sys, random
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/msnr-deep/work"); sys.path.insert(0, f"{REPO}/otm-fish/work")
from otm import *                  # S, tl, cue, K, L, TH, G, W, WE, out, pulse, outro, colours
from deep import fit

W_, DIM, FAINT = "#ffffff", "#6b7078", "#2a2e33"
FUNC = {"you", "the", "a", "is", "of", "on", "it", "and", "your", "with", "don't", "for", "come", "take"}
KEY = ("LOSE", "LOST", "AFTER", "COST", "REVENGE", "CHOICE", "MORE", "LOSS", "CLOSE", "PLAN", "TOMORROW")
WY = 640


def g(s, inner, p="g"):
    return s.raw(f'<g id="@ID@" style="opacity:0">{inner}</g>', p)


def tag(s):
    i = s.label(540, 310, "OTM  ·  TRADER MINDSET", 30, GOLD, 0, 700, 0.22); s.fade(i, s.o + 0.1, 0.4)


def groups(end_idx):
    ws, marks = G["words"], set(G["marks"].values()); res, cur = [], []
    for k in range(end_idx):
        t = ws[k]["text"]; cur.append(k); bare = t.lower().strip(".,?!:")
        if t[-1:] in ".,?!:" or bare not in FUNC or len(cur) >= 3 or k + 1 in marks:
            res.append(cur); cur = []
    if cur: res.append(cur)
    return res


def words_layer(o, c):
    s = S(o, c, first=True)
    ws = G["words"]; gs = groups(G["marks"]["order"])
    for n, idx in enumerate(gs):
        shown = " ".join(ws[k]["text"] for k in idx).upper()
        size = fit(shown, 150, 820)
        key = any(x in shown for x in KEY)
        i = s.raw(f'<text id="@ID@" x="540" y="{WY}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="{size}" '
                  f'letter-spacing="0.01em" fill="{GOLD if key else W_}" stroke="#000" stroke-width="12" stroke-linejoin="round" '
                  f'paint-order="stroke" style="opacity:0">{shown}</text>', "wd")
        t0 = W(idx[0]) - 0.04
        t1 = (W(gs[n + 1][0]) - 0.04) if n + 1 < len(gs) else min(c - 0.05, WE(idx[-1]) + 0.5)
        t1 = min(t1, WE(idx[-1]) + 0.9)
        tl(f'tl.fromTo("#{i}", {{opacity: 0, scale: 1.2, transformOrigin: "50% 35%"}}, {{opacity: 1, scale: 1, duration: 0.14, ease: "power3.out", immediateRender: false}}, {t0:.3f});')
        tl(f'tl.set("#{i}", {{opacity: 0}}, {t1:.3f});')


def candle(x, yo, yc, w=90, col=RED):
    top, bot = min(yo, yc), max(yo, yc)
    return (f'<path d="M {x} {top - 40} L {x} {bot + 40}" stroke="{col}" stroke-width="5"/>'
            f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{bot - top}" fill="{col}" stroke="{col}" stroke-width="4"/>')


def hook(o, c):
    s = S(o, c); tag(s)
    c1 = g(s, candle(400, 800, 900), "c1"); s.pop(c1, o + 0.15, 0.35, 0.5)
    l1 = s.pill(400, 1010, "TRADE 1", FAINT, "#d6d9de", 26, 0, False); s.fade(l1, o + 0.3, 0.3)
    t2 = K("hook2")
    c2 = g(s, candle(690, 780, 1160, 120), "c2"); s.pop(c2, t2 + 0.2, 0.4, 0.4)
    l2 = s.pill(690, 1270, "THE ONE AFTER", RED, "#fff", 26, 0, False); s.pop(l2, t2 + 0.5, 0.35, 0.5)
    cue(t2 + 0.2, "whoosh-short_1", -28)


def price(o, c):
    s = S(o, c); tag(s)
    tr = g(s, f'<rect x="190" y="880" width="700" height="60" rx="30" fill="{FAINT}"/>', "tr"); s.fade(tr, o + 0.05, 0.3)
    b1 = s.raw(f'<rect id="@ID@" x="190" y="880" width="700" height="60" rx="30" fill="{DIM}" style="opacity:0"/>', "b1")
    tl(f'tl.fromTo("#{b1}", {{opacity: 1, scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: 0.15, duration: 0.5, ease: "power2.out", immediateRender: false}}, {o + 0.3:.3f});')
    a = s.label(190, 850, "A PLANNED LOSS", 28, LBL, 0, 800, 0.12, "start"); s.fade(a, o + 0.3, 0.4)
    tR = K("rev")
    hb = s.path("M 190 1120 L 290 1120 L 330 1040 L 380 1200 L 430 1000 L 490 1240 L 550 1060 L 610 1180 L 660 1120 L 890 1120", RED, 6)
    tl(f'tl.set("#{hb}", {{opacity: 1}}, {tR:.3f});'); s.draw(hb, tR, 0.9, "none")
    tM = K("more")
    b2 = s.raw(f'<rect id="@ID@" x="190" y="1290" width="700" height="60" rx="30" fill="{RED}" style="opacity:0"/>', "b2")
    tl(f'tl.fromTo("#{b2}", {{opacity: 1, scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: 0.85, duration: 0.9, ease: "power2.out", immediateRender: false}}, {tM + 0.1:.3f});')
    b = s.label(190, 1260, "THE REVENGE TRADE", 28, RED, 0, 800, 0.12, "start"); s.fade(b, tM + 0.1, 0.4)
    cue(tM + 0.1, "swell_1", -28)


def reset(o, c):
    s = S(o, c); tag(s)
    sc = g(s, f'<rect x="240" y="820" width="600" height="380" rx="26" fill="#0b0b0b" stroke="{W_}" stroke-width="6"/>'
              + "".join(candle(320 + 75 * k, 1010 + (k % 3) * 20 - k * 8, 1060 - k * 6, 36, RED if k % 2 else W_).replace("stroke-width=\"5\"", "stroke-width=\"3\"") for k in range(7)), "sc")
    s.fade(sc, o + 0.1, 0.3)
    tC = K("close")
    tl(f'tl.to("#{sc}", {{scaleY: 0.02, opacity: 0, transformOrigin: "50% 50%", duration: 0.45, ease: "power2.in"}}, {tC + 0.15:.3f});')
    cue(tC + 0.15, "whoosh-short_2", -28)
    tT = K("tmr")
    sun = s.path("M 300 1200 A 240 240 0 0 1 780 1200", GOLD, 8); tl(f'tl.set("#{sun}", {{opacity: 1}}, {tT:.3f});'); s.draw(sun, tT, 0.8)
    hz = s.path("M 200 1200 L 880 1200", DIM, 4, drawn=True, style="opacity:0"); s.fade(hz, tT, 0.3)
    pl = s.pill(540, 1100, "YOUR PLAN", GOLD, "#111", 34); s.pop(pl, tT + 0.9, 0.4, 0.5)
    cue(tT + 0.8, "swell_2", -28)


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("cost"))
    price(k("cost"), k("cta"))
    reset(k("cta"), k("order"))
    words_layer(0, k("order"))
    outro(k("order"))
