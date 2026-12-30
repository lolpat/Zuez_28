"""OTM 'The market isn't against you' (landscape 16:9, usual dark-gold OTM look).
Our own script and drawings. Technique learned from a reference clip (a talking-head motivational short): one huge word
at a time across the frame, in step with the voice. Here the words sit over simple line drawings; nothing copied."""
import os, sys, random
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, f"{REPO}/otm-streak/work")
from scenes_streakw import *       # S, tl, cue, K, L, TH, g, out, W_, DIM, FAINT, outro_w, colours
from otm import W, WE
from deep import fit

FUNC = {"you", "the", "a", "is", "of", "in", "it", "so", "your", "their", "they", "don't", "for", "or", "how", "then", "why", "does"}
KEY_EN = ("MARKET", "AGAINST", "EXIST", "THOUSANDS", "MILLIONS", "PERSONAL", "SIZE", "BIG", "HURTS", "WRONG", "FIGHT", "HALF", "CALM", "PLAN", "TINY")
KEY_TH = ("ตลาด", "ตัวตน", "นับพัน", "นับล้าน", "ส่วนตัว", "ใหญ่", "เจ็บ", "พลาด", "สู้", "ครึ่ง", "นิ่ง", "แผน", "ขนาดไม้", "เล็ก")
WY = 470                               # baseline of the big word


def tag(s):
    i = s.label(90, 70, L("OTM  ·  TRADING MINDSET", "OTM  ·  ข้อคิดเทรด"), 26, GOLD, 0, 700, 0.2, "start"); s.fade(i, s.o + 0.1, 0.4)


def groups(end_idx):
    ws, marks = G["words"], set(G["marks"].values())
    out_, cur = [], []
    for k in range(end_idx):
        t = ws[k]["text"]; cur.append(k)
        thai = any(0x0E00 <= ord(c) <= 0x0E7F for c in t)
        bare = t.lower().strip(".,?!:")
        nxt = ws[k + 1]["text"].lower() if k + 1 < len(ws) else ""
        end = (thai or t[-1:] in ".,?!:" or bare not in FUNC or len(cur) >= 3 or k + 1 in marks)
        if bare == "stop" and nxt.startswith("loss"): end = False
        if end: out_.append(cur); cur = []
    if cur: out_.append(cur)
    return out_


def words_layer(o, c):
    """the huge word-by-word line, on top of every scene"""
    s = S(o, c, first=True)
    ws = G["words"]; gs = groups(G["marks"]["order"])
    for n, idx in enumerate(gs):
        text = " ".join(ws[k]["text"] for k in idx)
        thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
        shown = text if thai else text.upper()
        size = fit(shown, 210 if thai else 230, 1640)
        key = any(x in shown for x in (KEY_TH if thai else KEY_EN))
        fam, wt, k_ = ("Kanit", 700, 1.1) if thai else ("Montserrat", 800, 1.0)
        i = s.raw(f'<text id="@ID@" x="960" y="{WY}" text-anchor="middle" font-family="{fam}" font-weight="{wt}" font-size="{round(size * k_)}" '
                  f'letter-spacing="{0 if thai else 0.01}em" fill="{GOLD if key else W_}" stroke="#000" stroke-width="16" stroke-linejoin="round" '
                  f'paint-order="stroke" style="opacity:0">{shown}</text>', "wd")
        t0 = W(idx[0]) - 0.04
        t1 = (W(gs[n + 1][0]) - 0.04) if n + 1 < len(gs) else min(c - 0.05, WE(idx[-1]) + 0.5)
        t1 = min(t1, WE(idx[-1]) + 0.9)
        tl(f'tl.fromTo("#{i}", {{opacity: 0, scale: 1.18, transformOrigin: "50% 40%"}}, {{opacity: 1, scale: 1, duration: 0.14, ease: "power3.out", immediateRender: false}}, {t0:.3f});')
        tl(f'tl.set("#{i}", {{opacity: 0}}, {t1:.3f});')


def candles(x0, x1, y0, y1, n, seed, trend):
    """simple line-art candles from (x0, y0) drifting by trend; returns svg"""
    random.seed(seed); w = (x1 - x0) / n; p = y0; out_ = ""
    for k in range(n):
        o_ = p; c_ = p + trend + random.uniform(-40, 40); hi = min(o_, c_) - random.uniform(6, 22); lo = max(o_, c_) + random.uniform(6, 22)
        x = x0 + k * w + w / 2; up = c_ < o_
        col = W_ if up else RED
        out_ += (f'<path d="M {x:.1f} {hi:.1f} L {x:.1f} {lo:.1f}" stroke="{col}" stroke-width="3"/>'
                 f'<rect x="{x - w * 0.32:.1f}" y="{min(o_, c_):.1f}" width="{w * 0.64:.1f}" height="{max(4, abs(c_ - o_)):.1f}" fill="{col if up else "none"}" stroke="{col}" stroke-width="3"/>')
        p = max(y0 - 60, min(y1, c_))
    return out_


def hook(o, c):
    s = S(o, c); tag(s)
    ch = g(s, candles(240, 1680, 600, 980, 18, 7, 20), "ch"); s.fade(ch, o + 0.1, 0.5, y=20)
    cue(o + 0.1, "whoosh-short_1", -30)
    tR = K("reveal")
    tl(f'tl.to("#{ch}", {{opacity: 0.15, duration: 0.4}}, {tR:.3f});')
    dots = "".join(f'<circle cx="{300 + 60 * (k % 23)}" cy="{640 + 52 * (k // 23)}" r="7" fill="{FAINT}"/>' for k in range(23 * 6))
    fd = g(s, dots, "fd"); s.fade(fd, tR + 0.1, 0.5)
    me = g(s, f'<circle cx="1260" cy="796" r="12" fill="{GOLD}"/><circle cx="1260" cy="796" r="30" fill="none" stroke="{GOLD}" stroke-width="3"/>', "me")
    s.pop(me, tR + 0.6, 0.4, 0.3)
    yl = s.label(1260, 760, L("YOU", "คุณ"), 30, GOLD, 0, 800, 0.14); s.fade(yl, tR + 0.8, 0.4)


def proof(o, c):
    s = S(o, c); tag(s)
    random.seed(3)
    crowd = "".join(f'<circle cx="{random.uniform(160, 1760):.0f}" cy="{random.uniform(600, 960):.0f}" r="{random.uniform(4, 8):.1f}" '
                    f'fill="{random.choice((DIM, FAINT, LBL))}"/>' for _ in range(420))
    cr = g(s, crowd, "cr"); s.fade(cr, o + 0.3, 1.2)
    bc = g(s, f'<path d="M 960 560 L 960 980" stroke="{W_}" stroke-width="5"/><rect x="925" y="640" width="70" height="250" fill="#0b0b0b" stroke="{W_}" stroke-width="5"/>', "bc")
    s.fade(bc, o + 0.1, 0.4)
    t2 = K("proof2")
    out(bc, t2 - 0.1, 0.3)
    sl = g(s, f'<circle cx="1320" cy="820" r="9" fill="{GOLD}"/><circle cx="1320" cy="820" r="26" fill="none" stroke="{GOLD}" stroke-width="3"/>', "sl")
    s.pop(sl, t2 + 0.5, 0.4, 0.3)
    sp = s.pill(1320, 760, L("YOUR STOP", "stop ของคุณ"), GOLD, "#111", 28); s.pop(sp, t2 + 0.7, 0.4, 0.5)
    cue(t2 + 0.5, "swell_1", -28)


def pulse_line(x0, x1, y, amp, n, seed):
    random.seed(seed); d = f"M {x0} {y}"; step = (x1 - x0) / n
    for k in range(1, n + 1):
        d += f" L {x0 + k * step:.1f} {y + (random.uniform(-amp, amp) if k % 2 else 0):.1f}"
    return d


def ask(o, c):
    s = S(o, c); tag(s)
    hb = s.path(pulse_line(200, 1720, 800, 130, 46, 5), RED, 6); tl(f'tl.set("#{hb}", {{opacity: 1}}, {o + 0.1:.3f});'); s.draw(hb, o + 0.1, 1.2, "none")
    tA = K("ans")
    tl(f'tl.to("#{hb}", {{opacity: 0, duration: 0.3}}, {tA - 0.1:.3f});')
    tr = g(s, f'<rect x="460" y="700" width="1000" height="70" rx="35" fill="{FAINT}"/>', "tr"); s.fade(tr, tA, 0.3)
    bar = s.raw(f'<rect id="@ID@" x="460" y="700" width="1000" height="70" rx="35" fill="{RED}" style="opacity:0"/>', "br")
    tl(f'tl.fromTo("#{bar}", {{opacity: 1, scaleX: 0.05, transformOrigin: "0% 50%"}}, {{scaleX: 0.95, duration: 0.8, ease: "power2.out", immediateRender: false}}, {tA + 0.2:.3f});')
    zl = s.label(460, 680, L("POSITION SIZE", "ขนาดไม้"), 30, LBL, 0, 800, 0.14, "start"); s.fade(zl, tA + 0.2, 0.4)
    t2 = K("ans2")
    jt = s.path(pulse_line(200, 1720, 880, 60, 60, 9), RED, 4); tl(f'tl.set("#{jt}", {{opacity: 1}}, {t2:.3f});'); s.draw(jt, t2, 1.0, "none")
    tl(f'tl.fromTo("#{bar}", {{x: -8}}, {{x: 8, duration: 0.06, repeat: 13, yoyo: true, ease: "none", immediateRender: false}}, {t2 + 0.1:.3f});')


def wrong(o, c):
    s = S(o, c); tag(s)
    ch = g(s, candles(240, 1100, 700, 960, 14, 11, 4), "ch"); s.fade(ch, o + 0.1, 0.4)
    xm = g(s, f'<path d="M 560 690 L 780 910 M 780 690 L 560 910" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>', "xm")
    p1 = s.pill(670, 640, L("FIGHT THE CHART", "สู้กับกราฟ"), "#2a2e33", "#d6d9de", 30, 0, False)
    t2 = K("w2")
    s.pop(p1, t2 + 0.05, 0.4, 0.5); s.pop(xm, t2 + 0.6, 0.35, 0.4)
    fx = g(s, f'<rect x="1260" y="760" width="420" height="60" rx="30" fill="{FAINT}"/><rect x="1260" y="760" width="210" height="60" rx="30" fill="{GOLD}"/>', "fx")
    s.fade(fx, t2 + 1.3, 0.4)
    p2 = s.pill(1470, 690, L("FIX YOUR SIZE", "แก้ขนาดไม้"), GOLD, "#111", 30); s.pop(p2, t2 + 1.4, 0.4, 0.5)
    cue(t2 + 1.4, "swell_2", -28)


def cta(o, c):
    s = S(o, c); tag(s)
    tr = g(s, f'<rect x="460" y="690" width="1000" height="70" rx="35" fill="{FAINT}"/>', "tr"); s.fade(tr, o + 0.05, 0.3)
    bar = s.raw(f'<rect id="@ID@" x="460" y="690" width="1000" height="70" rx="35" fill="{RED}" style="opacity:0"/>', "br")
    tl(f'tl.set("#{bar}", {{opacity: 1, scaleX: 0.95, transformOrigin: "0% 50%"}}, {o + 0.05:.3f});')
    tl(f'tl.to("#{bar}", {{scaleX: 0.47, fill: "{GOLD}", duration: 0.7, ease: "power2.inOut"}}, {o + 0.5:.3f});')
    hl = s.label(960, 820, "÷ 2", 54, GOLD, 0, 800, 0.04); s.fade(hl, o + 1.0, 0.4)
    cue(o + 0.5, "whoosh-short_2", -28)
    t2 = K("cta2")
    out(hl, t2 - 0.1, 0.2)
    d = "M 200 880 " + " ".join(f"Q {200 + 76 * k + 38} {880 - (18 if k % 2 == 0 else -18)} {200 + 76 * (k + 1)} 880" for k in range(20))
    cl = s.path(d, GOLD, 6); tl(f'tl.set("#{cl}", {{opacity: 1}}, {t2:.3f});'); s.draw(cl, t2, 1.4, "none")
    cue(t2 + 0.3, "swell_1", -28)


def choose(o, c):
    s = S(o, c); tag(s)
    l = s.path("M 960 1000 C 900 900 680 860 600 760", DIM, 7, style="stroke-dasharray:16 14;opacity:0;"); s.fade(l, o + 0.3, 0.5)
    r = s.path("M 960 1000 C 1020 900 1240 860 1320 760", GOLD, 8); tl(f'tl.set("#{r}", {{opacity: 1}}, {o + 0.3:.3f});'); s.draw(r, o + 0.3, 0.8)
    a = s.pill(600, 700, L("FIGHT THE MARKET", "สู้กับตลาด"), "#2a2e33", "#d6d9de", 32, 0, False); s.pop(a, o + 0.5, 0.4, 0.5)
    b = s.pill(1320, 700, L("TRADE YOUR PLAN", "เทรดตามแผน"), GOLD, "#111", 32); s.pop(b, o + 1.0, 0.4, 0.5)
    cue(o + 0.3, "whoosh-short_1", -26)


def build():
    k = lambda m: K(m) - 0.1
    hook(0, k("proof"))
    proof(k("proof"), k("q"))
    ask(k("q"), k("wrong"))
    wrong(k("wrong"), k("cta"))
    cta(k("cta"), k("choose"))
    choose(k("choose"), k("order"))
    words_layer(0, k("order"))
    outro_w(k("order"))
