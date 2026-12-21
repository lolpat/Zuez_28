"""OTM general-mindset short "Average effort, average results" (EN otm-average / TH otm-average-th).
A woman applies for the job she really wants: rejected nine times; the tenth says yes; only the number changed. Most
quit at attempt two and decide they're not good at it; the first try is practice, the second feedback, by the tenth
you're a different person. Count attempts, not results. Where most go wrong: average effort, average result, called
proof. Close: just don't quit at two. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  she applies for the job she wants: rejected, again, nine times
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "AVERAGE EFFORT = AVERAGE RESULTS", "พยายามธรรมดา = ผลธรรมดา")
    floor(s, K("story"))
    f = fig(s, 540, 0.75); s.fade(f, K("story"))
    tr = FWs("story", "Rejected", "ไม่ผ่าน")
    t9 = FWs("story", "Nine", "เก้าครั้ง")
    for k in range(9):
        x = 210 + 82.5 * k
        cd = card(s, x, 700, 64, 84, LINE); s.fade(cd, tr - 0.3 + (t9 - tr) * k / 9, 0.2)
        mark_x(s, x, 700, tr + (t9 - tr) * k / 9, 16)
    nn = counter_at(s, 540, 820, [(tr, L("REJECTED ×1", "ไม่ผ่าน ×1"))] + [(tr + (t9 - tr) * k / 9, L(f"REJECTED ×{k + 1}", f"ไม่ผ่าน ×{k + 1}")) for k in range(1, 9)], 34, RED)
    s.fade(nn, tr)

    # 2  the tenth said yes; the only thing that changed was the number
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    for k in range(9):
        x = 170 + 82.5 * k
        cd = card(s, x, 700, 64, 84, "rgba(255,255,255,0.3)"); s.fade(cd, o + 0.1, 0.2)
    ty = FWs("reveal", "yes", "ตอบรับ")
    c10 = card(s, 170 + 82.5 * 9, 700, 64, 84, GOLDC, "", "rgba(242,199,92,0.25)"); s.pop(c10, ty - 0.2, 0.4, 0.5)
    mark_ok(s, 170 + 82.5 * 9, 700, ty, 18)
    ys = big(s, 540, 900, L("YES", "ผ่านแล้ว"), 130, GOLDC); s.pop(ys, ty, 0.45, 0.5)
    tn = FWs("reveal", "number", "จำนวน")
    nm = fpill(s, 540, 1020, "ONLY THE NUMBER CHANGED", "สิ่งเดียวที่เปลี่ยน: จำนวนครั้ง", WHITE, "#111", 30); s.pop(nm, tn - 0.3, 0.4, 0.6)

    # 3  most quit at attempt two; first = practice, second = feedback, tenth = a different person
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "MOST QUIT AT ATTEMPT 2", "คนส่วนใหญ่เลิกที่ครั้งที่ 2", 34, RED); s.fade(hd, o + 0.15)
    steps = [("#1 PRACTICE", "#1 ซ้อม", "practice", "ซ้อม"), ("#2 FEEDBACK", "#2 บทเรียน", "feedback", "บทเรียน"), ("#10 NEW YOU", "#10 คนใหม่", "different", "คนละคน")]
    for k, (en, th, we, wt) in enumerate(steps):
        t = FWs("proof", we, wt)
        x, y = 260 + 280 * k, 1040 - 150 * k
        st = s.raw(f'<rect id="@ID@" x="{x - 120}" y="{y}" width="240" height="{1100 - y}" rx="8" fill="{GOLDC if k == 2 else WHITE}" fill-opacity="{0.85 if k == 2 else 0.18 + 0.1 * k}" style="opacity:0"/>', "st")
        s.fade(st, t - 0.3, 0.3, y=20)
        lb = txt(s, x, y + 48, en, th, 24, "#1a1208" if k == 2 else WHITE); s.fade(lb, t - 0.2)
    f = fig(s, 260, 0.5, WHITE, 1040); s.fade(f, K("proof"))
    tm = FWs("proof", "different", "คนละคน")
    tl(f'tl.to("#{f}", {{x: 560, y: -300, duration: 1.2, ease: "power2.inOut"}}, {tm - 1.4:.3f});')
    recolor(f, tm, GOLDC)

    # 4  how do you keep going after a no? count attempts, not results
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "HOW DO YOU KEEP GOING AFTER A NO?", "ไปต่อยังไงหลังโดนปฏิเสธ?")
    ta = FWs("answer", "attempts", "จำนวนครั้ง")
    cd = card(s, 540, 820, 560, 300, GOLDC); s.fade(cd, ta - 0.2)
    h = txt(s, 540, 720, "ATTEMPTS", "จำนวนครั้งที่ลอง", 30, GOLDC); s.fade(h, ta - 0.1)
    for k in range(7):
        x = 330 + 50 * k if k < 5 else 600 + 50 * (k - 5)
        if k == 4:
            ln = s.path(f"M 310 860 L 540 790", GOLDC, 6)
        else:
            ln = s.path(f"M {x} 780 L {x} 880", WHITE, 6)
        s.draw(ln, ta + 0.2 + 0.25 * k, 0.2)
    tr = FWs("answer", "rep", "ซ้อม")
    rp = fpill(s, 540, 1050, "EVERY NO = ONE MORE REP", "ทุกคำปฏิเสธ = ซ้อมอีกรอบ", WHITE, "#111", 30); s.pop(rp, tr - 0.4, 0.4, 0.6)

    # 5  where most go wrong: average effort, average result, call it proof
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    tp = FWs("wrong", "proof", "ข้อพิสูจน์")
    e1 = ftxt(s, 540, 660, "AVERAGE EFFORT", "พยายามแบบธรรมดา", 38, WHITE); s.fade(e1, o + 0.5)
    e2 = ftxt(s, 540, 760, "AVERAGE RESULT", "ได้ผลแบบธรรมดา", 38, WHITE); s.fade(e2, o + 1.0)
    pf = fpill(s, 540, 880, "= “PROOF I'M NOT GOOD ENOUGH”", "= “หลักฐานว่าเราไม่เก่ง”", RED, WHITE, 30); s.pop(pf, tp - 0.3, 0.4, 0.6)
    strike(s, 540, 880, 680, tp + 0.6)
    nt = fpill(s, 540, 1000, "IT'S JUST ATTEMPT 2", "มันแค่ครั้งที่ 2", GOLDC, "#1a1208", 30); s.pop(nt, tp + 0.9, 0.4, 0.6)

    # 6  pick a goal you gave up on and try again this week; comment your attempt number
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "THIS WEEK", "สัปดาห์นี้", "ATTEMPT #___", "ครั้งที่ ___")
    tg = FWs("challenge", "again", "ลองใหม่")
    g = fpill(s, 540, 720, "1 GOAL YOU GAVE UP ON", "1 เป้าที่เคยยอมแพ้", WHITE, "#111", 32); s.pop(g, o + 0.4, 0.4, 0.6)
    ag = big(s, 540, 920, L("TRY AGAIN", "ลองใหม่"), 80, GOLDC); s.pop(ag, tg - 0.1, 0.4, 0.5)

    # 7  your first try might fail, your tenth might not; just don't quit at two
    close_scene(K("close") - 0.1, K("order") - 0.05, "TRY #1 MIGHT FAIL. TRY #10 MIGHT NOT.", "ครั้งแรกอาจพลาด ครั้งที่สิบอาจไม่", "JUST DON'T QUIT AT 2.", "แค่อย่าเลิกตั้งแต่ครั้งที่สอง")

    outro(K("order") - 0.05)
