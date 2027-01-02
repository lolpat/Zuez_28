"""Scale Method v2 (landscape 16:9, owner's choice 2 Jan 2027: "like The quiet hour"): "The trade after the loss".
Same idea and voice take as v1; the quiet-hour look: a one-word chapter title over every beat, line-art figure,
word-synced subtitles, usual dark-gold OTM style. No on-screen AI tag (owner); the Instagram AI label stays on."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-quiethour/work"); sys.path.insert(0, f"{REPO}/otm-notagainst/work")
from scenes_quiet import *          # S, tl, cue, K, L, g, out, W_, DIM, FAINT, subs_w, outro_w, chapter, seated, stander, strike, defs, wide_chunks, colours
from scenes_na import candles, pulse_line


def tag(s):
    i = s.label(90, 70, "OTM  ·  TRADER MINDSET", 26, GOLD, 0, 700, 0.2, "start"); s.fade(i, s.o + 0.1, 0.4)


def big_candle(x, yo, yc, w, col=RED):
    top, bot = min(yo, yc), max(yo, yc)
    return (f'<path d="M {x} {top - 40} L {x} {bot + 40}" stroke="{col}" stroke-width="5"/>'
            f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{bot - top}" fill="{col}"/>')


def hook(o, c):
    s = S(o, c, first=True); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, "ONE LOSS", o + 0.1)
    fg = g(s, seated(430, 880, 1.2, W_), "sd"); s.fade(fg, o + 0.1, 0.4, y=16)
    c1 = g(s, big_candle(1220, 420, 560, 90), "c1"); s.pop(c1, o + 0.3, 0.35, 0.5)
    l1 = s.pill(1220, 680, "TRADE 1", "#2a2e33", "#d6d9de", 30, 0, False); s.fade(l1, o + 0.4, 0.3)
    t2 = K("hook2")
    ch = chapter(s, "THE NEXT ONE", t2, ch)
    c2 = g(s, big_candle(1500, 380, 800, 130), "c2"); s.pop(c2, t2 + 0.15, 0.4, 0.4)
    l2 = s.pill(1500, 900, "THE ONE AFTER", RED, "#fff", 30, 0, False); s.pop(l2, t2 + 0.4, 0.35, 0.5)
    tl(f'tl.to("#{fg}", {{opacity: 0.45, duration: 0.4}}, {t2 + 0.3:.3f});')


def price(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, "THE COST", o + 0.1)
    tr = g(s, f'<rect x="460" y="420" width="1000" height="64" rx="32" fill="{FAINT}"/>', "tr"); s.fade(tr, o + 0.1, 0.3)
    b1 = s.raw(f'<rect id="@ID@" x="460" y="420" width="1000" height="64" rx="32" fill="{DIM}" style="opacity:0"/>', "b1")
    tl(f'tl.fromTo("#{b1}", {{opacity: 1, scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: 0.14, duration: 0.5, ease: "power2.out", immediateRender: false}}, {o + 0.3:.3f});')
    a = s.label(460, 395, "A PLANNED LOSS", 30, LBL, 0, 800, 0.12, "start"); s.fade(a, o + 0.3, 0.4)
    tR = K("rev")
    ch = chapter(s, "REVENGE", tR, ch)
    hb = s.path(pulse_line(300, 1620, 640, 110, 40, 5), RED, 6); tl(f'tl.set("#{hb}", {{opacity: 1}}, {tR + 0.1:.3f});'); s.draw(hb, tR + 0.1, 1.0, "none")
    tM = K("more")
    b2 = s.raw(f'<rect id="@ID@" x="460" y="820" width="1000" height="64" rx="32" fill="{RED}" style="opacity:0"/>', "b2")
    tl(f'tl.fromTo("#{b2}", {{opacity: 1, scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: 0.9, duration: 0.9, ease: "power2.out", immediateRender: false}}, {tM + 0.1:.3f});')
    b = s.label(460, 795, "THE REVENGE TRADE", 30, RED, 0, 800, 0.12, "start"); s.fade(b, tM + 0.1, 0.4)
    cue(tM + 0.1, "swell_1", -28)


def reset(o, c):
    s = S(o, c); defs(s); tag(s); subs_w(s, o, c)
    ch = chapter(s, "WALK AWAY", o + 0.1)
    fg = g(s, seated(470, 880, 1.2, W_), "sd"); s.fade(fg, o + 0.1, 0.4)
    sc = g(s, f'<rect x="1020" y="360" width="640" height="400" rx="26" fill="#0b0b0b" stroke="{W_}" stroke-width="6"/>'
              + candles(1060, 1620, 560, 720, 9, 4, 6), "sc")
    s.fade(sc, o + 0.1, 0.3)
    tC = K("close")
    tl(f'tl.to("#{sc}", {{scaleY: 0.02, opacity: 0, transformOrigin: "50% 50%", duration: 0.45, ease: "power2.in"}}, {tC + 0.2:.3f});')
    cue(tC + 0.2, "whoosh-short_2", -28)
    tT = K("tmr")
    ch = chapter(s, "TOMORROW", tT, ch)
    out(fg, tT, 0.3)
    hz = s.path("M 360 820 L 1560 820", DIM, 4, drawn=True, style="opacity:0"); s.fade(hz, tT, 0.3)
    sun = s.path("M 700 820 A 260 260 0 0 1 1220 820", GOLD, 8); tl(f'tl.set("#{sun}", {{opacity: 1}}, {tT + 0.1:.3f});'); s.draw(sun, tT + 0.1, 0.8)
    st = g(s, stander(960, 818, 1.2, W_), "st"); s.fade(st, tT + 0.3, 0.4, y=14)
    pl = s.pill(960, 470, "YOUR PLAN", GOLD, "#111", 36); s.pop(pl, tT + 0.9, 0.4, 0.5)
    cue(tT + 0.8, "swell_2", -28)


def build():
    G["CH"] = wide_chunks()
    k = lambda m: K(m) - 0.1
    hook(0, k("cost"))
    price(k("cost"), k("cta"))
    reset(k("cta"), k("order"))
    outro_w(k("order"))
