"""OTM GRID helpers on top of the MSNR v2 engine (subtitles, safe-box page, outro, cover): isometric figures,
a big counter at the top, a perspective floor. Design space 1080x1920 (eng.write scales it into the safe box)."""
import os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/msnr-deep/work/v2"); sys.path.insert(1, f"{REPO}/msnr-deep/work")
import eng
from otm import *          # S, tl, cue, K, L, TH, G, colours, out, pulse, outro

FIG = "#8b929c"
SPEC = {}


def T(m, off=0.0): return K(m, off)
def FONT(): return "Kanit" if TH() else "Montserrat"


def series(s):
    return s.label(540, 322, L(f"BY THE NUMBERS  ·  {SPEC['n']}", f"ตัวเลขไม่โกหก  ·  {SPEC['n']}"), 26, GOLD, 1, 700, 0.2)


def person(s, x, y, k, col, t):
    """a simple figure standing at (x, y) (feet), scale k; fill set on the group (recolour with attr fill)"""
    h = f'<circle cx="{x}" cy="{y - 31 * k:.1f}" r="{7.5 * k:.1f}"/>'
    b = (f'<path d="M {x - 10 * k:.1f} {y:.1f} L {x - 10 * k:.1f} {y - 11 * k:.1f} Q {x - 10 * k:.1f} {y - 21 * k:.1f} {x:.1f} {y - 21 * k:.1f} '
         f'Q {x + 10 * k:.1f} {y - 21 * k:.1f} {x + 10 * k:.1f} {y - 11 * k:.1f} L {x + 10 * k:.1f} {y:.1f} Z"/>')
    i = s.raw(f'<g id="@ID@" fill="{col}" style="opacity:0">{h}{b}</g>', "pp")
    tl(f'tl.fromTo("#{i}", {{opacity: 0, y: -10}}, {{opacity: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false}}, {t:.3f});')
    return i


def counter(s, value, label, t, size=150):
    n = s.label(540, 560, value, size, WHITE, 0, 800, 0.0); s.fade(n, t, 0.4)
    l = s.label(540, 612, label, 26, LBL, 0, 700, 0.12) if label is not None else None
    if l: s.fade(l, t + 0.15, 0.4)
    return n, l


def set_text(i, text, t):
    tl(f'tl.set("#{i}", {{textContent: {text!r}}}, {t:.3f});')


def count_up(i, a, b, t, d, suffix=""):
    """discrete steps (seek-safe): one set per value"""
    for k in range(a, b + 1):
        set_text(i, f"{k}{suffix}", t + d * (k - a) / max(1, b - a))


def floor(s, t, y0=1000, y1=1260):
    """a faint perspective grid floor"""
    d = ""
    for k in range(9):
        f = k / 8; y = y0 + (y1 - y0) * f * f
        d += f"M 60 {y:.0f} L 1020 {y:.0f} "
    for k in range(-8, 9):
        d += f"M {540 + k * 40} {y0} L {540 + k * 140} {y1} "
    i = s.raw(f'<path id="@ID@" d="{d}" stroke="#2a3038" stroke-width="2" fill="none" style="opacity:0"/>', "fl"); s.fade(i, t, 0.5)
    return i


def xm_svg(x, y, w, sw):
    return (f'<line x1="{x - w / 2}" y1="{y - 34}" x2="{x + w / 2}" y2="{y + 34}" stroke="{RED}" stroke-width="{sw / 3}" stroke-linecap="round"/>'
            f'<line x1="{x + w / 2}" y1="{y - 34}" x2="{x - w / 2}" y2="{y + 34}" stroke="{RED}" stroke-width="{sw / 3}" stroke-linecap="round"/>')
