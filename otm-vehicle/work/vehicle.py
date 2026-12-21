"""OTM general-mindset short "Money is the vehicle" (EN otm-vehicle / TH otm-vehicle-th).
A man works seventy-hour weeks for a bigger salary; he gets it, with no sleep, no time with his kids and a doctor's
warning. He drove the car so hard he forgot where he was going. Money is the vehicle; freedom, health and time are the
destination. Write down what the money is for and check big choices against it. Where most go wrong: spending health
to get money, then money to buy health back. Original script and drawings; no financial advice."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  70-hour weeks for a bigger salary; gets it with no sleep, no time with kids, doctor's warning
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "YOU WANT WHAT MONEY CARRIES", "คุณอยากได้สิ่งที่เงินพาไป")
    floor(s, K("story"))
    f = fig(s, 540, 0.8); s.fade(f, K("story"))
    t70 = FWs("story", "seventy", "เจ็ดสิบ")
    hw = big(s, 540, 650, L("70 HRS / WEEK", "70 ชม. / สัปดาห์"), 64, WHITE); s.pop(hw, t70 - 0.1, 0.4, 0.6)
    tsal = FWs("story", "salary", "เงินเดือน")
    sp = fpill(s, 540, 750, "BIGGER SALARY", "เงินเดือนมากขึ้น", GOLDC, "#1a1208", 28); s.pop(sp, tsal - 0.1, 0.4, 0.6)
    items = [("NO SLEEP", "ไม่มีเวลานอน", "sleep", "นอน", 220, 860), ("NO TIME WITH KIDS", "ไม่มีเวลาให้ลูก", "kids", "ลูก", 860, 860),
             ("DOCTOR'S WARNING", "คำเตือนจากหมอ", "warning", "หมอ", 540, 1230)]
    for en, th, we, wt, x, y in items:
        n = note_chip(s, x, y, 300 if x != 540 else 320, en, th, RED, 22); s.pop(n, FWs("story", we, wt) - 0.1, 0.3, 0.5)
    dim(f, FWs("story", "warning", "หมอ"), 0.4)

    # 2  he drove the car so hard he forgot where he was going
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    rd = s.path("M 120 980 L 960 980", "rgba(255,255,255,0.4)", 3, style="stroke-dasharray:24 16"); s.draw(rd, o + 0.1, 0.4)
    cr = car(s, 250, 960, 240); s.fade(cr, o + 0.2)
    td = FWs("reveal", "drove", "ขับรถ")
    tl(f'tl.to("#{cr}", {{x: 560, duration: 2.0, ease: "power2.in"}}, {td:.3f});')
    tg = FWs("reveal", "going", "ไปไหน")
    q = big(s, 540, 720, "?", 160, GOLDC); s.pop(q, tg - 0.4, 0.4, 0.5)
    dl = txt(s, 540, 820, "DESTINATION: ???", "จุดหมาย: ???", 28, LBL); s.fade(dl, tg - 0.2)

    # 3  most think money is the goal; money = vehicle; freedom, health, time = destination
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“MONEY IS THE GOAL”", "“เงินคือเป้าหมาย”", 34, LBL); s.fade(hd, o + 0.15)
    tv = FWs("proof", "vehicle", "พาหนะ")
    cr = car(s, 270, 900, 220, GOLDC); s.pop(cr, tv - 0.2, 0.4, 0.6)
    cl = txt(s, 270, 980, "MONEY = VEHICLE", "เงิน = พาหนะ", 24, GOLDC); s.fade(cl, tv)
    ar = arrow(s, 400, 860, 560, 860, WHITE, 5, 18); show_arrow(s, ar, tv + 0.4, 0.4)
    for k, (en, th, we, wt) in enumerate([("FREEDOM", "อิสรภาพ", "Freedom", "อิสรภาพ"), ("HEALTH", "สุขภาพ", "health", "สุขภาพ"), ("TIME", "เวลา", "time", "เวลา")]):
        p = fpill(s, 780, 760 + 90 * k, en, th, WHITE, "#111", 30); s.pop(p, FWs("proof", we, wt) - 0.1, 0.35, 0.6)
    dn = txt(s, 780, 1060, "= DESTINATION", "= จุดหมาย", 24, LBL); s.fade(dn, FWs("proof", "destination", "จุดหมาย") - 0.1)

    # 4  keep the destination in sight: write what the money is for; check big choices against it
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "HOW DO YOU KEEP THE DESTINATION IN SIGHT?", "จะไม่หลงทางได้ยังไง?")
    tw = FWs("answer", "Write", "เขียน")
    cd = card(s, 540, 760, 560, 220, GOLDC); s.fade(cd, tw - 0.1)
    h = txt(s, 540, 700, "THIS MONEY IS FOR:", "เงินนี้มีไว้เพื่อ:", 28, GOLDC); s.fade(h, tw)
    ln = s.path("M 340 790 L 740 790", "rgba(255,255,255,0.6)", 3); s.draw(ln, tw + 0.3, 0.6)
    tc = FWs("answer", "check", "เช็ก")
    ck = fpill(s, 540, 960, "BIG CHOICE? CHECK THE CARD", "ตัดสินใจใหญ่? เช็กกับการ์ด", WHITE, "#111", 30); s.pop(ck, tc - 0.2, 0.4, 0.6)
    mark_ok(s, 540, 1060, tc + 0.5, 24)

    # 5  where most go wrong: health -> money, then money -> health back
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    th_ = FWs("wrong", "health", "สุขภาพ")
    hh = heart(s, 300, 840, 50); s.pop(hh, th_ - 0.2, 0.4, 0.4)
    hl = txt(s, 300, 940, "HEALTH", "สุขภาพ", 26, WHITE); s.fade(hl, th_ - 0.1)
    tm = FWs("wrong", "money", "เงิน")
    mn = big(s, 780, 870, "$", 120, GOLDC); s.pop(mn, tm - 0.1, 0.4, 0.5)
    ml = txt(s, 780, 940, "MONEY", "เงิน", 26, GOLDC); s.fade(ml, tm)
    a1 = s.path("M 370 770 Q 540 640 710 770", WHITE, 5); s.draw(a1, tm - 0.2, 0.6)
    tb = FWs("wrong", "back", "คืน")
    a2 = s.path("M 710 930 Q 540 1060 370 930", RED, 5); s.draw(a2, tb - 0.8, 0.6)
    lp = fpill(s, 540, 1130, "A LOOP THAT COSTS YOU BOTH", "วงจรที่เสียทั้งสองอย่าง", RED, WHITE, 26); s.pop(lp, tb, 0.4, 0.6)

    # 6  tonight write your three destinations; comment your number one
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "TONIGHT", "คืนนี้", "YOUR NUMBER ONE?", "อันดับหนึ่งของคุณ?")
    t3 = FWs("challenge", "three", "สามอย่าง")
    for k in range(3):
        p = fpill(s, 540, 700 + 90 * k, f"DESTINATION #{k + 1}: ______", f"จุดหมาย #{k + 1}: ______", GOLDC if k == 0 else WHITE, "#111", 28)
        s.pop(p, t3 + 0.25 * k, 0.35, 0.6)

    # 7  money is the vehicle; make sure it's taking you somewhere worth going
    close_scene(K("close") - 0.1, K("order") - 0.05, "MONEY IS THE VEHICLE.", "เงินคือพาหนะ", "MAKE SURE IT'S GOING SOMEWHERE WORTH IT.", "แค่ต้องแน่ใจว่ามันพาไปที่ที่คุ้มค่า")

    outro(K("order") - 0.05)
