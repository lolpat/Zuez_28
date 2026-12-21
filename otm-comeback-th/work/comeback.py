"""OTM general-mindset short "Six months. Tell nobody." (EN otm-comeback / TH otm-comeback-th).
A man goes quiet: leaves the group chats, no posts, no announcements; friends think something's wrong. Six months later
he's back stronger, calmer, with a new skill, without a word. Telling people feels like progress, so you get the reward
before the work. Six months: body (train 3x a week), skills (an hour a day), habits (sleep, food, phone). Where most go
wrong: post on day one, quietly stop on day twelve. Original script and drawings."""
from mind import *


def build():
    grid()
    capline(S(0, K("order") - 0.05, first=True), "close")

    # 1  he goes quiet: leaves group chats, no posts, no announcements; friends worry
    o, c = 0, K("reveal") - 0.1
    s = S(o, c)
    hook_title(s, 0.1, "6 MONTHS. TELL NOBODY.", "หกเดือน ไม่ต้องบอกใคร")
    floor(s, K("story"))
    f = fig(s, 540, 0.8); s.fade(f, K("story"))
    tq = FWs("story", "quiet", "เงียบ")
    dim(f, tq + 0.2, 0.45)
    tc = FWs("story", "chats", "แชต")
    for k, (en, th) in enumerate([("GROUP CHAT · LEFT", "กลุ่มแชต · ออกแล้ว"), ("POSTS: 0", "โพสต์: 0"), ("ANNOUNCEMENTS: 0", "ประกาศ: 0")]):
        n = note_chip(s, 540, 640 + 70 * k, 340, en, th, GREY, 22); s.pop(n, tc - 0.1 + 0.6 * k, 0.3, 0.5)
    tw_ = FWs("story", "wrong", "ผิดปกติ")
    for k, x in enumerate((230, 850)):
        fr = fig(s, x, 0.55, GREY, 1150, False); s.fade(fr, tw_ - 0.6)
        b = bubble(s, x, 880, 180, "IS HE OK?", "เขาโอเคไหม?", WHITE, "#111", 20, 1); s.fade(b, tw_ - 0.2 + 0.2 * k)

    # 2  six months later he's back: stronger, calmer, new skill; never said a word
    o, c = K("reveal") - 0.1, K("belief") - 0.1
    s = S(o, c)
    t6 = FWs("reveal", "Six", "หกเดือน")
    m6 = big(s, 540, 640, L("6 MONTHS LATER", "หกเดือนต่อมา"), 60, WHITE); s.pop(m6, t6 - 0.1, 0.4, 0.6)
    floor(s, t6)
    sp = spot_cone(s, 540, 700); s.fade(sp, t6 + 0.3, 0.5)
    f = fig(s, 540, 0.9, GOLDC); s.fade(f, t6 + 0.4)
    for k, (en, th, we, wt) in enumerate([("STRONGER", "แข็งแรงขึ้น", "stronger", "แข็งแรง"), ("CALMER", "นิ่งขึ้น", "calmer", "นิ่งขึ้น"),
                                          ("NEW SKILL", "ทักษะใหม่", "skill", "ทักษะใหม่")]):
        x, y = ((230, 820), (850, 820), (850, 960))[k]
        n = note_chip(s, x, y, 230, en, th, GOLDC, 24)
        s.pop(n, FWs("reveal", we, wt) - 0.1, 0.3, 0.5)
    tw_ = FWs("reveal", "word", "สักคำ")
    zw = note_chip(s, 230, 960, 230, "WORDS SAID: 0", "พูดไป: 0 คำ", WHITE, 22); s.pop(zw, tw_ - 0.2, 0.3, 0.5)

    # 3  most announce first; telling feels like progress -> reward before the work
    o, c = K("belief") - 0.1, K("question") - 0.1
    s = S(o, c)
    hd = ftxt(s, 540, TOP_Y + 10, "MOST PEOPLE ANNOUNCE THE PLAN", "คนส่วนใหญ่ประกาศแผนก่อน", 32, LBL); s.fade(hd, o + 0.15)
    ph = phone(s, 540, 800, 260, 380); s.fade(ph, o + 0.4)
    pt = txt(s, 540, 700, "“STARTING MY NEW LIFE!”", "“เริ่มชีวิตใหม่แล้ว!”", 20, WHITE); s.fade(pt, o + 0.6)
    tp = FWs("proof", "progress", "ก้าวหน้า")
    for k in range(5):
        h = heart(s, 470 + 35 * k, 820 - 25 * (k % 2), 16, RED); s.pop(h, tp - 0.4 + 0.12 * k, 0.3, 0.3)
    tr = FWs("proof", "reward", "รางวัล")
    r1 = fpill(s, 540, 1060, "REWARD → BEFORE THE WORK", "รางวัล → มาก่อนลงมือ", RED, WHITE, 30); s.pop(r1, tr - 0.2, 0.4, 0.6)

    # 4  what do you do with six months? body / skills / habits
    o, c = K("question") - 0.1, K("wrong") - 0.1
    s = S(o, c)
    ask(s, o + 0.1, "WHAT DO YOU DO WITH 6 MONTHS?", "หกเดือนต้องทำอะไร?")
    cols = [("BODY", "ร่างกาย", "TRAIN 3×/WEEK", "สัปดาห์ละ 3 วัน", "Body", "ร่างกาย"), ("SKILLS", "ทักษะ", "1 HOUR / DAY", "วันละชั่วโมง", "Skills", "ทักษะ"),
            ("HABITS", "นิสัย", "SLEEP · FOOD · PHONE", "นอน · อาหาร · มือถือ", "Habits", "นิสัย")]
    for k, (h1, h2, b1, b2, we, wt) in enumerate(cols):
        x = 220 + 320 * k; t = FWs("answer", we, wt)
        cd = card(s, x, 850, 280, 330, GOLDC if k == 1 else LINE); s.fade(cd, t - 0.2)
        hh = txt(s, x, 740, h1, h2, 30, GOLDC); s.fade(hh, t - 0.1)
        bb = ftxt(s, x, 860, b1, b2, 22, WHITE, maxw=250); s.fade(bb, t + 0.3)

    # 5  where most go wrong: post on day one, quietly stop on day twelve
    o, c = K("wrong") - 0.1, K("challenge") - 0.1
    s = S(o, c)
    wrong_hdr(s, o + 0.15)
    cells = grid_cells(s, 540, 860, 15, 1, 46, 10)
    show_cells(s, cells, o + 0.3)
    t1 = FWs("wrong", "day", "วันแรก")
    fill_cells(s, cells, t1, 0.12, GOLDC, 46, 11)
    d1 = note_chip(s, 540 - 56 * 7, 760, 200, "DAY 1: POSTED", "วันที่ 1: โพสต์", GOLDC, 20); s.pop(d1, t1, 0.3, 0.5)
    t12 = FWs("wrong", "twelve", "สิบสอง")
    d12 = note_chip(s, 540 - 56 * 7 + 56 * 11, 960, 220, "DAY 12: STOPPED", "วันที่ 12: เงียบหาย", RED, 20); s.pop(d12, t12 - 0.1, 0.3, 0.5)
    mark_x(s, 540 - 56 * 7 + 56 * 11, 860, t12, 20)

    # 6  start today, keep it to yourself; comment the number six
    o, c = K("challenge") - 0.1, K("close") - 0.1
    s = challenge_scene(o, c, "START TODAY", "เริ่มวันนี้", "6", "6")
    lk = fpill(s, 540, 740, "KEEP IT TO YOURSELF", "เก็บไว้คนเดียว", WHITE, "#111", 32); s.pop(lk, FWs("challenge", "yourself", "คนเดียว") - 0.3, 0.4, 0.6)
    sh = big(s, 540, 940, "· · ·", 90, GOLDC); s.pop(sh, o + 0.5, 0.4, 0.5)

    # 7  stop announcing; let the results talk
    close_scene(K("close") - 0.1, K("order") - 0.05, "STOP ANNOUNCING.", "เลิกประกาศ", "LET THE RESULTS TALK.", "ให้ผลลัพธ์พูดแทน")

    outro(K("order") - 0.05)
