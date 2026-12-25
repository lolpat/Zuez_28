"""OTM GRID landscape (16:9, 1920x1080) helpers: page writer, subtitles, outro, series tag, counter.
Scenes are drawn straight in 1920x1080 coordinates (no safe-box wrap). TikTok shows "Full screen" for these."""
import re
from geng import *          # S, tl, cue, K, L, TH, G, colours, person, floor, set_text, count_up, xm_svg, FONT, FIG, eng
import otm
from eng import _chunks
from otm import W, WE
from deep import fit

SUB_Y = 1012


def series_w(s):
    i = s.label(90, 70, L(f"BY THE NUMBERS  ·  {SPEC['n']}", f"ตัวเลขไม่โกหก  ·  {SPEC['n']}"), 26, GOLD, 0, 700, 0.2, "start")
    s.fade(i, s.o + 0.1, 0.4)
    return i


def counter_w(s, value, label, t, x=1450, y=430, size=170):
    n = s.label(x, y, value, size, WHITE, 0, 800, 0.0); s.fade(n, t, 0.4)
    l = None
    if label is not None:
        l = s.label(x, y + 66, label, 34, LBL, 0, 700, 0.12); s.fade(l, t + 0.15, 0.4)
    return n, l


def floor_w(s, t, y0=760, y1=930):
    d = ""
    for k in range(8):
        f = k / 7; y = y0 + (y1 - y0) * f * f
        d += f"M 40 {y:.0f} L 1880 {y:.0f} "
    for k in range(-14, 15):
        d += f"M {960 + k * 60} {y0} L {960 + k * 190} {y1} "
    i = s.raw(f'<path id="@ID@" d="{d}" stroke="#2a3038" stroke-width="2" fill="none" style="opacity:0"/>', "fl"); s.fade(i, t, 0.5)
    return i


def subs_w(s, o, c, y=SUB_Y, x=960, maxw=1560):
    """word-synced subtitles (same chunks as the vertical cut), centred at the bottom of the wide frame"""
    ws = G["words"]
    if "CH" not in G: G["CH"] = _chunks()
    chs = G["CH"]
    for n_, idx in enumerate(chs):
        t0 = W(idx[0]) - 0.05
        if not (o <= t0 < c): continue
        t1 = W(chs[n_ + 1][0]) - 0.08 if n_ + 1 < len(chs) else WE(idx[-1]) + 0.4
        t1 = min(t1, c - 0.05, WE(idx[-1]) + 1.2)
        text = " ".join(ws[k]["text"] for k in idx)
        thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
        fam, wt, k_ = ("Kanit", 700, 1.1) if thai else ("Montserrat", 800, 1.0)
        size = fit(text.upper() if not thai else text, 56, maxw)
        spans, sids = "", []
        for j, k in enumerate(idx):
            sid = s.uid("sw"); sids.append((sid, W(k)))
            word = ws[k]["text"] if thai else ws[k]["text"].upper()
            spans += f'<tspan id="{sid}" fill="#ffffff">{word}{"" if j == len(idx) - 1 else " "}</tspan>'
        g = s.raw(f'<text id="@ID@" x="{x}" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="{wt}" font-size="{round(size * k_)}" '
                  f'letter-spacing="{0 if thai else 0.02}em" stroke="#000" stroke-width="10" stroke-linejoin="round" paint-order="stroke" '
                  f'style="opacity:0">{spans}</text>', "sb")
        tl(f'tl.set("#{g}", {{opacity: 1}}, {t0:.3f});')
        tl(f'tl.set("#{g}", {{opacity: 0}}, {t1:.3f});')
        for sid, tw_ in sids:
            tl(f'tl.set("#{sid}", {{attr: {{fill: "{GOLD}"}}}}, {tw_:.3f});')
            tl(f'tl.set("#{sid}", {{attr: {{fill: "#ffffff"}}}}, {tw_ + 0.45:.3f});')


def outro_w(o):
    s = S(o, G["TOTAL"])
    ko, kd, kf = K("order"), K("dont"), K("follow")
    es = s.spot(960, 0, "232,194,106", 50, 260, 520); s.fade(es, ko, 0.6)
    em = s.raw('<image id="@ID@" href="assets/otm_emblem.png" x="830" y="200" width="260" height="252" style="opacity:0;filter:drop-shadow(0 0 26px rgba(232,194,106,0.6))"/>', "i")
    s.pop(em, ko, 0.7, 0.6); cue(ko - 0.2, "swell_1", -20)
    o1 = s.label(960, 560, "ORDER THE MARKET", 40, GOLD, 0, 800, 0.3); s.fade(o1, ko + 0.3, 0.5)
    o2 = s.label(960, 620, L("DON'T LET THE MARKET ORDER YOU", "อย่าให้ตลาดเป็นฝ่ายสั่งคุณ"), 32, WHITE, 0, 700, 0.12); s.fade(o2, kd, 0.4)
    o3 = s.pill(960, 712, "FOLLOW FOR MORE", GOLD, "#111", 32); s.pop(o3, kf, 0.4, 0.6); cue(kf, "click-confirm_1", -16)
    if TH():
        hx, h1, h2, dx = 638, "@otm_rangsong28", "@mindset_th", 410
    else:
        hx, h1, h2, dx = 710, "@fxzuez_28", "@zuez_28", 322
    yy = 790
    soc = s.raw(f'<g id="@ID@" style="opacity:0">'
                f'<rect x="{hx}" y="{yy}" width="36" height="36" rx="10" fill="none" stroke="#fff" stroke-width="3"/>'
                f'<circle cx="{hx + 18}" cy="{yy + 18}" r="8.5" fill="none" stroke="#fff" stroke-width="3"/><circle cx="{hx + 28}" cy="{yy + 8}" r="2.4" fill="#fff"/>'
                f'<text x="{hx + 48}" y="{yy + 29}" font-family="Montserrat" font-weight="700" font-size="30" fill="#fff">{h1}</text>'
                f'<path d="M {hx + dx} {yy - 2} V {yy + 26} A 9 9 0 1 1 {hx + dx - 9} {yy + 17} M {hx + dx} {yy - 2} Q {hx + dx + 4} {yy + 9} {hx + dx + 16} {yy + 10}" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
                f'<text x="{hx + dx + 26}" y="{yy + 29}" font-family="Montserrat" font-weight="700" font-size="30" fill="#fff">{h2}</text></g>', "so")
    disc = s.label(960, 880, "EDUCATIONAL ONLY · NOT FINANCIAL ADVICE", 26, GREY, 0, 600, 0.12)
    s.fade(soc, kd + 0.6, 0.5, y=12); s.fade(disc, kd + 0.9, 0.5)
    tl(f'tl.to("#mark", {{opacity: 0, duration: 0.3}}, {ko - 0.2:.3f});')


def write_wide():
    """otm.write, then turn the page into a 1920x1080 landscape composition"""
    otm.write()
    p = f"{G['ROOT']}/index.html"; h = open(p).read()
    R = [('data-resolution="portrait"', 'data-resolution="landscape"'),
         ('content="width=1080, height=1920"', 'content="width=1920, height=1080"'),
         ("html, body { width: 1080px; height: 1920px;", "html, body { width: 1920px; height: 1080px;"),
         ("#root { position: relative; width: 1080px; height: 1920px;", "#root { position: relative; width: 1920px; height: 1080px;"),
         ("#stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }", "#stage { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; }"),
         ('data-width="1080" data-height="1920"', 'data-width="1920" data-height="1080"'),
         ('viewBox="0 0 1080 1920" width="1080" height="1920"', 'viewBox="0 0 1920 1080" width="1920" height="1080"'),
         ("#mark { position: absolute; left: 495px; top: 1560px; width: 90px;", "#mark { position: absolute; left: 1790px; top: 960px; width: 72px;"),
         ("background: radial-gradient(ellipse at 50% 48%, rgba(40,44,52,0.35) 0%, transparent 55%, rgba(0,0,0,0.6) 100%);",
          "background: radial-gradient(ellipse at 50% 45%, rgba(24,52,40,0.42) 0%, rgba(6,14,10,0.2) 55%, rgba(0,0,0,0.7) 100%);")]
    for a, b in R:
        assert a in h, a; h = h.replace(a, b)
    # spread the dust over the wide frame
    h = re.sub(r'<circle id="d(\d+)" cx="(\d+)" cy="(\d+)"',
               lambda m: f'<circle id="d{m[1]}" cx="{int(m[2]) * 1920 // 1080}" cy="{int(m[3]) * 1080 // 1920 + 200}"', h)
    open(p, "w").write(h)
