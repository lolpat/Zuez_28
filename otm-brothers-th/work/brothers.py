"""OTM general-mindset short "Two brothers, one sentence" (EN otm-brothers / TH otm-brothers-th).
Two brothers grow up in the same small house with the same empty fridge. Years later both say the same sentence: "With a
start like mine, what did you expect?" One means it as a reason, the other as fuel. The past decides where you start,
not which way you walk. Change the question from "why me?" to "what now?". Where most go wrong: keeping the hard start
as an excuse, because an excuse asks nothing of you. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  same small house, same empty fridge; years later someone asks
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "YOUR PAST IS A FACT, NOT A FORECAST", "อดีตคือข้อเท็จจริง ไม่ใช่คำทำนาย")
    floor(s, K("story"))
    hs = house(s, 540, 1150, 560, 520); s.fade(hs, K("story"))
    a = fig(s, 430, 0.6, WHITE, 1150); s.fade(a, K("story") + 0.3)
    b = fig(s, 650, 0.6, WHITE, 1150); s.fade(b, K("story") + 0.4)
    tf = FWs("story", "fridge", "ตู้เย็น")
    fr = card(s, 540, 780, 120, 170, LINE, "", "rgba(255,255,255,0.04)", 10); s.fade(fr, tf - 0.2)
    fe = txt(s, 540, 790, "EMPTY", "ว่าง", 20, GREY); s.fade(fe, tf)
    ty = FWs("story", "Years", "หลายปี")
    q = bubble(s, 540, 600, 420, "HOW DID LIFE TURN OUT?", "ชีวิตเป็นยังไงบ้าง?", WHITE, "#111", 24, 0); s.fade(q, ty + 0.3)

    # 2  both say the same sentence; one = reason, the other = fuel
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    sn = fpill(s, 540, 600, "“WITH A START LIKE MINE, WHAT DID YOU EXPECT?”", "“เริ่มต้นมาแบบนี้ จะให้หวังอะไร?”", WHITE, "#111", 26); s.pop(sn, o + 0.4, 0.4, 0.6)
    floor(s, o + 0.2)
    a = fig(s, 330, 0.8, WHITE); s.fade(a, o + 0.2)
    b = fig(s, 750, 0.8, WHITE); s.fade(b, o + 0.3)
    tr = FWs("reveal", "reason", "ข้ออ้าง")
    rl = fpill(s, 330, 740, "A REASON", "ข้ออ้าง", GREY, "#111", 30); s.pop(rl, tr - 0.2, 0.4, 0.6)
    dim(a, tr + 0.2, 0.35)
    tfu = FWs("reveal", "fuel", "แรงผลักดัน")
    fl = flame(s, 750, 820, 110); s.pop(fl, tfu - 0.2, 0.4, 0.4)
    fu = fpill(s, 750, 680, "FUEL", "แรงผลักดัน", GOLDC, "#1a1208", 30); s.pop(fu, tfu - 0.1, 0.4, 0.6)
    recolor(b, tfu, GOLDC)

    # 3  the past decides where you start, not which way you walk
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "“THE PAST DECIDES THE FUTURE”", "“อดีตกำหนดอนาคต”", 34, LBL); s.fade(hd, o + 0.15)
    tp = K("proof")
    dot = s.raw(f'<circle id="@ID@" cx="540" cy="1100" r="18" fill="{WHITE}" style="opacity:0"/>', "dt"); s.pop(dot, tp, 0.3, 0.3)
    sl = txt(s, 540, 1160, "SAME START", "จุดเริ่มเดียวกัน", 26, WHITE); s.fade(sl, tp + 0.1)
    tw_ = FWs("proof", "walk", "เดิน")
    p1 = s.path("M 540 1100 Q 470 900 260 700", GREY, 5); s.draw(p1, tw_ - 0.8, 0.8)
    p2 = s.path("M 540 1100 Q 610 900 820 650", GOLDC, 7, style=f"filter:drop-shadow(0 0 10px {GOLDC})"); s.draw(p2, tw_ - 0.6, 0.8)
    wl = fpill(s, 540, 620, "YOU CHOOSE THE DIRECTION", "ทางที่เดิน คุณเลือกเอง", GOLDC, "#1a1208", 28); s.pop(wl, tw_, 0.4, 0.6)

    # 4  how to turn a reason into fuel? change the question: why me? -> what now?
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "HOW DO YOU TURN A REASON INTO FUEL?", "จะเปลี่ยนยังไง?")
    tq = FWs("answer", "question", "คำถาม")
    cq = ftxt(s, 540, 640, "CHANGE THE QUESTION", "เปลี่ยนคำถาม", 36, WHITE); s.fade(cq, tq - 0.2)
    tw = FWs("answer", "why", "ทำไม")
    w1 = fpill(s, 540, 780, "“WHY ME?”", "“ทำไมต้องเป็นฉัน?”", GREY, "#111", 36); s.pop(w1, tw - 0.2, 0.4, 0.6)
    tn = FWs("answer", "now", "ต่อจากนี้")
    strike(s, 540, 780, 420, tn - 0.3)
    ar = arrow(s, 540, 830, 540, 900, GOLDC, 5, 16); show_arrow(s, ar, tn - 0.2, 0.3)
    w2 = fpill(s, 540, 960, "“WHAT NOW?”", "“แล้วต่อจากนี้ล่ะ?”", GOLDC, "#1a1208", 40); s.pop(w2, tn - 0.1, 0.4, 0.6)

    # 5  where most go wrong: keep the hard start as an excuse; an excuse asks nothing of you
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    te = FWs("wrong", "excuse", "ข้ออ้าง")
    cd = card(s, 540, 800, 440, 220, GREY); s.pop(cd, te - 0.3, 0.4, 0.6)
    ex = txt(s, 540, 790, "THE EXCUSE", "ข้ออ้าง", 34, GREY); s.fade(ex, te - 0.2)
    tn = FWs("wrong", "nothing", "ไม่เรียกร้อง")
    ask_ = ftxt(s, 540, 850, "ASKS YOU FOR: NOTHING", "เรียกร้องจากคุณ: ไม่มีเลย", 24, WHITE, maxw=400); s.fade(ask_, tn - 0.3)
    cf = fpill(s, 540, 1000, "COMFORTABLE. AND IT KEEPS YOU THERE.", "สบาย และทำให้คุณอยู่ที่เดิม", RED, WHITE, 26); s.pop(cf, tn + 0.3, 0.4, 0.6)

    # 6  write one sentence about your start ending with "so now I will"; comment it
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "ONE SENTENCE", "หนึ่งประโยค", "COMMENT IT", "คอมเมนต์มาเลย")
    cd = card(s, 540, 800, 680, 220, GOLDC); s.fade(cd, o + 0.3)
    l1 = txt(s, 540, 760, "MY START WAS ______,", "จุดเริ่มของฉันคือ ______", 28, WHITE); s.fade(l1, o + 0.5)
    tw = FWs("challenge", "will", "ฉันจะ")
    l2 = txt(s, 540, 840, "SO NOW I WILL ______.", "ต่อจากนี้ฉันจะ ______", 30, GOLDC); s.fade(l2, tw - 0.4)

    # 7  same start, same sentence; you choose which brother you are
    close_scene(K("close") - 0.1, K("order") - 0.05, "SAME START. SAME SENTENCE.", "จุดเริ่มเดียวกัน ประโยคเดียวกัน", "YOU CHOOSE WHICH BROTHER YOU ARE.", "คุณเลือกเองว่าจะเป็นคนไหน")

    outro(K("order") - 0.05)
