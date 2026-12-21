"""OTM general-mindset short "Discipline beats motivation" (EN otm-discipline / TH otm-discipline-th).
Two friends join a gym in January; by March only one still goes, and she hates mornings. She never felt motivated: she
decided once that 7 a.m. is gym time. Motivation is a mood (a line that rises on easy days and drops on the days that
count). A decision made in advance: same time, same place, no debate. Where most go wrong: waiting to feel like it.
Challenge: one habit, one time. Close: motivation is a mood; discipline is a decision. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  you're waiting to feel ready. Two friends join a gym in January; by March only one still goes
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "WAITING TO FEEL READY?", "รอให้พร้อมอยู่ใช่ไหม?")
    floor(s, K("story"))
    a, b = two_figs(s, K("story"), 360, 720, 0.8)
    mo = counter_at(s, 540, 640, [(0, "JANUARY" if not TH() else "มกราคม")], 44, GOLDC)
    s.fade(mo, FWs("story", "January", "มกรา") - 0.2)
    tm = FWs("story", "March", "มีนา")
    tl(f'tl.set("#{mo}", {{textContent: "{L("FEBRUARY", "กุมภาพันธ์")}"}}, {tm - 0.6:.3f});')
    tl(f'tl.set("#{mo}", {{textContent: "{L("MARCH", "มีนาคม")}"}}, {tm:.3f});')
    dim(a, tm + 0.1, 0.18)
    recolor(b, tm + 0.1, GOLDC)
    g1 = note_chip(s, 360, 1210, 220, "STOPPED", "เลิกไปแล้ว", GREY, 22); s.fade(g1, tm + 0.2)
    g2 = note_chip(s, 720, 1210, 240, "STILL GOES", "ยังไปอยู่", GOLDC, 22); s.fade(g2, tm + 0.3)
    hm = bubble(s, 720, 780, 300, "HATES MORNINGS", "เกลียดการตื่นเช้า", WHITE, "#111", 24, -1)
    s.pop(hm, FWs("story", "mornings", "ตื่นเช้า") - 0.3, 0.35, 0.5)

    # 2  she never felt motivated; she decided once: 7 a.m. is gym time
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    mv = ftxt(s, 540, TOP_Y + 10, "MOTIVATED?", "มีแรงจูงใจ?", 40, WHITE); s.fade(mv, o + 0.1)
    mark_x(s, 540 + 140 if not TH() else 540 + 170, TOP_Y - 2, FWs("reveal", "never", "ไม่เคย") + 0.2, 20)
    td = FWs("reveal", "decided", "ตัดสินใจ")
    ck = clock(s, 540, 800, 170, 7, 0, GOLDC); s.pop(ck, td - 0.2, 0.5, 0.6)
    p = fpill(s, 540, 1060, "7:00 AM = GYM TIME", "7 โมงเช้า = เวลาฟิตเนส", GOLDC, "#1a1208", 34)
    s.pop(p, FWs("reveal", "seven", "เจ็ดโมง") - 0.1, 0.4, 0.6)
    on = txt(s, 540, 1150, "DECIDED ONCE", "ตัดสินใจแค่ครั้งเดียว", 26, LBL); s.fade(on, td + 0.3)

    # 3  most think motivation comes first; but it's a mood: up on easy days, gone on the days that count
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“MOTIVATION COMES FIRST”", "“ต้องมีแรงจูงใจก่อน”", 34, LBL); s.fade(hd, o + 0.15)
    lb = ftxt(s, 540, 600, "MOTIVATION = A MOOD", "แรงจูงใจ = อารมณ์", 34, WHITE); s.fade(lb, FWs("proof", "mood", "อารมณ์") - 0.2)
    pts = [(160 + 12 * i, 820 - 120 * math.sin(i / 5.0) - 30 * math.sin(i / 1.7)) for i in range(64)]
    ln = poly(s, pts, GOLDC, 5, "filter:drop-shadow(0 0 8px rgba(242,199,92,0.6))"); s.draw(ln, K("proof") + 0.2, 1.8, "none")
    te = FWs("proof", "easy", "ง่าย")
    hi = note_chip(s, 330, 650, 210, "EASY DAY", "วันที่ง่าย", GOLDC, 22); s.fade(hi, te - 0.1)
    tc = FWs("proof", "count", "สำคัญ")
    dot = s.raw(f'<circle id="@ID@" cx="{pts[47][0]:.0f}" cy="{pts[47][1]:.0f}" r="14" fill="{RED}" style="opacity:0;filter:drop-shadow(0 0 10px {RED})"/>', "dt")
    s.pop(dot, tc - 0.3, 0.3, 0.3)
    lo = note_chip(s, 740, 1060, 330, "THE DAY THAT COUNTS", "วันที่สำคัญที่สุด", RED, 22); s.fade(lo, tc - 0.2)

    # 4  what gets you through the hard days? a decision made in advance: same time, same place, no debate
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHAT GETS YOU THROUGH THE HARD DAYS?", "อะไรพาเราผ่านวันที่ยาก?")
    ta = FWs("answer", "advance", "ล่วงหน้า")
    dc = fpill(s, 540, 600, "A DECISION MADE IN ADVANCE", "การตัดสินใจที่ทำไว้ล่วงหน้า", WHITE, "#111", 30); s.pop(dc, ta - 0.4, 0.4, 0.6)
    for k, (en, th, we, wt) in enumerate([("SAME TIME", "เวลาเดิม", "time", "เวลาเดิม"), ("SAME PLACE", "ที่เดิม", "place", "ที่เดิม"),
                                          ("NO DEBATE", "ไม่ต้องต่อรอง", "debate", "ต่อรอง")]):
        p = fpill(s, 540, 700 + 80 * k, en, th, GOLDC, "#1a1208", 30); s.pop(p, FWs("answer", we, wt) - 0.1, 0.35, 0.6)
    cells = grid_cells(s, 540, 1060, 7, 1, 70, 14)
    show_cells(s, cells, ta)
    fill_cells(s, cells, FWs("answer", "place", "ที่เดิม"), 0.12, GOLDC, 70)
    wk = txt(s, 540, 1140, "7:00 · EVERY DAY", "7 โมง · ทุกวัน", 24, GOLDC); s.fade(wk, FWs("answer", "debate", "ต่อรอง"))

    # 5  where most go wrong: waiting to feel like it; the feeling comes after you start
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    tw_ = FWs("wrong", "wait", "รอ")
    r1 = ftxt(s, 540, 690, "FEEL LIKE IT  →  START", "อยากทำก่อน  →  ค่อยเริ่ม", 40, WHITE); s.fade(r1, tw_ - 0.1)
    strike(s, 540, 676, 640, tw_ + 0.9)
    tf = FWs("wrong", "feeling", "ความอยาก")
    r2 = ftxt(s, 540, 880, "START  →  FEEL LIKE IT", "เริ่มก่อน  →  ความอยากตามมา", 40, GOLDC); s.fade(r2, tf - 0.1)
    mark_ok(s, 540, 980, tf + 0.6, 26)

    # 6  this week: one habit, one time. Comment the time you picked
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "THIS WEEK", "สัปดาห์นี้", "WHAT TIME DID YOU PICK?", "คุณเลือกเวลาไหน?")
    h1 = fpill(s, 330, 720, "1 HABIT", "นิสัย 1 อย่าง", WHITE, "#111", 32); s.pop(h1, FWs("challenge", "habit", "นิสัย") - 0.1, 0.4, 0.6)
    ck = clock(s, 750, 720, 110, 7, 0, GOLDC); s.pop(ck, FWs("challenge", "time", "เวลาหนึ่ง") - 0.1, 0.4, 0.6)
    pl = txt(s, 540, 730, "+", "+", 50, WHITE); s.fade(pl, FWs("challenge", "time", "เวลาหนึ่ง"))

    # 7  motivation is a mood; discipline is a decision
    close_scene(K("close") - 0.1, K("order") - 0.05, "MOTIVATION IS A MOOD.", "แรงจูงใจคืออารมณ์", "DISCIPLINE IS A DECISION.", "วินัยคือการตัดสินใจ")

    outro(K("order") - 0.05)
