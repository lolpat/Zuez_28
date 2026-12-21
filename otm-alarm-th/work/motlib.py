import math
from otm import *
from pause_caps import capline

TOP_Y = 470
GOLDC = "#f2c75c"
LINE = "rgba(255,255,255,0.85)"
FY = 1150


def FW(key, en, th, n=0):
    sub = L(en, th); i0 = G["marks"][key]
    for i in range(i0, len(G["words"])):
        if sub.lower() in G["words"][i]["text"].lower():
            if n == 0:
                return W(i)
            n -= 1
    raise KeyError((key, sub))


def txt(s, x, y, en, th, size=28, col=WHITE, weight=800, anchor="middle", sp=0.06):
    return s.label(x, y, L(en, th), size, col, 0, weight, sp, anchor)


def big(s, x, y, text, size, col=GOLDC):
    """chunky outlined number / title (the reference's big yellow numerals)"""
    fam = "Kanit" if TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text) else "Montserrat"
    return s.raw(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="800" font-size="{size}" fill="{col}" '
                 f'stroke="#140f04" stroke-width="{size * 0.07:.1f}" paint-order="stroke" style="opacity:0;filter:drop-shadow(0 0 14px {col}66)">{text}</text>', "bg")


def card(s, x, y, w, h, col=LINE, dash="", fill="rgba(255,255,255,0.035)", rx=22):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return s.raw(f'<rect id="@ID@" x="{x - w / 2:.0f}" y="{y - h / 2:.0f}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" '
                 f'stroke-width="2.5" {d} style="opacity:0;filter:drop-shadow(0 0 10px rgba(255,255,255,0.18))"/>', "cd")


def fig(s, x, sc=0.9, col=WHITE, gy=FY, glow=True):
    g = f"filter:drop-shadow(0 0 16px {col}88);" if glow else ""
    return s.raw(f'<g transform="translate({x},{gy}) scale({sc})"><g id="@ID@" style="opacity:0;fill:{col};{g}">'
                 f'<circle cx="0" cy="-158" r="31"/><path d="M -48 0 L -48 -66 Q -48 -116 0 -116 Q 48 -116 48 -66 L 48 0 Z"/></g></g>', "f")


def floor(s, t):
    f = s.raw(f'<path id="@ID@" d="M 120 {FY} L 960 {FY}" stroke="rgba(255,255,255,0.25)" stroke-width="2" stroke-dasharray="10 10" style="opacity:0"/>', "fl")
    s.fade(f, t, 0.4)


def counter_at(s, x, y, steps, size=56, col=WHITE, anchor="middle"):
    i = s.label(x, y, steps[0][1], size, col, 0, 800, 0.02, anchor)
    for t, v in steps[1:]:
        tl(f'tl.set("#{i}", {{textContent: "{v}"}}, {t:.3f});')
    return i


def grid():
    VIDS.append('<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.03) 1px,transparent 1px),'
                'linear-gradient(90deg,rgba(255,255,255,0.03) 1px,transparent 1px);background-size:60px 60px;background-position:30px 30px"></div>')


def board(s, cx, cy, size):
    c = size / 8; x0, y0 = cx - size / 2, cy - size / 2
    sq = "".join(f'<rect x="{x0 + c * i:.1f}" y="{y0 + c * j:.1f}" width="{c:.1f}" height="{c:.1f}" fill="{GOLDC if (i + j) % 2 else "#14161b"}" '
                 f'fill-opacity="{0.28 if (i + j) % 2 else 0.9}"/>' for i in range(8) for j in range(8))
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 18px rgba(242,199,92,0.25))">{sq}'
                 f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" fill="none" stroke="{GOLDC}" stroke-width="4"/></g>', "bd")


def pawn(s, x, y, h=44, col=WHITE):
    k = h / 44
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px {col}aa)"><circle cx="{x}" cy="{y - 26 * k:.1f}" r="{9 * k:.1f}" fill="{col}"/>'
                 f'<path d="M {x - 8 * k:.1f} {y - 17 * k:.1f} L {x + 8 * k:.1f} {y - 17 * k:.1f} L {x + 12 * k:.1f} {y + 8 * k:.1f} L {x - 12 * k:.1f} {y + 8 * k:.1f} Z" fill="{col}"/>'
                 f'<rect x="{x - 17 * k:.1f}" y="{y + 8 * k:.1f}" width="{34 * k:.1f}" height="{9 * k:.1f}" rx="{3 * k:.1f}" fill="{col}"/></g>', "pw")


def star(s, x, y, r=26, col=GOLDC):
    pts = " ".join(f"{x + (r if k % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + k * math.pi / 5):.1f},"
                   f"{y + (r if k % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + k * math.pi / 5):.1f}" for k in range(10))
    return s.raw(f'<polygon id="@ID@" points="{pts}" fill="{col}" style="opacity:0;filter:drop-shadow(0 0 12px {col})"/>', "st")


def chip(s, x, y, w, label, col, fill_op=0.15, dash="", size=30):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - w / 2:.0f}" y="{y - w / 2:.0f}" width="{w}" height="{w}" rx="14" fill="{col}" fill-opacity="{fill_op}" '
                 f'stroke="{col}" stroke-width="3" {d}/><text x="{x}" y="{y + size * 0.36:.0f}" text-anchor="middle" font-family="Montserrat" font-weight="800" '
                 f'font-size="{size}" fill="{col}">{label}</text></g>', "ch")



# ---------------------------------------------------------------- shared extras for the motivation batch
def hdr(s, t, en, th, col=GOLDC, tcol="#1a1208", size=30):
    p = s.pill(540, TOP_Y, L(en, th), col, tcol, size); s.pop(p, t, 0.4, 0.6); return p


def wrong_hdr(s, t, en="WHERE MOST PEOPLE GO WRONG", th="จุดที่คนส่วนใหญ่พลาด"):
    h = txt(s, 540, TOP_Y + 12, en, th, 34, RED); s.fade(h, t); return h


def comment(s, t, en, th, y=1100):
    bub = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 230 {y - 40} h 620 a 26 26 0 0 1 26 26 v 70 a 26 26 0 0 1 -26 26 h -420 l -40 34 v -34 h -160 '
                f'a 26 26 0 0 1 -26 -26 v -70 a 26 26 0 0 1 26 -26 z" fill="{WHITE}"/></g>', "bb")
    s.pop(bub, t, 0.45, 0.5)
    bt = txt(s, 540, y + 34, en, th, 32, "#111", 800); s.fade(bt, t + 0.2)
    return bub, bt


def crowd(s, xs, t, sc=0.6, col="#8a9099", gy=FY, glow=False, dt=0.05):
    ids = []
    for k, x in enumerate(xs):
        f = fig(s, x, sc, col, gy, glow); s.fade(f, t + dt * k, 0.35); ids.append(f)
    return ids


def phone(s, x, y, w=170, h=300, col=LINE):
    return s.raw(f'<g id="@ID@" style="opacity:0;filter:drop-shadow(0 0 10px rgba(255,255,255,0.2))"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="26" '
                 f'fill="rgba(255,255,255,0.04)" stroke="{col}" stroke-width="4"/><rect x="{x - 26}" y="{y - h / 2 + 12}" width="52" height="8" rx="4" fill="{col}"/></g>', "ph")


def note_chip(s, x, y, w, en, th, col=WHITE, size=22, fill="rgba(255,255,255,0.08)"):
    """small notification / label card"""
    i = s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x - w / 2:.0f}" y="{y - 26}" width="{w}" height="52" rx="14" fill="{fill}" stroke="{col}" stroke-width="2.5"/>'
              f'<text x="{x}" y="{y + size * 0.36:.0f}" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="700" font-size="{size}" '
              f'fill="{col}">{L(en, th)}</text></g>', "nc")
    return i


def bubble(s, x, y, w, en, th, col=WHITE, tcol="#111", size=24, tail=1):
    h = 64
    tl_ = f'l {-18 * tail} 24 l {4 * tail} -24' if tail else ''
    i = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M {x - w / 2 + 18} {y - h / 2} h {w - 36} a 18 18 0 0 1 18 18 v {h - 36} a 18 18 0 0 1 -18 18 '
              f'h {-(w / 2 - 30)} {tl_} h {-(w / 2 - 30) + 14 * tail} a 18 18 0 0 1 -18 -18 v {-(h - 36)} a 18 18 0 0 1 18 -18 z" fill="{col}"/>'
              f'<text x="{x}" y="{y + size * 0.36:.0f}" text-anchor="middle" font-family="{"Kanit" if TH() else "Montserrat"}" font-weight="800" font-size="{size}" '
              f'fill="{tcol}">{L(en, th)}</text></g>', "bu")
    return i


def poly(s, pts, col=WHITE, w=4, style=""):
    d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    return s.path(d, col, w, style=style)


def bar(s, x, ybase, w, h, col, op=0.85):
    """vertical bar growing up from ybase (animate with grow())"""
    return s.raw(f'<rect id="@ID@" x="{x - w / 2:.0f}" y="{ybase - h:.0f}" width="{w}" height="{h:.0f}" rx="6" fill="{col}" fill-opacity="{op}" '
                 f'style="opacity:0"/>', "br")


def grow(i, t, d=0.6):
    tl(f'tl.fromTo("#{i}", {{opacity: 1, scaleY: 0, transformOrigin: "50% 100%"}}, {{scaleY: 1, duration: {d}, ease: "power2.out"}}, {t:.3f});')


def move(i, t, x=0, y=0, d=0.5, ease="power2.inOut"):
    tl(f'tl.to("#{i}", {{x: {x}, y: {y}, duration: {d}, ease: "{ease}"}}, {t:.3f});')


def dim(i, t, to=0.25, d=0.4):
    tl(f'tl.to("#{i}", {{opacity: {to}, duration: {d}}}, {t:.3f});')


def spot_cone(s, x, top, gy=FY, wt=40, wb=170, op=0.55):
    """light cone from y=top down to the floor (keep top below anything it would cut through)"""
    gid = s.uid("sg")
    return s.raw(f'<g id="@ID@" style="opacity:0"><defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{op}"/>'
                 f'<stop offset="1" stop-color="#fff" stop-opacity="0.04"/></linearGradient></defs><path d="M {x - wt / 2} {top} L {x + wt / 2} {top} L {x + wb / 2} {gy} L {x - wb / 2} {gy} Z" '
                 f'fill="url(#{gid})"/><ellipse cx="{x}" cy="{gy}" rx="{wb / 2 + 10}" ry="16" fill="#fff" fill-opacity="0.12"/></g>', "sc")


def FWs(key, en, th, off=0.4, n=0):
    """FW, but a missing word only warns and falls back to the mark (+off) instead of crashing"""
    try:
        return FW(key, en, th, n)
    except KeyError:
        import sys
        print(f"  FW miss: {key} {L(en, th)!r} -> mark+{off}", file=sys.stderr)
        return K(key, off)
