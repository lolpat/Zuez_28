"""OTM general-mindset short "Uncomfortable is the price" (EN otm-uncomfortable / TH otm-uncomfortable-th).
A quiet man with a great idea says nothing in every meeting; a year later someone else says it and is promoted. He
didn't lack talent; he wouldn't pay ten awkward seconds. Comfort comes after a few tries; growth sits just outside the
comfort zone. One awkward thing a day and the zone grows. Where most go wrong: reading discomfort as a stop sign when
it's the entry fee. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  a quiet guy with a great idea says nothing; a year later someone else says it and gets promoted
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "GROWTH... BUT ONLY IF IT'S COMFY", "อยากโต... แต่ขอแบบสบาย")
    floor(s, K("story"))
    tb = s.raw(f'<rect id="@ID@" x="190" y="1000" width="700" height="34" rx="10" fill="rgba(255,255,255,0.12)" stroke="{LINE}" stroke-width="2" style="opacity:0"/>', "tb")
    s.fade(tb, K("story"))
    a = fig(s, 330, 0.7); s.fade(a, K("story") + 0.1)
    b = fig(s, 750, 0.7, GREY); s.fade(b, K("story") + 0.2)
    ti = FWs("story", "idea", "ไอเดียดี")
    bl = bulb(s, 330, 760, 34); s.pop(bl, ti - 0.1, 0.4, 0.4)
    tn = FWs("story", "nothing", "ไม่พูด")
    sh = bubble(s, 330, 860, 120, "...", "...", WHITE, "#111", 26); s.fade(sh, tn - 0.1)
    ty = FWs("story", "year", "ปีต่อมา")
    out(sh, ty - 0.1); dim(a, ty, 0.35); dim(bl, ty, 0.25)
    b2 = bulb(s, 750, 760, 34); s.pop(b2, ty + 0.3, 0.4, 0.4)
    tp = FWs("story", "promoted", "เลื่อนตำแหน่ง")
    recolor(b, tp - 0.2, GOLDC)
    pr = fpill(s, 750, 660, "PROMOTED", "ได้เลื่อนตำแหน่ง", GOLDC, "#1a1208", 26); s.pop(pr, tp - 0.1, 0.4, 0.6)

    # 2  he didn't lack talent; he wouldn't pay the price: ten awkward seconds
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    tt = FWs("reveal", "talent", "ความสามารถ")
    l1 = ftxt(s, 540, 640, "TALENT: YES", "ความสามารถ: มี", 40, WHITE); s.fade(l1, tt - 0.2)
    tpr = FWs("reveal", "price", "ราคา")
    l2 = ftxt(s, 540, 730, "THE PRICE HE WOULDN'T PAY:", "ราคาที่เขาไม่ยอมจ่าย:", 30, LBL); s.fade(l2, tpr - 0.2)
    t10 = FWs("reveal", "ten", "สิบวินาที")
    big10 = big(s, 540, 900, "10", 170, GOLDC); s.pop(big10, t10 - 0.1, 0.45, 0.5)
    sec = fpill(s, 540, 990, "AWKWARD SECONDS", "วินาทีที่รู้สึกเขิน", WHITE, "#111", 32); s.pop(sec, t10 + 0.2, 0.4, 0.6)

    # 3  most wait to feel comfortable; comfort comes after a few times; growth sits just outside the zone
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“I'LL TRY WHEN I FEEL READY”", "“รอให้สบายก่อนค่อยลอง”", 32, LBL); s.fade(hd, o + 0.15)
    ta = FWs("proof", "after", "หลังจาก")
    st = ftxt(s, 540, 600, "TRY → TRY → TRY → COMFORT", "ลอง → ลอง → ลอง → สบาย", 34, WHITE); s.fade(st, ta - 0.2)
    tg = FWs("proof", "outside", "นอก")
    rg = s.raw(f'<circle id="@ID@" cx="540" cy="880" r="230" fill="none" stroke="{GOLDC}" stroke-width="6" stroke-dasharray="18 12" style="opacity:0;filter:drop-shadow(0 0 12px {GOLDC})"/>', "rg")
    s.fade(rg, tg - 0.2, 0.5)
    cz = s.raw(f'<circle id="@ID@" cx="540" cy="880" r="140" fill="rgba(255,255,255,0.08)" stroke="{WHITE}" stroke-width="3" style="opacity:0"/>', "cz")
    s.fade(cz, FWs("proof", "comfort", "สบาย") - 0.1, 0.4)
    cl = txt(s, 540, 890, "COMFORT ZONE", "พื้นที่ปลอดภัย", 26, WHITE); s.fade(cl, FWs("proof", "comfort", "สบาย"))
    gl = fpill(s, 540, 1130, "GROWTH LIVES HERE", "การเติบโตอยู่ตรงนี้", GOLDC, "#1a1208", 28); s.pop(gl, tg + 0.2, 0.4, 0.6)

    # 4  how do you get used to it? one awkward thing a day; the zone grows each time
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "HOW DO YOU GET USED TO IT?", "จะชินได้ยังไง?")
    p = fpill(s, 540, 640, "1 AWKWARD THING A DAY", "วันละ 1 เรื่องที่อึดอัด", GOLDC, "#1a1208", 32); s.pop(p, K("answer") - 0.1, 0.4, 0.6)
    tz = FWs("answer", "grows", "กว้างขึ้น")
    for k, r in enumerate((90, 140, 190, 240)):
        ci = s.raw(f'<circle id="@ID@" cx="540" cy="930" r="{r}" fill="none" stroke="{GOLDC if k == 3 else WHITE}" stroke-width="{5 if k == 3 else 3}" stroke-opacity="{0.4 + 0.15 * k}" style="opacity:0"/>', "zc")
        s.pop(ci, tz - 1.2 + 0.4 * k, 0.4, 0.7)
    dc = counter_at(s, 540, 945, [(tz - 1.2 + 0.4 * k, L(f"DAY {k + 1}", f"วันที่ {k + 1}")) for k in range(4)], 30, WHITE); s.fade(dc, tz - 1.2)

    # 5  where most go wrong: discomfort as a stop sign; it's the entry fee
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    ts = FWs("wrong", "stop", "ป้ายหยุด")
    oc = s.raw(f'<polygon id="@ID@" points="{" ".join(f"{540 + 130 * math.cos(math.radians(22.5 + 45 * k)):.0f},{820 + 130 * math.sin(math.radians(22.5 + 45 * k)):.0f}" for k in range(8))}" '
               f'fill="{RED}" fill-opacity="0.85" stroke="{WHITE}" stroke-width="5" style="opacity:0"/>', "oc")
    s.pop(oc, ts - 0.2, 0.4, 0.5)
    sp = txt(s, 540, 835, "STOP", "หยุด", 50, WHITE); s.fade(sp, ts - 0.1)
    te = FWs("wrong", "entry", "ค่าผ่านทาง")
    recolor(oc, te, GOLDC)
    out(sp, te - 0.1, 0.2)
    ef = txt(s, 540, 835, "ENTRY FEE", "ค่าผ่านทาง", 38, "#1a1208"); s.fade(ef, te + 0.1)
    mark_ok(s, 540, 1010, te + 0.4, 26)

    # 6  this week, one slightly uncomfortable thing a day; comment yours
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "THIS WEEK", "สัปดาห์นี้", "WHAT'S YOURS?", "ของคุณคืออะไร?")
    cells = grid_cells(s, 540, 780, 7, 1, 80, 14)
    show_cells(s, cells, o + 0.3)
    fill_cells(s, cells, FWs("challenge", "day", "วันละ") - 0.2, 0.15, GOLDC, 80)
    l = txt(s, 540, 900, "1 SLIGHTLY UNCOMFORTABLE THING / DAY", "วันละ 1 เรื่องที่อึดอัดนิด ๆ", 26, WHITE); s.fade(l, o + 0.5)

    # 7  uncomfortable is the price; pay it, or stay where you are
    close_scene(K("close") - 0.1, K("order") - 0.05, "UNCOMFORTABLE IS THE PRICE.", "ความอึดอัดคือราคา", "PAY IT, OR STAY WHERE YOU ARE.", "จะจ่าย หรือจะอยู่ที่เดิม")

    outro(K("order") - 0.05)
