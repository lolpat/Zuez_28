"""OTM trial-reel engine (landscape 16:9, the "quiet hour" look: one chapter title per beat, a line-art prop, word-synced
subtitles, dark-gold OTM style, outro with handles). One clip = one text file in otm-trial/clips/ (see README.md).
Each beat is a line:  [mark] CHAPTER TITLE | prop[:LABEL] | spoken text   ; the last beat's mark must be "order"."""
import os, sys, math, re
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-quiethour/work")
from scenes_quiet import *          # S, tl, cue, K, G, L, g?, out, W_, DIM, FAINT, GOLD, RED, subs_w, outro_w, chapter, seated, stander, party, defs, wide_chunks, star_svg
sys.path.insert(0, f"{REPO}/otm-notagainst/work")
from scenes_na import candles, pulse_line

GREENL = "#4fd18b"


def parse(path):
    meta, beats = {}, []
    for ln in open(path, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#"): continue
        m = re.match(r"\[([a-z0-9]+)\]\s*(.*)", ln)
        if m:
            parts = [p.strip() for p in m.group(2).split("|")]
            assert len(parts) == 3, ln
            prop, _, label = parts[1].partition(":")
            beats.append(dict(mark=m.group(1), title=parts[0], prop=prop.strip(), label=label.strip(), text=parts[2]))
        elif ":" in ln:
            k, _, v = ln.partition(":"); meta[k.strip()] = v.strip()
    assert beats and beats[-1]["mark"] == "order", "last beat must be [order]"
    return meta, beats


OUTRO = "[order] Order the market. [dont] Don't let the market order you. [follow] Follow for more."


def script_txt(beats):   # the outro line is always the standard one (outro_w needs order/dont/follow)
    return "\n".join(f"[{b['mark']}] {b['text']}" for b in beats[:-1]) + "\n" + OUTRO + "\n"


def voice_prompt(beats):
    return " ".join(b["text"] for b in beats[:-1]) + " Order the market. Don't let the market order you. Follow for more."


# ---------- props: each draws in the middle band (y 300-880) and animates from t ----------
def _on(s, i, t, y=16): s.fade(i, t, 0.4, y=y)


def _label(s, text, t, x=960, y=880, gold=True):
    if not text: return
    p = s.pill(x, y, text, GOLD if gold else "#2a2e33", "#111" if gold else "#d6d9de", 36, 0, gold); s.pop(p, t, 0.4, 0.5)
    cue(t, "pop_1", -30)


def p_spot(s, t, c, lab):
    sv = (f'<path d="M 900 330 L 1020 330 L 1110 840 L 810 840 Z" fill="rgba(232,194,106,0.16)"/>'
          f'<ellipse cx="960" cy="842" rx="170" ry="22" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="8 8"/>'
          + stander(960, 830, 1.9, W_) + star_svg(820, 470, 16) + star_svg(1110, 430, 20) + star_svg(1090, 600, 12) + star_svg(800, 650, 11))
    _on(s, g(s, sv, "sp"), t); _label(s, lab, t + 0.5, 1240, 520, False)


def p_desk(s, t, c, lab):
    _on(s, g(s, seated(760, 860, 1.35, W_), "dk"), t); _label(s, lab, t + 0.5, 1330, 420)


def p_phone(s, t, c, lab):
    sv = stander(900, 840, 2.0, W_) + (f'<rect x="950" y="560" width="62" height="110" rx="12" fill="#0b0b0b" stroke="{GOLD}" stroke-width="5"/>'
                                      f'<rect x="958" y="572" width="46" height="84" rx="6" fill="rgba(232,194,106,0.35)"/>')
    _on(s, g(s, sv, "ph"), t); _label(s, lab, t + 0.5, 1300, 470, False)


def p_candles(s, t, c, lab):
    def cdl(x, yo, yc, w):
        return (f'<path d="M {x} {yo - 40} L {x} {yc + 40}" stroke="{RED}" stroke-width="5"/>'
                f'<rect x="{x - w / 2}" y="{yo}" width="{w}" height="{yc - yo}" fill="{RED}"/>')
    a = g(s, cdl(760, 420, 540, 80), "c1"); s.pop(a, t, 0.35, 0.5)
    b = g(s, cdl(1160, 360, 800, 130), "c2"); s.pop(b, t + max(0.6, (c - t) * 0.45), 0.4, 0.4)
    _label(s, lab, t + max(0.9, (c - t) * 0.5), 1160, 880, False)


def _line(s, pts, col, t, d=1.0, w=8):
    p = s.path("M " + " L ".join(f"{x} {y}" for x, y in pts), col, w); tl(f'tl.set("#{p}", {{opacity: 1}}, {t:.3f});'); s.draw(p, t, d)
    return p


def p_chartup(s, t, c, lab):
    ax = s.path("M 460 840 L 1460 840 M 460 840 L 460 340", DIM, 4, drawn=True, style="opacity:0"); s.fade(ax, t, 0.3)
    _line(s, [(480, 800), (620, 770), (740, 790), (880, 700), (1000, 720), (1140, 580), (1260, 600), (1420, 380)], GOLD, t + 0.2, 1.4)
    _label(s, lab, t + 1.2, 1300, 330)


def p_chartdown(s, t, c, lab):
    ax = s.path("M 460 840 L 1460 840 M 460 840 L 460 340", DIM, 4, drawn=True, style="opacity:0"); s.fade(ax, t, 0.3)
    _line(s, [(480, 400), (620, 440), (740, 420), (880, 560), (1000, 530), (1140, 690), (1260, 660), (1420, 800)], RED, t + 0.2, 1.4)
    _label(s, lab, t + 1.2, 1300, 330, False)


def p_bars(s, t, c, lab):
    a, b = (lab.split("/") + ["", ""])[:2] if lab else ("THE PLAN", "THE EMOTION")
    for y, col, frac, txt, tt in ((440, DIM, 0.16, a, t), (700, RED, 0.9, b, t + max(0.6, (c - t) * 0.4))):
        s.fade(s.raw(f'<rect id="@ID@" x="460" y="{y}" width="1000" height="64" rx="32" fill="{FAINT}" style="opacity:0"/>', "tr"), t, 0.3)
        bar = s.raw(f'<rect id="@ID@" x="460" y="{y}" width="1000" height="64" rx="32" fill="{col}" style="opacity:0"/>', "br")
        tl(f'tl.fromTo("#{bar}", {{opacity: 1, scaleX: 0.02, transformOrigin: "0% 50%"}}, {{scaleX: {frac}, duration: 0.8, ease: "power2.out", immediateRender: false}}, {tt:.3f});')
        s.fade(s.label(460, y - 26, txt, 30, col if col != DIM else "#c9c9c9", 0, 800, 0.12, "start"), tt, 0.4)


def p_pulse(s, t, c, lab):
    hb = s.path(pulse_line(300, 1620, 600, 130, 40, 5), RED, 6); tl(f'tl.set("#{hb}", {{opacity: 1}}, {t:.3f});'); s.draw(hb, t, 1.1, "none")
    _label(s, lab, t + 0.8, 960, 820, False)


def p_fork(s, t, c, lab):
    a, b = (lab.split("/") + ["", ""])[:2] if lab else ("EASY NOW", "BETTER LATER")
    l = s.path("M 960 880 C 900 780 640 720 560 560", DIM, 7, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, t, 0.5)
    r = s.path("M 960 880 C 1020 780 1280 720 1360 560", GOLD, 8); tl(f'tl.set("#{r}", {{opacity: 1}}, {t:.3f});'); s.draw(r, t, 0.8)
    _label(s, a, t + 0.4, 560, 500, False); _label(s, b, t + 0.8, 1360, 500)


def p_sun(s, t, c, lab):
    hz = s.path("M 360 820 L 1560 820", DIM, 4, drawn=True, style="opacity:0"); s.fade(hz, t, 0.3)
    sun = s.path("M 700 820 A 260 260 0 0 1 1220 820", GOLD, 8); tl(f'tl.set("#{sun}", {{opacity: 1}}, {t + 0.1:.3f});'); s.draw(sun, t + 0.1, 0.8)
    _on(s, g(s, stander(960, 818, 1.2, W_), "st"), t + 0.3); _label(s, lab, t + 0.9, 960, 470)


def p_crowd(s, t, c, lab):
    _on(s, g(s, party(700, 800, 1.1), "pa"), t)
    _on(s, g(s, stander(1320, 800, 1.6, GOLD) + star_svg(1420, 470, 20), "me"), t + 0.5); _label(s, lab, t + 0.8, 1320, 880)


def p_clock(s, t, c, lab):
    s.fade(g(s, f'<circle cx="960" cy="590" r="230" fill="none" stroke="{W_}" stroke-width="8"/>'
               + "".join(f'<path d="M {960 + 200 * math.sin(k * math.pi / 6):.1f} {590 - 200 * math.cos(k * math.pi / 6):.1f} L {960 + 222 * math.sin(k * math.pi / 6):.1f} {590 - 222 * math.cos(k * math.pi / 6):.1f}" stroke="{DIM}" stroke-width="6"/>' for k in range(12)), "ck"), t, 0.4)
    h = s.raw(f'<path id="@ID@" d="M 960 590 L 960 410" stroke="{GOLD}" stroke-width="10" stroke-linecap="round" style="opacity:0"/>', "hd")
    tl(f'tl.set("#{h}", {{opacity: 1}}, {t:.3f});')
    tl(f'tl.fromTo("#{h}", {{rotation: 0}}, {{rotation: 330, svgOrigin: "960 590", duration: {max(1.0, c - t - 0.2):.2f}, ease: "none", immediateRender: false}}, {t:.3f});')
    _label(s, lab, t + 0.6, 1360, 380, False)


def p_stairs(s, t, c, lab):
    st = "M 460 860 " + " ".join(f"L {460 + 170 * k} {860 - 90 * k} L {630 + 170 * k} {860 - 90 * k}" for k in range(6))
    p = s.path(st, DIM, 6); tl(f'tl.set("#{p}", {{opacity: 1}}, {t:.3f});'); s.draw(p, t, 0.6)
    f = g(s, stander(545, 858, 1.0, GOLD), "fg"); s.fade(f, t + 0.3, 0.3)
    tl(f'tl.to("#{f}", {{x: 850, y: -450, duration: {max(1.0, c - t - 0.8):.2f}, ease: "steps(5)"}}, {t + 0.6:.3f});')
    _label(s, lab, t + 0.8, 1380, 330)


def p_checklist(s, t, c, lab):
    items = lab.split("/") if lab else ["ONE PLAN", "ONE RISK", "ONE RULE"]
    for k, txt in enumerate(items[:4]):
        y = 420 + k * 130; tt = t + 0.3 + k * max(0.4, (c - t - 0.6) / max(1, len(items)))
        s.fade(s.raw(f'<rect id="@ID@" x="620" y="{y - 40}" width="70" height="70" rx="12" fill="none" stroke="{W_}" stroke-width="5" style="opacity:0"/>', "bx"), t, 0.3)
        s.fade(s.label(730, y + 12, txt, 44, W_, 0, 800, 0.08, "start"), t + 0.1 * k, 0.3)
        ck = s.path(f"M {636} {y - 4} L {652} {y + 14} L {676} {y - 22}", GREENL, 8); tl(f'tl.set("#{ck}", {{opacity: 1}}, {tt:.3f});'); s.draw(ck, tt, 0.25)
        cue(tt, "tick-crisp_2", -30)


def p_coins(s, t, c, lab):
    for k in range(6):
        h = 40 + k * k * 18; x = 560 + k * 160; tt = t + 0.2 + k * 0.18
        r = s.raw(f'<rect id="@ID@" x="{x}" y="{840 - h}" width="110" height="{h}" rx="8" fill="{GOLD}" style="opacity:0"/>', "cn")
        tl(f'tl.fromTo("#{r}", {{opacity: 1, scaleY: 0, transformOrigin: "50% 100%"}}, {{scaleY: 1, duration: 0.5, ease: "power2.out", immediateRender: false}}, {tt:.3f});')
    _label(s, lab, t + 1.4, 760, 420)


def p_number(s, t, c, lab):
    txt = lab or "1%"; size = min(300, int(1500 / max(1, len(txt)) * 1.6))
    n = s.label(960, 600 + size * 0.35, txt, size, GOLD, 0, 900, 0.02); s.pop(n, t, 0.45, 0.4); cue(t, "swell_1", -30)


def p_quote(s, t, c, lab):
    fr = s.raw(f'<rect id="@ID@" x="420" y="380" width="1080" height="380" rx="28" fill="none" stroke="{GOLD}" stroke-width="5" style="opacity:0"/>', "fr"); s.fade(fr, t, 0.3)
    words = (lab or "").split(); lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) > 18: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    for k, ln in enumerate(lines[:3]):
        s.fade(s.label(960, 560 - (len(lines) - 1) * 50 + k * 100 + 20, ln, 76, W_, 0, 900, 0.03), t + 0.2 + k * 0.2, 0.35)


def p_xmark(s, t, c, lab):
    s.fade(s.raw(f'<rect id="@ID@" x="660" y="380" width="600" height="400" rx="26" fill="#0b0b0b" stroke="{DIM}" stroke-width="6" style="opacity:0"/>', "xb"), t, 0.3)
    if lab: s.fade(s.label(960, 600, lab, 64, "#c9c9c9", 0, 900, 0.04), t + 0.1, 0.3)
    tx = t + max(0.5, (c - t) * 0.45)
    x = s.path("M 700 420 L 1220 740 M 1220 420 L 700 740", RED, 14); tl(f'tl.set("#{x}", {{opacity: 1}}, {tx:.3f});'); s.draw(x, tx, 0.35)
    cue(tx, "whoosh-short_2", -28)


def p_scale(s, t, c, lab):
    a, b = (lab.split("/") + ["", ""])[:2] if lab else ("YOU", "THEM")
    s.fade(s.path("M 960 860 L 960 420 M 860 860 L 1060 860", W_, 8, drawn=True, style="opacity:0"), t, 0.3)
    beam = g(s, f'<path d="M 660 430 L 1260 430" stroke="{GOLD}" stroke-width="8"/>'
               f'<path d="M 660 430 L 600 600 L 720 600 Z M 1260 430 L 1200 600 L 1320 600 Z" fill="none" stroke="{W_}" stroke-width="5"/>', "bm")
    s.fade(beam, t, 0.3)
    tl(f'tl.to("#{beam}", {{rotation: -12, svgOrigin: "960 430", duration: 0.8, ease: "power2.inOut"}}, {t + max(0.6, (c - t) * 0.4):.3f});')
    _label(s, a, t + 0.3, 660, 700, False); _label(s, b, t + 0.5, 1260, 700)


def p_calendar(s, t, c, lab):
    n = 30
    for k in range(n):
        x = 560 + (k % 10) * 82; y = 420 + (k // 10) * 110; tt = t + 0.15 + k * min(0.06, (c - t - 0.5) / n)
        r = s.raw(f'<rect id="@ID@" x="{x}" y="{y}" width="64" height="80" rx="8" fill="none" stroke="{DIM}" stroke-width="4" style="opacity:0"/>', "dy"); s.fade(r, t, 0.2)
        f = s.raw(f'<rect id="@ID@" x="{x + 6}" y="{y + 6}" width="52" height="68" rx="5" fill="{GOLD}" style="opacity:0"/>', "df"); s.fade(f, tt, 0.12)
    _label(s, lab, t + 1.6, 960, 800)


def p_none(s, t, c, lab):
    if lab: p_quote(s, t, c, lab)


PROPS = {k[2:]: v for k, v in globals().items() if k.startswith("p_")}


def build(beats, tagline):
    G["CH"] = wide_chunks()
    marks = [b["mark"] for b in beats]
    k = lambda m: K(m) - 0.1
    for n_, b in enumerate(beats[:-1]):
        o = 0 if n_ == 0 else k(b["mark"]); c = k(marks[n_ + 1])
        s = S(o, c, first=(n_ == 0)); defs(s); subs_w(s, o, c)
        tg = s.label(90, 70, tagline, 26, GOLD, 0, 700, 0.2, "start"); s.fade(tg, o + 0.1, 0.4)
        chapter(s, b["title"], o + 0.1)
        PROPS.get(b["prop"], p_none)(s, o + 0.25, c, b["label"])
    outro_w(k("order"))
