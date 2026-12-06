"""OTM story "The other side of the door" (en / th): for the families of traders. An original script (EN Quentin /
TH Patinya), told over eight generated warm storybook stills (assets/f1..f8.jpg, fictional people, not real persons)
with a slow push-in, one big word (EN) or chunk (TH) at a time with keywords in gold (and pain words in red), two chat
bubbles for the two ways to ask, a "talk rules, not results" card, then the Order the Market outro (handles +
educational-only line). Technique learned from a reference story clip; words, pictures and voice are our own.
Voice only, no music. Built on work/otm.py and the caption helpers in work/mind.py."""
from otm import *
import mind

KEY_EN = ("PLAN", "RULES", "SUPPORT", "STEADY", "HAND", "APART", "WATCH", "HIM.")
KEY_TH = ("แผน", "กติกา", "กำลังใจ", "นิ่ง", "แยก", "ตัวเขา")
RED_EN = ("RED", "LOSS", "COLD.", "QUIET.", "SCOREBOARD", "BAD")
RED_TH = ("แดง", "ขาดทุน", "เงียบ", "ติดลบ", "แย่", "กระดานคะแนน")

SHOTS = [("hook", "40% 55%"), ("ask", "55% 45%"), ("turn", "60% 35%"), ("truth", "45% 60%"),
         ("two", "50% 60%"), ("bag", "50% 70%"), ("rules", "50% 60%"), ("end", "40% 45%")]


def stills():
    for k, (key, origin) in enumerate(SHOTS):
        o = 0 if k == 0 else K(key) - 0.15
        c = (K(SHOTS[k + 1][0]) + 0.2) if k + 1 < len(SHOTS) else K("order") - 0.05
        s = S(o, c, first=(k == 0))
        im = s.raw(f'<image id="@ID@" href="assets/f{k + 1}.jpg" x="0" y="0" width="1080" height="1920" preserveAspectRatio="xMidYMid slice"/>', "im")
        tl(f'tl.fromTo("#{im}", {{scale: 1.0, transformOrigin: "{origin}"}}, {{scale: 1.09, duration: {c - o:.3f}, ease: "none", immediateRender: false}}, {o:.3f});')
        gid, vid = s.uid("gd"), s.uid("vg")
        s.raw(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
              f'<stop offset="1" stop-color="#000" stop-opacity="0.85"/></linearGradient>'
              f'<radialGradient id="{vid}" cx="0.5" cy="0.45" r="0.78"><stop offset="0.5" stop-color="#000" stop-opacity="0"/>'
              f'<stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient></defs>'
              f'<rect id="@ID@" x="0" y="0" width="1080" height="1920" fill="url(#{vid})"/>', "vg")
        s.raw(f'<rect id="@ID@" x="0" y="1000" width="1080" height="920" fill="url(#{gid})"/>', "gr")
        if key == "two": bubbles(s)
        if key == "rules": rules_card(s)
        if key == "truth": red_day(s)


def bubble(s, x, y, w, txt, fill, tcol, right):
    fam, fw = mind._font(txt)
    fs = 34 if fam == "Montserrat" else 38
    while tw(txt, fs, 0.01) > w - 60: fs -= 2
    tail = (f'M {x + w - 40} {y + 84} L {x + w - 6} {y + 108} L {x + w - 70} {y + 84} Z' if right
            else f'M {x + 40} {y + 84} L {x + 6} {y + 108} L {x + 70} {y + 84} Z')
    return s.raw(f'<g id="@ID@" style="opacity:0"><rect x="{x}" y="{y}" width="{w}" height="88" rx="44" fill="{fill}"/>'
                 f'<path d="{tail}" fill="{fill}"/><text x="{x + w / 2}" y="{y + 57}" text-anchor="middle" font-family="{fam}" '
                 f'font-weight="{fw}" font-size="{fs}" fill="{tcol}">{txt}</text></g>', "bb")


def bubbles(s):
    """the two ways to ask: 'how much did you make?' (grades the market) vs 'did you stick to your plan?' (grades him)"""
    t1, t2, t3 = K("a1"), K("a2"), K("a3")
    b1 = bubble(s, 70, 560, 700, L("How much did you make?", "วันนี้ได้เท่าไหร่?"), "#e9e4dc", "#222", False); s.fade(b1, t1, 0.35, y=20)
    b2 = bubble(s, 250, 760, 760, L("Did you stick to your plan?", "วันนี้ทำตามแผนไหม?"), GOLD, "#141414", True); s.fade(b2, t2, 0.35, y=20)
    l1 = s.label(100, 700, L("GRADES THE MARKET", "ให้คะแนนตลาด"), 24, RED, 0, 800, 0.08, "start"); s.fade(l1, t3 + 0.1)
    tl(f'tl.to("#{b1}", {{opacity: 0.45, duration: 0.4}}, {t3 + 0.2:.3f});')
    xm = xmark(s, 735, 604, 20, RED, 7); s.draw(xm, t3 + 0.2, 0.3)
    t_h = FWx("a3", "second", "ที่สอง")
    l2 = s.label(980, 900, L("GRADES HIM", "ให้คะแนนตัวเขา"), 24, GREEN, 0, 800, 0.08, "end"); s.fade(l2, t_h + 0.2)
    ck = check(s, 215, 804, 20, GREEN, 7); s.draw(ck, t_h + 0.2, 0.3)


def rules_card(s):
    t0, ts = K("r0"), (K("r1"), K("r2"), K("r3"))
    card = s.raw('<rect id="@ID@" x="70" y="470" width="940" height="520" rx="34" fill="#0d0d0d" fill-opacity="0.78" '
                 'stroke="#ffffff" stroke-opacity="0.18" stroke-width="2" style="opacity:0"/>', "cd"); s.fade(card, t0, 0.4)
    hd = s.label(540, 560, L("TALK RULES, NOT RESULTS", "คุยเรื่องกติกา ไม่ใช่กำไร"), 36, GOLD, 0, 800, 0.08); s.fade(hd, t0 + 0.1, 0.4)
    items = [("WHICH MONEY CAN BE TRADED", "เงินก้อนไหนเอามาเทรดได้"), ("THE MOST HE CAN LOSE A MONTH", "เดือนหนึ่งขาดทุนได้มากสุดเท่าไหร่"),
             ("BILLS MONEY KEPT APART", "เงินค่าใช้จ่ายในบ้าน แยกไว้")]
    fam = "Kanit" if TH() else "Montserrat"
    for k, ((en, th), t) in enumerate(zip(items, ts)):
        y = 680 + 105 * k
        g = (f'<g id="@ID@" style="opacity:0"><circle cx="150" cy="{y - 10}" r="28" fill="{GOLD}"/>'
             f'<text x="150" y="{y + 1}" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="30" fill="#111">{k + 1}</text>'
             f'<text x="200" y="{y + 1}" font-family="{fam}" font-weight="{700 if TH() else 800}" font-size="{34 if TH() else 30}" fill="#ffffff">{L(en, th)}</text></g>')
        i = s.raw(g, "rw"); s.fade(i, t, 0.35, y=14)


def red_day(s):
    t3 = K("t3")
    p = s.pill(540, 620, L("A RED DAY ≠ A BAD DAY", "วันที่แดง ≠ วันที่แย่"), "#1a1a1a", WHITE, 40); s.pop(p, t3 + 0.1, 0.4, 0.5)
    t_b = FWx("t3", "breaking", "ทิ้งแผน")
    p2 = s.pill(540, 730, L("BREAKING THE PLAN IS", "วันที่แย่คือวันที่ทิ้งแผน"), RED, "#ffffff", 32); s.pop(p2, t_b, 0.4, 0.5)


def FWx(key, en, th, span=40):
    sub = (th if TH() else en).lower()
    i0 = G["marks"][key]; ws = G["words"]
    for i in range(i0, min(len(ws), i0 + span)):
        acc = ""
        for j in range(i, min(len(ws), i + 6)):
            acc += ws[j]["text"].strip().lower()
            if sub in acc: return W(j if sub in ws[j]["text"].lower() else i)
    print("FWx fallback", key, sub)
    return K(key)


def word_captions(y=1300):
    """one big word (EN) or phrase chunk (TH) at a time, centred; keywords gold, pain words red"""
    o, c = 0, K("order") - 0.05
    s = S(o, c, first=True)
    T[:] = [ln for ln in T if f'"#{s.id}", {{scale: 1}}' not in ln]
    toks = mind._toks()
    for k, (i, t) in enumerate(toks):
        txt = t.strip(",?!:\"“”").upper() if not TH() else t.strip(".\"“”")
        if not TH(): txt = txt.rstrip(".")
        raw = t.upper()
        fam, fw = mind._font(txt)
        fs = 92 if fam == "Montserrat" else 78
        while tw(txt, fs, 0.02) > 960: fs -= 4
        low = (raw if not TH() else t).lower()
        red = any(kk.lower() in low for kk in (RED_TH if TH() else RED_EN))
        key = any(kk.lower() in low for kk in (KEY_TH if TH() else KEY_EN))
        col = RED if red else (GOLD if key else "#ffffff")
        t0 = W(i); t1 = W(toks[k + 1][0]) if k + 1 < len(toks) else c - 0.1
        wid = s.raw(f'<text id="@ID@" x="540" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="{fw}" font-size="{fs}" letter-spacing="0.02em" '
                    f'fill="{col}" style="opacity:0;paint-order:stroke;stroke:#000;stroke-width:10px;filter:drop-shadow(0 4px 14px rgba(0,0,0,0.8))">{txt}</text>', "ww")
        d = min(0.12, max(0.03, (t1 - t0) * 0.5))
        tl(f'tl.fromTo("#{wid}", {{opacity: 0, scale: 0.86, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: {d:.3f}, ease: "power2.out", immediateRender: false}}, {t0:.3f});')
        tl(f'tl.set("#{wid}", {{opacity: 0}}, {max(t1, t0 + d + 0.01):.3f});')


def build():
    for w in G["words"]:
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    stills(); word_captions()
    outro(K("order") - 0.05)
    write()
