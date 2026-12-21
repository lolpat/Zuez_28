"""Shared drawing helpers for the general-mindset shorts (discipline, twominute, compare, ...). Builds on motlib.
Simple line icons in the OTM black-and-gold look; text is fitted to the safe width."""
import math
from motlib import *

MAXW = 900


def _fit(text, size, maxw=MAXW, sp=0.06):
    thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
    w = tw(text, size, 0 if thai else sp) * (1.1 if thai else 1)
    return size if w <= maxw else max(16, int(size * maxw / w))


def ftxt(s, x, y, en, th, size=30, col=WHITE, weight=800, maxw=MAXW, anchor="middle"):
    t = L(en, th)
    return s.label(x, y, t, _fit(t, size, maxw), col, 0, weight, 0.06, anchor)


def fpill(s, x, y, en, th, fill=GOLDC, tcol="#1a1208", size=30, maxw=MAXW - 60, glow=True):
    t = L(en, th)
    return s.pill(x, y, t, fill, tcol, _fit(t, size, maxw), 0, glow)


def hook_title(s, t, en, th, y=TOP_Y, size=40, col=WHITE):
    h = ftxt(s, 540, y, en, th, size, col); s.fade(h, t, 0.4, y=10); return h


def ask(s, t, en, th, y=TOP_Y + 10, size=36):
    q = ftxt(s, 540, y, en, th, size, GOLDC); s.fade(q, t, 0.4); return q


def recolor(i, t, col, d=0.4):
    tl(f'tl.to("#{i}", {{fill: "{col}", duration: {d}}}, {t:.3f});')


def two_figs(s, t, x1=330, x2=750, sc=0.8, c1=WHITE, c2=WHITE):
    a = fig(s, x1, sc, c1); b = fig(s, x2, sc, c2)
    s.fade(a, t, 0.35); s.fade(b, t + 0.1, 0.35)
    return a, b


def strike(s, x, y, w, t, col=RED, wd=6):
    p = s.path(f"M {x - w / 2:.0f} {y:.0f} L {x + w / 2:.0f} {y:.0f}", col, wd); s.draw(p, t, 0.3); return p


def mark_x(s, x, y, t, r=22, col=RED):
    p = xmark(s, x, y, r, col, 7); s.draw(p, t, 0.3); return p


def mark_ok(s, x, y, t, r=22, col=GOLDC):
    p = check(s, x, y, r, col, 7); s.draw(p, t, 0.3); return p


def clock(s, x, y, r, h, m, col=WHITE):
    ah = math.radians((h % 12) * 30 + m * 0.5 - 90); am = math.radians(m * 6 - 90)
    ticks = "".join(f'<line x1="{x + (r - 12) * math.cos(math.radians(k * 30)):.1f}" y1="{y + (r - 12) * math.sin(math.radians(k * 30)):.1f}" '
                    f'x2="{x + (r - 3) * math.cos(math.radians(k * 30)):.1f}" y2="{y + (r - 3) * math.sin(math.radians(k * 30)):.1f}" stroke="{col}" stroke-width="3"/>' for k in range(12))
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 12px {col}66)"><circle cx="{x}" cy="{y}" r="{r}" fill="rgba(255,255,255,0.04)" stroke="{col}" stroke-width="5"/>{ticks}'
                 f'<line x1="{x}" y1="{y}" x2="{x + r * 0.5 * math.cos(ah):.1f}" y2="{y + r * 0.5 * math.sin(ah):.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
                 f'<line x1="{x}" y1="{y}" x2="{x + r * 0.75 * math.cos(am):.1f}" y2="{y + r * 0.75 * math.sin(am):.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
                 f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/></g>', "ck")


def book(s, x, y, w=150, col=WHITE):
    h = w * 0.62
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {col}66)" fill="rgba(255,255,255,0.05)" stroke="{col}" stroke-width="4" stroke-linejoin="round">'
                 f'<path d="M {x} {y - h / 2 + 8} Q {x - w / 4} {y - h / 2 - 6} {x - w / 2} {y - h / 2} L {x - w / 2} {y + h / 2} Q {x - w / 4} {y + h / 2 - 12} {x} {y + h / 2} Z"/>'
                 f'<path d="M {x} {y - h / 2 + 8} Q {x + w / 4} {y - h / 2 - 6} {x + w / 2} {y - h / 2} L {x + w / 2} {y + h / 2} Q {x + w / 4} {y + h / 2 - 12} {x} {y + h / 2} Z"/></g>', "bk")


def grid_cells(s, x, y, cols, rows, cell=60, gap=10, col="rgba(255,255,255,0.55)"):
    """empty calendar cells; returns [(id, cx, cy)] row by row (fade them in yourself or with show_cells)"""
    out_ = []
    x0 = x - (cols * cell + (cols - 1) * gap) / 2 + cell / 2
    y0 = y - (rows * cell + (rows - 1) * gap) / 2 + cell / 2
    for r in range(rows):
        for c in range(cols):
            cx, cy = x0 + c * (cell + gap), y0 + r * (cell + gap)
            i = s.raw(f'<rect id="@ID@" x="{cx - cell / 2:.0f}" y="{cy - cell / 2:.0f}" width="{cell}" height="{cell}" rx="10" fill="rgba(255,255,255,0.04)" '
                      f'stroke="{col}" stroke-width="2" style="opacity:0"/>', "gc")
            out_.append((i, cx, cy))
    return out_


def show_cells(s, cells, t, dt=0.02):
    for k, (i, _, _) in enumerate(cells):
        s.fade(i, t + dt * k, 0.2)


def fill_cells(s, cells, t, dt=0.08, col=GOLDC, cell=60, n=None):
    for k, (_, cx, cy) in enumerate(cells[:n] if n else cells):
        i = s.raw(f'<rect id="@ID@" x="{cx - cell / 2 + 6:.0f}" y="{cy - cell / 2 + 6:.0f}" width="{cell - 12}" height="{cell - 12}" rx="7" fill="{col}" '
                  f'style="opacity:0;filter:drop-shadow(0 0 8px {col})"/>', "fc")
        s.pop(i, t + dt * k, 0.25, 0.3)


def jar(s, x, y, w=120, h=170, col=WHITE):
    return s.raw(f'<g id="@ID@" style="opacity:0" fill="none" stroke="{col}" stroke-width="4"><path d="M {x - w / 2 + 10} {y - h / 2} L {x - w / 2} {y - h / 2 + 24} '
                 f'L {x - w / 2} {y + h / 2 - 14} Q {x - w / 2} {y + h / 2} {x - w / 2 + 14} {y + h / 2} L {x + w / 2 - 14} {y + h / 2} Q {x + w / 2} {y + h / 2} {x + w / 2} {y + h / 2 - 14} '
                 f'L {x + w / 2} {y - h / 2 + 24} L {x + w / 2 - 10} {y - h / 2}"/><line x1="{x - w / 2 + 4}" y1="{y - h / 2}" x2="{x + w / 2 - 4}" y2="{y - h / 2}" stroke-width="6"/></g>', "jr")


def jar_fill(s, x, y, w=120, h=170, frac=0.8, col=GOLDC):
    hh = (h - 30) * frac
    return bar(s, x, y + h / 2 - 6, w - 14, hh, col, 0.75)


def heart(s, x, y, r=40, col=RED):
    return s.raw(f'<path id="@ID@" d="M {x} {y + r} C {x - r * 1.6} {y - r * 0.2} {x - r * 0.9} {y - r * 1.4} {x} {y - r * 0.5} C {x + r * 0.9} {y - r * 1.4} {x + r * 1.6} {y - r * 0.2} {x} {y + r} Z" '
                 f'fill="{col}" style="opacity:0;filter:drop-shadow(0 0 14px {col})"/>', "ht")


def beat(i, t, n=4, sc=1.18, d=0.22):
    tl(f'tl.to("#{i}", {{scale: {sc}, transformOrigin: "50% 50%", duration: {d}, yoyo: true, repeat: {2 * n - 1}, ease: "sine.inOut"}}, {t:.3f});')


def house(s, x, y, w=420, h=300, col=LINE):
    return s.raw(f'<path id="@ID@" d="M {x - w / 2} {y} L {x - w / 2} {y - h * 0.62} L {x} {y - h} L {x + w / 2} {y - h * 0.62} L {x + w / 2} {y}" fill="rgba(255,255,255,0.03)" '
                 f'stroke="{col}" stroke-width="4" stroke-linejoin="round" style="opacity:0"/>', "hs")


def door(s, x, y, w=150, h=280, col=LINE):
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" rx="6" fill="rgba(255,255,255,0.04)" stroke="{col}" stroke-width="4"/>'
                 f'<circle cx="{x + w / 2 - 22}" cy="{y - h / 2}" r="7" fill="{col}"/></g>', "dr")


def bulb(s, x, y, r=30, col=GOLDC):
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 16px {col})"><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
                 f'<rect x="{x - r * 0.45}" y="{y + r * 0.85}" width="{r * 0.9}" height="{r * 0.5}" rx="4" fill="{col}"/></g>', "bl")


def flame(s, x, y, h=90, col=GOLDC):
    w = h * 0.55
    return s.raw(f'<path id="@ID@" d="M {x} {y - h} C {x + w} {y - h * 0.45} {x + w * 0.9} {y} {x} {y} C {x - w * 0.9} {y} {x - w} {y - h * 0.45} {x - w * 0.2} {y - h * 0.62} '
                 f'C {x - w * 0.1} {y - h * 0.35} {x + w * 0.2} {y - h * 0.45} {x} {y - h} Z" fill="{col}" style="opacity:0;filter:drop-shadow(0 0 18px {col})"/>', "fm")


def car(s, x, y, w=220, col=WHITE):
    h = w * 0.32
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {col}88)" fill="none" stroke="{col}" stroke-width="5" stroke-linejoin="round">'
                 f'<path d="M {x - w / 2} {y} L {x - w / 2} {y - h * 0.55} L {x - w * 0.28} {y - h * 0.62} L {x - w * 0.14} {y - h * 1.1} L {x + w * 0.2} {y - h * 1.1} '
                 f'L {x + w * 0.34} {y - h * 0.62} L {x + w / 2} {y - h * 0.5} L {x + w / 2} {y} Z"/>'
                 f'<circle cx="{x - w * 0.28}" cy="{y + 4}" r="{h * 0.3:.0f}" fill="#0b0b0b"/><circle cx="{x + w * 0.28}" cy="{y + 4}" r="{h * 0.3:.0f}" fill="#0b0b0b"/></g>', "car")


def alarm_icon(s, x, y, r=60, col=WHITE):
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 12px {col}88)"><circle cx="{x}" cy="{y}" r="{r}" fill="rgba(255,255,255,0.05)" stroke="{col}" stroke-width="5"/>'
                 f'<circle cx="{x}" cy="{y}" r="{r * 0.35:.0f}" fill="none" stroke="{col}" stroke-width="4"/><circle cx="{x + r * 0.55:.0f}" cy="{y - r * 0.55:.0f}" r="7" fill="{RED}"/></g>', "al")


def waves(s, x, y, t, n=3, col=RED, r0=70, dr=26, rep=2):
    for k in range(n):
        w = s.raw(f'<circle id="@ID@" cx="{x}" cy="{y}" r="{r0 + dr * k}" fill="none" stroke="{col}" stroke-width="4" style="opacity:0"/>', "wv")
        tl(f'tl.fromTo("#{w}", {{opacity: 0.9, scale: 0.85, transformOrigin: "50% 50%"}}, {{opacity: 0, scale: 1.25, duration: 0.9, repeat: {rep}, ease: "power1.out"}}, {t + 0.25 * k:.3f});')


def thought(s, x, y, w, h, en, th, col=WHITE, size=26):
    """thought cloud with text"""
    i = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="rgba(255,255,255,0.06)" stroke="{col}" stroke-width="3"/>'
              f'<circle cx="{x - w * 0.18}" cy="{y + h / 2 + 22}" r="11" fill="none" stroke="{col}" stroke-width="3"/><circle cx="{x - w * 0.24}" cy="{y + h / 2 + 50}" r="7" fill="none" stroke="{col}" stroke-width="3"/></g>', "th")
    tx = ftxt(s, x, y + size * 0.36, en, th, size, col, 800, w - 40)
    return i, tx


def close_scene(o, c, en1, th1, en2, th2, k2="choice", gold_fig=True):
    """the closing beat: line 1 in white over a figure, then the choice line as a gold pill as the figure lights up"""
    s = S(o, c)
    floor(s, o)
    f = fig(s, 540, 0.85); s.fade(f, o, 0.3)
    a = ftxt(s, 540, 560, en1, th1, 40, WHITE); s.fade(a, o + 0.15)
    t2 = K(k2)
    sp = spot_cone(s, 540, 760, wt=50, wb=220, op=0.55); s.fade(sp, t2 - 0.2, 0.5)
    if gold_fig:
        recolor(f, t2, GOLDC)
    b = fpill(s, 540, 670, en2, th2, GOLDC, "#1a1208", 32); s.pop(b, t2 - 0.05, 0.45, 0.6)
    return s


def challenge_scene(o, c, hen, hth, cen, cth, cy=1180):
    s = S(o, c)
    hdr(s, o + 0.15, hen, hth)
    comment(s, K("comment"), cen, cth, cy)
    return s


def tpop(s, pair, t, d=0.4, frm=0.5):
    """pop a thought() cloud and fade its text in"""
    s.pop(pair[0], t, d, frm); s.fade(pair[1], t + 0.1)
