"""OTM short "Need leaks" (EN otm-pause / TH otm-pause-th): two salespeople, one buyer; the one who needs the sale loses
it, and traders do the same with a chart. The fix the best closers use: slow down, pause and breathe, be ready to walk
away; then a before-you-click checklist, the "where most traders go wrong" beat, and a challenge CTA.
Five painted stills (Higgsfield gpt_image_2_6, our own characters) with slow camera moves made here with GSAP, drawn
overlays and phrase captions; ends on the Order the Market outro. Techniques (the quote-style hook, how you say it
matters more than the words, the deliberate pause, "need leaks", energy of the people around you) were learned from a
Thai talk on premium-client communication the trader shared; script, pictures and voice are our own."""
import json, os
from otm import *

W_, H_ = 1080, 1930            # a still laid over the frame (752x1344 upscaled; 1930 tall so it covers 1920)
XF = 0.45                      # crossfade between stills
CAP_SVG_Y = 1380               # caption baseline in SVG units: about y 1124 on screen (58 %, the subtitle band)
SEC_Y = 1585                   # secondary pills: about y 1310 on screen (68 %)
TOP_Y = 470                    # title sticker: about y 305 on screen (16 %, the title band)
GOLDC = "#f2c75c"
CAP_BREAKS = {}

# (start mark, end mark, still, focus x, focus y (fraction of the still), scale from, scale to, dim)
SHOTS = [("hook", "deal", 1, 0.50, 0.29, 1.00, 1.08, 0.0),
         ("deal", "think", 1, 0.17, 0.29, 1.75, 1.85, 0.0),
         ("think", "what", 1, 0.55, 0.30, 1.75, 1.85, 0.0),
         ("what", "leak", 4, 0.62, 0.30, 1.02, 1.14, 0.0),
         ("leak", "trade", 5, 0.50, 0.12, 1.30, 1.45, 0.0),
         ("trade", "ask", 6, 0.55, 0.30, 1.00, 1.14, 0.0),
         ("ask", "slow", 8, 0.32, 0.22, 1.06, 1.18, 0.0),
         ("slow", "walk", 1, 0.17, 0.29, 1.80, 2.00, 0.25),
         ("walk", "same", 1, 0.40, 0.30, 1.30, 1.04, 0.0),
         ("same", "wrong", 6, 0.55, 0.30, 1.16, 1.06, 0.62),
         ("wrong", "energy", 6, 0.72, 0.50, 1.55, 1.65, 0.66),
         ("energy", "challenge", 5, 0.50, 0.12, 1.30, 1.40, 0.0),
         ("challenge", "order", 1, 0.50, 0.29, 1.12, 1.00, 0.30)]


def FW(key, en, th, n=0):
    """time of the first script token at/after mark `key` that contains `en` (or `th` in Thai); n = which match"""
    sub = L(en, th); i0 = G["marks"][key]
    for i in range(i0, len(G["words"])):
        if sub.lower() in G["words"][i]["text"].lower():
            if n == 0:
                return W(i)
            n -= 1
    raise KeyError((key, sub))


def place(fx, fy, s):
    """x, y offsets (px) that put a still's focus point near x 540 / y 576 (the upper-third line) at scale s,
    clamped so the still always covers the frame"""
    cx, cy = W_ / 2, H_ / 2
    x = 540 - cx - s * (fx * W_ - cx)
    y = 576 - cy - s * (fy * H_ - cy)
    mx, my = (s - 1) * W_ / 2, (s - 1) * H_ / 2
    return round(max(-mx, min(mx, x)), 1), round(max(-my, min(my, y)), 1)


def stills():
    t_end = K("order") + 0.4
    for k, (a, b, img, fx, fy, s0, s1, dim) in enumerate(SHOTS):
        t0 = 0.0 if k == 0 else K(a) - XF / 2
        t1 = K(b) + XF / 2 if k < len(SHOTS) - 1 else t_end
        i = f"bg{k + 1}"
        x0, y0 = place(fx, fy, s0); x1, y1 = place(fx, fy, s1)
        VIDS.append(f'<div id="{i}" class="bgs" style="opacity:0"><img src="assets/img/k{img}.jpg" alt="" />'
                    f'<div class="dim" style="opacity:{dim}"></div></div>')
        tl(f'tl.fromTo("#{i} img", {{scale: {s0}, x: {x0}, y: {y0}}}, {{scale: {s1}, x: {x1}, y: {y1}, duration: {t1 - t0:.3f}, ease: "sine.inOut", immediateRender: true}}, {t0:.3f});')
        if k == 0:
            tl(f'tl.set("#{i}", {{opacity: 1}}, 0);')
        else:
            tl(f'tl.fromTo("#{i}", {{opacity: 0}}, {{opacity: 1, duration: {XF}, ease: "none", immediateRender: false}}, {t0:.3f});')
        if k < len(SHOTS) - 1:
            tl(f'tl.set("#{i}", {{opacity: 0}}, {t1 + XF:.3f});')
    tl(f'tl.to("#bg{len(SHOTS)}", {{opacity: 0, duration: 0.6, ease: "power1.in"}}, {t_end - 0.5:.3f});')
    tl('tl.set("#dust", {opacity: 0}, 0);')
    tl(f'tl.to("#dust", {{opacity: 1, duration: 0.6}}, {K("order"):.3f});')


def chunks():
    """phrase captions from the aligned script tokens (as in otm-cheetah)"""
    ws, mk = G["words"], G["marks"]
    end_i = mk["order"]
    beat_start = set(mk.values())
    phrases, cur = [], []
    for i in range(end_i):
        w = ws[i]["text"].strip()
        if not w:
            continue
        if w == "ๆ" and cur:
            cur[-1] = (cur[-1][0], cur[-1][1] + " ๆ")
            continue
        if i in beat_start and cur:
            phrases.append(cur); cur = []
        cur.append((i, w))
        if w[-1] in ".?!,:" and len(" ".join(x[1] for x in cur)) > 8:
            phrases.append(cur); cur = []
    if cur:
        phrases.append(cur)

    def width(toks):
        return tw(" ".join(x[1] for x in toks), 52, 0.02)

    def split(toks):
        if len(toks) < 2 or width(toks) <= 900:
            return [toks]
        k = min(range(1, len(toks)), key=lambda k: max(width(toks[:k]), width(toks[k:])))
        return split(toks[:k]) + split(toks[k:])

    out_ = []
    for ph in phrases:
        for piece in split(ph):
            text = " ".join(x[1] for x in piece)
            out_.append((W(piece[0][0]), text, piece[-1][0] + 1))
    return out_


def capline(s):
    cs = chunks()
    gold_from = K("challenge") - 0.01
    for k, (t, text, _) in enumerate(cs):
        t_end = cs[k + 1][0] if k + 1 < len(cs) else K("order") - 0.1
        thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
        fam, size, weight, sp = ("Kanit", 58, 700, 0) if thai else ("Montserrat", 52, 800, 0.02)
        col = GOLDC if t >= gold_from else "#ffffff"
        i = s.add(f'<text id="@ID@" x="540" y="{CAP_SVG_Y}" text-anchor="middle" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
                  f'letter-spacing="{sp}em" fill="{col}" stroke="#1a1208" stroke-width="10" stroke-linejoin="round" paint-order="stroke" '
                  f'style="opacity:0;filter:drop-shadow(0 4px 10px rgba(0,0,0,0.55))">{text}</text>', "cp")
        s.fade(i, t - 0.05, 0.25, y=8)
        tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.15}}, {t_end - 0.16:.3f});')


def chip(s, y, text, fill, tcol, t, size=30):
    p = s.pill(540, y, text, fill, tcol, size, 0, False); s.pop(p, t, 0.35, 0.6)
    return p


def breath(s, cx, cy, t, n=1, r0=70, r1=150):
    """a soft ring that breathes in and out (2 s per breath) around a small dot"""
    g = s.raw(f'<g id="@ID@" style="opacity:0"><circle cx="{cx}" cy="{cy}" r="{r1 + 26}" fill="rgba(10,14,20,0.45)"/>'
              f'<circle cx="{cx}" cy="{cy}" r="10" fill="{GOLDC}"/></g>', "br")
    ring_ = s.raw(f'<circle id="@ID@" cx="{cx}" cy="{cy}" r="{r1}" fill="rgba(242,199,92,0.12)" stroke="{GOLDC}" stroke-width="5" '
                  f'style="opacity:0;filter:drop-shadow(0 0 14px rgba(242,199,92,0.6))"/>', "rg")
    s.fade(g, t - 0.3, 0.3)
    tl(f'tl.set("#{ring_}", {{opacity: 1, scale: {r0 / r1:.3f}, transformOrigin: "50% 50%"}}, {t:.3f});')
    for k in range(n):
        tl(f'tl.to("#{ring_}", {{scale: 1, duration: 1.0, ease: "sine.inOut"}}, {t + 2 * k:.3f});')
        tl(f'tl.to("#{ring_}", {{scale: {r0 / r1:.3f}, duration: 1.0, ease: "sine.inOut"}}, {t + 2 * k + 1:.3f});')
    return g, ring_


def overlays():
    # hook sticker in the title band
    s = S(0, K("what") + 0.6)
    st = s.pill(540, TOP_Y, L("SAME WORDS. DIFFERENT RESULT 🤔", "พูดเหมือนกัน แต่ผลต่างกัน 🤔"), "rgba(12,14,18,0.78)", WHITE, 32, 0, False)
    s.pop(st, 0.15, 0.4, 0.7)
    chip(s, SEC_Y, L("SIGNED ✓", "เซ็นแล้ว ✓"), GREEN, "#06140d", K("deal") + 0.35)
    p2 = chip(s, SEC_Y + 95, L("“LET ME THINK ABOUT IT…”", "“ขอคิดดูก่อนนะ…”"), "#2a0e12", RED, K("think") + 0.45)

    # the buyer felt the need; need leaks
    s = S(K("what") - 0.1, K("trade") - 0.1)
    fn = chip(s, SEC_Y, L("THE BUYER FELT THE NEED", "ลูกค้ารู้สึกถึงความอยาก"), GOLDC, "#1a1208", FW("felt", "sale", "เกินไป") - 0.2)
    out(fn, K("leak") - 0.3, 0.25)
    lk = K("leak")
    for k, (en, th, wen, wth) in enumerate((("TALKS FASTER", "พูดเร็วขึ้น", "faster", "เร็วขึ้น"), ("PUSHES", "เร่งปิด", "push", "เร่งปิด"),
                                            ("NEVER PAUSES", "ไม่หยุดหายใจ", "breathe", "หายใจ"))):
        chip(s, SEC_Y - 60 + 82 * k, en if not TH() else th, "#2a0e12", RED, FW("leak", wen, wth) - 0.15, 28)

    # traders do the same: three needy moves
    s = S(K("trade") - 0.1, K("ask") - 0.1)
    for k, (en, th, wen, wth) in enumerate((("ENTERS BEFORE THE CLOSE", "เข้าก่อนแท่งเทียนปิด", "jump", "กระโดด"),
                                            ("MOVES THE STOP", "ขยับ STOP LOSS", "move", "ขยับ"),
                                            ("DOUBLES THE SIZE", "เบิ้ล LOT", "double", "เบิ้ล"))):
        chip(s, SEC_Y - 60 + 82 * k, en if not TH() else th, "#2a0e12", RED, FW("need", wen, wth) - 0.1, 28)

    # the market doesn't care; your account does
    s = S(K("ask") - 0.1, K("slow") - 0.1)
    chip(s, SEC_Y - 20, L("THE MARKET DOESN'T CARE", "ตลาดไม่สนใจ"), "rgba(12,14,18,0.8)", LBL, FW("ask", "care", "สนใจ") - 0.3)
    chip(s, SEC_Y + 70, L("YOUR ACCOUNT DOES", "แต่พอร์ตคุณสนใจ"), RED, WHITE, K("account") - 0.05, 32)

    # the best closers: slow down, pause and breathe, ready to walk away
    s = S(K("slow") - 0.1, K("same") - 0.1)
    chip(s, TOP_Y, L("SLOW DOWN", "พูดช้าลง"), GOLDC, "#1a1208", K("slow") + 0.6, 32)
    tp = FW("pause", "breathe", "หายใจ") - 0.2
    g, rg = breath(s, 540, 1585, tp, 2, 55, 115)
    bl = s.label(540, 1585 + 175, L("PAUSE · BREATHE · 2 SEC", "หยุด · หายใจ · 2 วินาที"), 30, WHITE, 0, 800, 0.12)
    s.fade(bl, tp, 0.4)
    for i in (g, rg, bl):
        out(i, K("walk") - 0.3, 0.3)
    chip(s, SEC_Y, L("READY TO WALK AWAY", "พร้อมเดินออกมาเสมอ"), GOLDC, "#1a1208", K("walk") + 0.3, 32)

    # before you click: the checklist
    s = S(K("same") - 0.1, K("wrong") - 0.1)
    hd = s.label(540, 600, L("BEFORE YOU CLICK", "ก่อนกดคลิก"), 46, WHITE, 0, 800, 0.08); s.pop(hd, K("same") + 0.2, 0.4, 0.6)
    card = s.raw('<rect id="@ID@" x="150" y="660" width="780" height="500" rx="28" fill="rgba(12,14,18,0.72)" stroke="rgba(242,199,92,0.55)" stroke-width="2.5" style="opacity:0"/>', "cd")
    s.fade(card, K("same") + 0.1, 0.4)
    rows_ = (("WAIT FOR THE CLOSE", "รอแท่งเทียนปิด", "close", "ปิด"), ("TWO SLOW BREATHS", "หายใจช้า ๆ 2 ครั้ง", "breaths", "หายใจ"),
             ("READ YOUR CHECKLIST", "อ่าน CHECKLIST", "checklist", "checklist"), ("NO TRADE IS FINE", "ไม่มีเทรดก็โอเค", "fine", "ไม่มีเทรด"))
    for k, (en, th, wen, wth) in enumerate(rows_):
        y = 760 + 112 * k
        bx = s.raw(f'<rect id="@ID@" x="205" y="{y - 26}" width="52" height="52" rx="10" fill="none" stroke="{LBL}" stroke-width="3.5" style="opacity:0"/>', "bx")
        s.fade(bx, K("same") + 0.3 + 0.1 * k, 0.3)
        tx = s.label(290, y + 13, L(en, th), 36, WHITE, 0, 800, 0.04, "start"); s.fade(tx, K("same") + 0.35 + 0.1 * k, 0.3)
        ck = check(s, 231, y, 20, GREEN, 7); s.draw(ck, FW("same", wen, wth) - 0.05, 0.35)

    # where most traders go wrong: the entry vs the behaviour
    s = S(K("wrong") - 0.1, K("energy") - 0.1)
    hd = s.label(540, 600, L("WHERE MOST TRADERS GO WRONG", "จุดที่เทรดเดอร์ส่วนใหญ่พลาด"), 40, RED, 0, 800, 0.06); s.pop(hd, K("wrong") + 0.1, 0.4, 0.6)
    t_e, t_b, t_r = FW("wrong", "entry", "entry"), FW("wrong", "behaviour", "พฤติกรรม"), FW("wrong", "result", "ผลลัพธ์")
    l1 = s.label(170, 735, L("THE ENTRY", "จุด ENTRY"), 32, LBL, 0, 800, 0.08, "start"); s.fade(l1, t_e - 0.3, 0.3)
    b1 = s.raw('<rect id="@ID@" x="170" y="760" width="190" height="56" rx="12" fill="#7d838c"/>', "b");
    tl(f'tl.fromTo("#{b1}", {{scaleX: 0, transformOrigin: "0% 50%"}}, {{scaleX: 1, duration: 0.5, ease: "power2.out"}}, {t_e - 0.2:.3f});')
    l2 = s.label(170, 905, L("SIZE · STOP · PATIENCE", "LOT · STOP LOSS · ความอดทน"), 32, GOLDC, 0, 800, 0.08, "start"); s.fade(l2, t_b, 0.3)
    b2 = s.raw(f'<rect id="@ID@" x="170" y="930" width="740" height="56" rx="12" fill="{GOLDC}" style="filter:drop-shadow(0 0 14px rgba(242,199,92,0.5))"/>', "b")
    tl(f'tl.fromTo("#{b2}", {{scaleX: 0, transformOrigin: "0% 50%"}}, {{scaleX: 1, duration: 0.9, ease: "power2.out"}}, {FW("wrong", "size", "lot"):.3f});')
    rp = s.pill(540, 1110, L("THIS DECIDES THE RESULT", "สิ่งนี้ตัดสินผลลัพธ์"), GOLDC, "#1a1208", 30); s.pop(rp, t_r - 0.3, 0.4, 0.6)

    # energy: your feed; the challenge
    s = S(K("energy") - 0.1, K("challenge") - 0.1)
    chip(s, SEC_Y, L("YOUR FEED = YOUR ENERGY", "ฟีดของคุณ = พลังงานของคุณ"), GOLDC, "#1a1208", FW("energy", "follow", "ติดตาม") - 0.2, 32)
    s = S(K("challenge") - 0.1, K("order") - 0.05)
    chip(s, TOP_Y, L("NEXT SETUP: 2 BREATHS, THEN CLICK", "SETUP ถัดไป: หายใจ 2 ครั้ง ค่อยคลิก"), GOLDC, "#1a1208", K("challenge") + 0.2, 30)
    tc = FW("challenge", "comments", "คอมเมนต์") - 0.3
    g, rg = breath(s, 540, 1585, K("challenge") + 0.6, 2, 55, 115)
    out(g, tc - 0.35, 0.3); out(rg, tc - 0.35, 0.3)
    bub = s.raw(f'<g id="@ID@" style="opacity:0"><path d="M 420 1555 h 240 a 26 26 0 0 1 26 26 v 70 a 26 26 0 0 1 -26 26 h -150 l -40 34 v -34 h -50 '
                f'a 26 26 0 0 1 -26 -26 v -70 a 26 26 0 0 1 26 -26 z" fill="{WHITE}"/>'
                f'<circle cx="490" cy="1616" r="9" fill="#111"/><circle cx="540" cy="1616" r="9" fill="#111"/><circle cx="590" cy="1616" r="9" fill="#111"/></g>', "bb")
    s.pop(bub, tc, 0.45, 0.5)


def build():
    stills()
    capline(S(0, K("order") - 0.05, first=True))
    overlays()
    outro(K("order") - 0.05)
