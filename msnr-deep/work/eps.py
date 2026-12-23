"""MSNR DEEP DIVE: 12 one-topic episodes, English and Thai (December 2026).
Facts come from briefs/msnr-deep/RESEARCH.md (branch claude/adoring-clarke-npzs6n). Definitions only; every script is in
our own words. Education only: stops and targets are examples, no win rates, no signals.
Every script uses the same marks, so one scene template (deep.py) fits all:
hook def def2 valid invalid fresh unfresh use stop target m1 m2 m3 disagree d2 pick recap next order dont follow
"""

OUT_EN = "[order] Order the market. [dont] Don't let the market order you. [follow] Follow for the next part."
OUT_EN_LAST = "[order] Order the market. [dont] Don't let the market order you. [follow] Follow for more."
OUT_TH = "[order] Order the market. [dont] อย่าให้ตลาดเป็นฝ่ายสั่งคุณ [follow] กดติดตามไว้นะครับ"

# candle shorthands (open, high, low, close) in a 0-100 price box
def _mir(cs): return [(100 - o, 100 - l, 100 - h, 100 - c) for o, h, l, c in cs]

# generic "wick vs body close" pair for a resistance level at 60 (mirror for support)
WB_RES = dict(lvl=60,
              a=[(40, 50, 38, 48), (48, 68, 46, 56), (56, 58, 40, 42)], ra=(1, 68),          # wick pokes through
              b=[(40, 50, 38, 48), (48, 76, 46, 72), (72, 80, 68, 78)], rb=(1, 72))          # body closes above
WB_SUP = dict(lvl=40, a=_mir(WB_RES["a"]), ra=(1, 32), b=_mir(WB_RES["b"]), rb=(1, 28))

EPS = {
# ---------------------------------------------------------------------------------------------------------------- 1
1: dict(
    title="CLASSIC A", sub=("RESISTANCE · DRAWN RIGHT", "แนวต้าน · ลากให้ถูก"), cover=("CLASSIC A", "WHERE TO DRAW IT", "CLASSIC A", "ลากตรงไหน?"),
    nxt=("CLASSIC V", "CLASSIC V"),
    en="""[hook] Most traders draw the Classic A level in the wrong place. Here is the exact rule.
[def] A Classic A is a peak on the close line. On candles, a bullish candle is followed by a bearish one. [def2] The level is the close of the bullish candle. Not the wick. One exact price, not a zone.
[valid] It counts when price clearly moves into the turn and clearly away from it. [invalid] A wick through it is only a touch. Only a body close above breaks it, and then it becomes an RBS.
[fresh] A fresh A has never been touched by a wick since it formed. [unfresh] Once a wick reaches it, it is unfresh, and most traders stop using it.
[use] How is it used? The higher timeframe storyline points down, price comes back to a fresh A, and you wait for confirmation on a lower timeframe. [stop] An example stop sits beyond the wick tip of the turn, [target] and an example target is the next fresh level below.
[m1] Common mistakes: drawing it at the wick, [m2] turning one price into a wide zone, [m3] and selling the first touch with no confirmation.
[disagree] Teachers disagree on the stop. One puts it beyond the wick plus the spread. [d2] Another uses the lower timeframe extreme plus a small buffer. [pick] Pick one rule and keep it. No source shows a tested win rate.
[recap] Save this. Close of the bullish candle. Fresh until a wick touches it. A body close above flips it. [next] Next: the Classic V.
""" + OUT_EN,
    th="""[hook] เทรดเดอร์ส่วนใหญ่ ลากเส้นคลาสสิก เอ ผิดที่ มาดูกฎที่ถูกต้องกัน
[def] คลาสสิก เอ คือยอดบนกราฟเส้นราคาปิด บนแท่งเทียน คือแท่งขาขึ้น ตามด้วยแท่งขาลง [def2] ระดับอยู่ที่ราคาปิดของแท่งขาขึ้น ไม่ใช่ไส้เทียน เป็นราคาเดียว ไม่ใช่โซน
[valid] จะนับได้ เมื่อราคาวิ่งเข้าจุดกลับตัวชัดเจน และวิ่งออกชัดเจน [invalid] ไส้เทียนที่ทะลุขึ้นไป เป็นแค่การแตะ ต้องมีเนื้อเทียนปิดเหนือเท่านั้นถึงจะเบรก แล้วมันจะกลายเป็น อาร์ บี เอส
[fresh] คลาสสิก เอ ที่ยังเฟรช คือยังไม่เคยมีไส้เทียนมาแตะเลย [unfresh] พอไส้เทียนแตะแล้ว มันจะอันเฟรช และเทรดเดอร์ส่วนใหญ่จะเลิกใช้
[use] ใช้ยังไง? สตอรี่ไลน์ไทม์เฟรมใหญ่ชี้ลง ราคากลับมาที่คลาสสิก เอ ที่ยังเฟรช แล้วรอสัญญาณยืนยันในไทม์เฟรมเล็ก [stop] ตัวอย่างจุดตัดขาดทุน อยู่เลยปลายไส้เทียนของจุดกลับตัว [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไปด้านล่าง
[m1] ข้อผิดพลาดที่เจอบ่อย คือลากเส้นที่ไส้เทียน [m2] ขยายราคาเดียวให้เป็นโซนกว้าง [m3] และเข้าขายตั้งแต่แตะครั้งแรก โดยไม่รอสัญญาณยืนยัน
[disagree] เรื่องจุดตัดขาดทุน แต่ละคนสอนไม่เหมือนกัน บางคนวางเลยไส้เทียน บวกสเปรด [d2] บางคนใช้จุดสุดของไทม์เฟรมเล็ก บวกระยะเผื่อนิดหน่อย [pick] เลือกกฎเดียว แล้วใช้ให้สม่ำเสมอ ไม่มีแหล่งไหนแสดงวินเรทที่ผ่านการทดสอบ
[recap] เซฟไว้เลย ราคาปิดของแท่งขาขึ้น เฟรชจนกว่าไส้เทียนจะแตะ เนื้อเทียนปิดเหนือคือพลิกบทบาท [next] ตอนต่อไป คลาสสิก วี
""" + OUT_TH,
    hero=dict(pts=[(0, 0.15), (0.3, 0.55), (0.5, 0.85), (0.7, 0.45), (1, 0.2)], lvl=0.8, txt="A LEVEL"),
    defn=dict(kind="candles", cs=[(30, 52, 28, 50), (50, 74, 48, 66), (66, 70, 44, 46), (46, 48, 30, 32)], lvl=66,
              ring=(1, 66), x=(1, 74), xt=("NOT THE WICK", "ไม่ใช่ไส้เทียน"), lt=("LEVEL = CLOSE OF BULLISH CANDLE", "LEVEL = CLOSE แท่งขาขึ้น")),
    valid=dict(kind="wb", res=True, ta=("WICK = TOUCH ONLY", "WICK = แค่แตะ"), tb=("BODY CLOSE = BREAK → RBS", "BODY ปิดเหนือ = เบรก → RBS")),
    fresh=dict(res=True),
    use=dict(kind="chart", dir=-1, lv="FRESH A"),
    mist=[("DRAWING IT AT THE WICK", "ลากเส้นที่ไส้เทียน"), ("ONE PRICE → A WIDE ZONE", "ราคาเดียว → โซนกว้าง"), ("SELLING THE TOUCH, NO CONFIRMATION", "เข้าขายตอนแตะ ไม่รอยืนยัน")],
    dis=[("STOP: BEYOND THE WICK + SPREAD", "SL: เลยไส้เทียน + สเปรด"), ("STOP: LOWER-TF EXTREME + BUFFER", "SL: จุดสุด TF เล็ก + ระยะเผื่อ")],
    recap=[("CLOSE OF THE BULLISH CANDLE", "CLOSE ของแท่งขาขึ้น"), ("FRESH UNTIL A WICK TOUCHES", "เฟรช จนกว่าไส้เทียนจะแตะ"), ("BODY CLOSE ABOVE = FLIP (RBS)", "BODY ปิดเหนือ = พลิก (RBS)")],
    caps=dict(hook=("WHERE DOES THE A LEVEL GO?", "คลาสสิก A ลากตรงไหน?"), defn=("BULLISH, THEN BEARISH", "แท่งขึ้น แล้วแท่งลง"), def2=("THE CLOSE. ONE PRICE.", "ราคาปิด ราคาเดียว"),
              valid=("A CLEAR MOVE IN AND OUT", "เข้าชัด ออกชัด"), invalid=("ONLY A BODY CLOSE BREAKS IT", "เบรกได้ด้วย BODY CLOSE เท่านั้น"),
              fresh=("NO WICK HAS TOUCHED IT", "ยังไม่มีไส้เทียนแตะ"), unfresh=("ONE WICK TOUCH = UNFRESH", "ไส้เทียนแตะ = อันเฟรช"),
              use=("STORYLINE → FRESH A → CONFIRM", "สตอรี่ไลน์ → A เฟรช → ยืนยัน"), stop=("EXAMPLE STOP: BEYOND THE WICK", "ตัวอย่าง SL: เลยไส้เทียน"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 2
2: dict(
    title="CLASSIC V", sub=("SUPPORT · DRAWN RIGHT", "แนวรับ · ลากให้ถูก"), cover=("CLASSIC V", "WHERE TO DRAW IT", "CLASSIC V", "ลากตรงไหน?"),
    nxt=("THE GAP LEVEL", "GAP LEVEL"),
    en="""[hook] The Classic V is the mirror of the Classic A, and the same mistakes catch traders on both sides.
[def] A Classic V is a dip on the close line. On candles, a bearish candle is followed by a bullish one. [def2] The level is the close of the bearish candle. Not the low of the wick. One exact price.
[valid] It counts when price clearly drops into the turn and clearly lifts away. [invalid] A wick below it is only a touch. Only a body close below breaks it, and then it becomes an SBR.
[fresh] A fresh V has not been reached by any wick since it formed. [unfresh] The first wick that tags it makes it unfresh.
[use] In use: the higher timeframe storyline points up, price drops back into a fresh V, and you wait for confirmation on a lower timeframe. [stop] An example stop goes below the wick of the turn, [target] and an example target is the next fresh level above.
[m1] Mistakes: drawing it at the lowest wick, [m2] buying a V that was already tagged, [m3] and buying against a storyline that points down.
[disagree] Teachers disagree on unfresh levels. Some say no new trade. [d2] Others say weaker, but still alive. [pick] Choose one rule and stick to it. No tested win rate backs either one.
[recap] Save this. Close of the bearish candle. Fresh until a wick tags it. A body close below flips it to an SBR. [next] Next: the gap level.
""" + OUT_EN,
    th="""[hook] คลาสสิก วี คือภาพกลับด้านของคลาสสิก เอ และความผิดพลาดแบบเดิม ก็เกิดได้ทั้งสองฝั่ง
[def] คลาสสิก วี คือจุดต่ำบนกราฟเส้นราคาปิด บนแท่งเทียน คือแท่งขาลง ตามด้วยแท่งขาขึ้น [def2] ระดับอยู่ที่ราคาปิดของแท่งขาลง ไม่ใช่ปลายไส้ด้านล่าง เป็นราคาเดียว
[valid] จะนับได้ เมื่อราคาลงมาที่จุดกลับตัวชัดเจน และเด้งออกชัดเจน [invalid] ไส้เทียนที่ทะลุลงไป เป็นแค่การแตะ ต้องมีเนื้อเทียนปิดต่ำกว่าถึงจะเบรก แล้วมันจะกลายเป็น เอส บี อาร์
[fresh] คลาสสิก วี ที่ยังเฟรช คือยังไม่มีไส้เทียนลงมาแตะเลย [unfresh] ไส้เทียนแรกที่แตะ จะทำให้มันอันเฟรช
[use] ใช้ยังไง? สตอรี่ไลน์ไทม์เฟรมใหญ่ชี้ขึ้น ราคาย่อลงมาที่คลาสสิก วี ที่ยังเฟรช แล้วรอสัญญาณยืนยันในไทม์เฟรมเล็ก [stop] ตัวอย่างจุดตัดขาดทุน อยู่ใต้ไส้เทียนของจุดกลับตัว [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไปด้านบน
[m1] ข้อผิดพลาด คือลากเส้นที่ไส้ต่ำสุด [m2] ซื้อที่วีที่โดนแตะไปแล้ว [m3] และซื้อสวนสตอรี่ไลน์ที่ชี้ลง
[disagree] เรื่องระดับที่อันเฟรช แต่ละคนสอนต่างกัน บางคนบอกว่าห้ามเปิดเทรดใหม่ [d2] บางคนบอกว่าแค่อ่อนลง แต่ยังใช้ได้ [pick] เลือกกฎเดียวแล้วยึดไว้ ไม่มีวินเรทที่ผ่านการทดสอบรองรับทั้งสองแบบ
[recap] เซฟไว้เลย ราคาปิดของแท่งขาลง เฟรชจนกว่าไส้เทียนจะแตะ เนื้อเทียนปิดต่ำกว่า คือพลิกเป็น เอส บี อาร์ [next] ตอนต่อไป แก๊ป เลเวล
""" + OUT_TH,
    hero=dict(pts=[(0, 0.85), (0.3, 0.45), (0.5, 0.15), (0.7, 0.55), (1, 0.8)], lvl=0.2, txt="V LEVEL"),
    defn=dict(kind="candles", cs=_mir([(30, 52, 28, 50), (50, 74, 48, 66), (66, 70, 44, 46), (46, 48, 30, 32)]), lvl=34,
              ring=(1, 34), x=(1, 26), xt=("NOT THE WICK", "ไม่ใช่ไส้เทียน"), lt=("LEVEL = CLOSE OF BEARISH CANDLE", "LEVEL = CLOSE แท่งขาลง")),
    valid=dict(kind="wb", res=False, ta=("WICK = TOUCH ONLY", "WICK = แค่แตะ"), tb=("BODY CLOSE = BREAK → SBR", "BODY ปิดต่ำกว่า = เบรก → SBR")),
    fresh=dict(res=False),
    use=dict(kind="chart", dir=1, lv="FRESH V"),
    mist=[("DRAWING IT AT THE LOWEST WICK", "ลากเส้นที่ไส้ต่ำสุด"), ("BUYING A V ALREADY TAGGED", "ซื้อที่ V ที่โดนแตะแล้ว"), ("BUYING AGAINST THE STORYLINE", "ซื้อสวนสตอรี่ไลน์")],
    dis=[("UNFRESH: NO NEW TRADE", "อันเฟรช: ไม่เปิดเทรดใหม่"), ("UNFRESH: WEAKER, STILL ALIVE", "อันเฟรช: อ่อนลง แต่ยังใช้ได้")],
    recap=[("CLOSE OF THE BEARISH CANDLE", "CLOSE ของแท่งขาลง"), ("FRESH UNTIL A WICK TAGS IT", "เฟรช จนกว่าไส้เทียนจะแตะ"), ("BODY CLOSE BELOW = SBR", "BODY ปิดต่ำกว่า = SBR")],
    caps=dict(hook=("THE MIRROR OF THE A", "ภาพกลับด้านของ A"), defn=("BEARISH, THEN BULLISH", "แท่งลง แล้วแท่งขึ้น"), def2=("THE CLOSE, NOT THE LOW", "ราคาปิด ไม่ใช่ไส้ล่าง"),
              valid=("A CLEAR DROP AND LIFT", "ลงชัด เด้งชัด"), invalid=("ONLY A BODY CLOSE BREAKS IT", "เบรกได้ด้วย BODY CLOSE เท่านั้น"),
              fresh=("NO WICK HAS REACHED IT", "ยังไม่มีไส้เทียนแตะ"), unfresh=("FIRST WICK TAG = UNFRESH", "ไส้แรกที่แตะ = อันเฟรช"),
              use=("STORYLINE UP → FRESH V → CONFIRM", "สตอรี่ไลน์ขึ้น → V เฟรช → ยืนยัน"), stop=("EXAMPLE STOP: BELOW THE WICK", "ตัวอย่าง SL: ใต้ไส้เทียน"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 3
3: dict(
    title="GAP LEVEL", sub=("THREE DEFINITIONS · PICK ONE", "สามนิยาม · เลือกหนึ่ง"), cover=("GAP LEVEL", "3 DEFINITIONS", "GAP LEVEL", "มี 3 นิยาม"),
    nxt=("THE OCL", "OCL"),
    en="""[hook] The gap level confuses traders, because teachers define it in three different ways.
[def] Version one: two candles of the same colour, where the first close and the second open are different prices. [def2] Version two: any candle that opens away from the last close, and that last close is the level. Version three: the first close equals the second open, and some only count it when the second candle opens away, like at the weekly open.
[valid] Whichever version you use, a body close back through the level cancels it. [invalid] A wick through it is only a touch.
[fresh] Fresh means no wick has come back to it yet. [unfresh] In one popular indicator, the second candle opening at the level does not make it unfresh. Only a later touch does.
[use] In use: follow the storyline, let price return to a fresh gap level, then look for confirmation lower down. [stop] An example stop sits beyond the reaction wick, [target] and an example target is the next fresh level.
[m1] Mistakes: mixing two definitions on one chart, [m2] marking every tiny gap on a low timeframe, [m3] and trading it against the storyline.
[disagree] So which version is right? [d2] There is no tested answer. Each teacher simply defines it differently. [pick] Pick one definition, write it down, and use only that one.
[recap] Save this. Three definitions. A body close through cancels it. Pick one and keep it. [next] Next: the OCL.
""" + OUT_EN,
    th="""[hook] แก๊ป เลเวล ทำให้หลายคนสับสน เพราะแต่ละคนสอนนิยามไว้ถึงสามแบบ
[def] แบบที่หนึ่ง แท่งเทียนสีเดียวกันสองแท่ง ที่ราคาปิดแท่งแรก กับราคาเปิดแท่งที่สอง ไม่ใช่ราคาเดียวกัน [def2] แบบที่สอง แท่งไหนก็ได้ที่เปิดห่างจากราคาปิดก่อนหน้า ราคาปิดนั้นคือระดับ แบบที่สาม ราคาปิดแท่งแรกเท่ากับราคาเปิดแท่งที่สอง และบางคนจะนับก็ต่อเมื่อแท่งที่สองเปิดห่างออกไป เช่นตอนเปิดสัปดาห์
[valid] ไม่ว่าจะใช้แบบไหน ถ้าเนื้อเทียนปิดย้อนผ่านระดับ ถือว่ายกเลิก [invalid] ส่วนไส้เทียนที่ทะลุ เป็นแค่การแตะ
[fresh] เฟรช คือยังไม่มีไส้เทียนย้อนกลับมาแตะ [unfresh] ในอินดิเคเตอร์ยอดนิยมตัวหนึ่ง แท่งที่สองที่เปิดตรงระดับ ไม่ได้ทำให้อันเฟรช ต้องเป็นการแตะทีหลังเท่านั้น
[use] ใช้ยังไง? ตามสตอรี่ไลน์ รอราคากลับมาที่แก๊ป เลเวล ที่ยังเฟรช แล้วหาสัญญาณยืนยันในไทม์เฟรมเล็ก [stop] ตัวอย่างจุดตัดขาดทุน อยู่เลยไส้เทียนที่เด้ง [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไป
[m1] ข้อผิดพลาด คือใช้สองนิยามปนกันบนกราฟเดียว [m2] มาร์คทุกแก๊ปเล็กๆ ในไทม์เฟรมต่ำ [m3] และเทรดสวนสตอรี่ไลน์
[disagree] แล้วแบบไหนถูก? [d2] ไม่มีคำตอบที่ผ่านการทดสอบ แต่ละคนแค่นิยามต่างกัน [pick] เลือกนิยามเดียว จดไว้ แล้วใช้แค่แบบนั้น
[recap] เซฟไว้เลย มีสามนิยาม เนื้อเทียนปิดย้อนผ่านคือยกเลิก เลือกแบบเดียวแล้วยึดไว้ [next] ตอนต่อไป โอซีแอล
""" + OUT_TH,
    hero=dict(pts=[(0, 0.1), (0.25, 0.35), (0.42, 0.42), (0.5, 0.62), (0.75, 0.75), (1, 0.9)], lvl=0.45, txt="GAP LEVEL"),
    defn=dict(kind="candles", cs=[(30, 52, 28, 50), (56, 76, 54, 74), (74, 86, 72, 84)], lvl=50, band=(50, 56),
              ring=(0, 50), lt=("CLOSE 1 ≠ OPEN 2", "CLOSE 1 ≠ OPEN 2"), t2=("V2: OPENS AWAY · V3: CLOSE = OPEN", "V2: เปิดห่าง · V3: CLOSE = OPEN")),
    valid=dict(kind="wb", res=False, ta=("WICK THROUGH = TOUCH", "WICK ทะลุ = แค่แตะ"), tb=("BODY CLOSE THROUGH = CANCELLED", "BODY ปิดผ่าน = ยกเลิก")),
    fresh=dict(res=False),
    use=dict(kind="chart", dir=1, lv="FRESH GAP"),
    mist=[("TWO DEFINITIONS ON ONE CHART", "สองนิยามปนบนกราฟเดียว"), ("EVERY TINY GAP ON A LOW TF", "ทุกแก๊ปเล็กใน TF ต่ำ"), ("TRADING AGAINST THE STORYLINE", "เทรดสวนสตอรี่ไลน์")],
    dis=[("V1: CLOSE 1 ≠ OPEN 2", "V1: CLOSE 1 ≠ OPEN 2"), ("V2: OPENS AWAY FROM LAST CLOSE", "V2: เปิดห่างจาก CLOSE ก่อนหน้า"), ("V3: CLOSE 1 = OPEN 2", "V3: CLOSE 1 = OPEN 2")],
    recap=[("THREE DEFINITIONS EXIST", "มีสามนิยาม"), ("BODY CLOSE THROUGH = CANCELLED", "BODY ปิดผ่าน = ยกเลิก"), ("PICK ONE, KEEP IT", "เลือกหนึ่ง แล้วยึดไว้")],
    caps=dict(hook=("THREE DEFINITIONS", "นิยามสามแบบ"), defn=("V1: SAME COLOUR, PRICES DIFFER", "V1: สีเดียวกัน ราคาไม่ตรงกัน"), def2=("V2 AND V3", "แบบที่ 2 และ 3"),
              valid=("BODY CLOSE THROUGH CANCELS IT", "BODY ปิดผ่าน = ยกเลิก"), invalid=("A WICK IS ONLY A TOUCH", "ไส้เทียน = แค่แตะ"),
              fresh=("NO WICK BACK YET", "ยังไม่มีไส้เทียนย้อนมา"), unfresh=("CANDLE 2'S OPEN DOESN'T COUNT", "OPEN แท่งที่ 2 ไม่นับ"),
              use=("STORYLINE → FRESH GAP → CONFIRM", "สตอรี่ไลน์ → GAP เฟรช → ยืนยัน"), stop=("EXAMPLE STOP: BEYOND THE WICK", "ตัวอย่าง SL: เลยไส้เทียน"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 4
4: dict(
    title="OCL", sub=("OPEN-CLOSE LEVEL", "OPEN-CLOSE LEVEL"), cover=("OCL", "TWO DEFINITIONS", "OCL", "มี 2 นิยาม"),
    nxt=("THE RBS", "RBS"),
    en="""[hook] OCL stands for open close level, and two teachers can mean two different things by it.
[def] Definition one: in a strong run of candles of one colour, the level is the close of the first candle in the run. [def2] Definition two: a pair of same colour candles, where the first close and the second open form the level. Two bearish candles make resistance, and two bullish candles make support.
[valid] It counts when the run away from it is strong and clear. [invalid] It is cancelled once a candle body closes back through it.
[fresh] Like every MSNR level, it is fresh until a wick returns to it. [unfresh] After that first touch, it is unfresh.
[use] In use: the storyline sets the direction, price returns to a fresh OCL, and you wait for confirmation. [stop] An example stop goes beyond the reaction wick, [target] and an example target is the next fresh opposite level.
[m1] Mistakes: confusing it with a gap level. The gap is about the open jumping away; the OCL is about the run. [m2] Marking it inside a slow, choppy move, [m3] and ignoring a body close that cancelled it.
[disagree] Teachers disagree on which candle sets the level: the first close of a run, [d2] or the close and open of a pair. [pick] Both are in use. Choose one and stay consistent.
[recap] Save this. A same colour run or pair. Fresh until a wick returns. A body close through cancels it. [next] Next: the RBS.
""" + OUT_EN,
    th="""[hook] โอซีแอล ย่อมาจาก โอเพ่น โคลส เลเวล และสองคนอาจหมายถึงคนละอย่างกัน
[def] นิยามที่หนึ่ง ในช่วงที่แท่งสีเดียวกันวิ่งแรงต่อเนื่อง ระดับคือราคาปิดของแท่งแรกในช่วงนั้น [def2] นิยามที่สอง แท่งสีเดียวกันหนึ่งคู่ ราคาปิดแท่งแรกกับราคาเปิดแท่งที่สอง คือระดับ แท่งขาลงสองแท่งเป็นแนวต้าน แท่งขาขึ้นสองแท่งเป็นแนวรับ
[valid] จะนับได้ เมื่อราคาวิ่งออกจากระดับแรงและชัด [invalid] และจะยกเลิก เมื่อเนื้อเทียนปิดย้อนผ่านระดับ
[fresh] เหมือนระดับเอ็ม เอส เอ็น อาร์ ทุกตัว มันเฟรชจนกว่าไส้เทียนจะกลับมาแตะ [unfresh] หลังแตะครั้งแรก ก็อันเฟรช
[use] ใช้ยังไง? สตอรี่ไลน์กำหนดทิศทาง ราคากลับมาที่โอซีแอล ที่ยังเฟรช แล้วรอสัญญาณยืนยัน [stop] ตัวอย่างจุดตัดขาดทุน อยู่เลยไส้เทียนที่เด้ง [target] และตัวอย่างเป้าหมาย คือระดับเฟรชฝั่งตรงข้ามถัดไป
[m1] ข้อผิดพลาด คือสับสนกับแก๊ป เลเวล แก๊ปคือราคาเปิดที่กระโดดห่าง ส่วนโอซีแอลคือการวิ่งต่อเนื่อง [m2] มาร์คในช่วงที่ราคาไหลช้าและแกว่ง [m3] และมองข้ามเนื้อเทียนที่ปิดผ่านจนยกเลิกไปแล้ว
[disagree] แต่ละคนสอนต่างกัน ว่าแท่งไหนกำหนดระดับ ราคาปิดแท่งแรกของช่วงวิ่ง [d2] หรือราคาปิดกับราคาเปิดของแท่งคู่ [pick] ทั้งสองแบบมีคนใช้ เลือกแบบเดียวแล้วใช้ให้คงที่
[recap] เซฟไว้เลย แท่งสีเดียวกันวิ่งต่อเนื่องหรือเป็นคู่ เฟรชจนกว่าไส้เทียนจะกลับมา เนื้อเทียนปิดผ่านคือยกเลิก [next] ตอนต่อไป อาร์ บี เอส
""" + OUT_TH,
    hero=dict(pts=[(0, 0.1), (0.2, 0.2), (0.35, 0.3), (0.5, 0.55), (0.65, 0.8), (1, 0.9)], lvl=0.3, txt="OCL"),
    defn=dict(kind="candles", cs=[(20, 40, 18, 38), (38, 56, 36, 54), (54, 72, 52, 70), (70, 88, 68, 86)], lvl=38,
              ring=(0, 38), lt=("V1: FIRST CLOSE OF THE RUN", "V1: CLOSE แท่งแรกของช่วงวิ่ง"), box2=(0, 1), t2=("V2: CLOSE 1 + OPEN 2 OF A PAIR", "V2: CLOSE 1 + OPEN 2 ของแท่งคู่")),
    valid=dict(kind="wb", res=False, ta=("WICK BACK = TOUCH", "WICK ย้อน = แค่แตะ"), tb=("BODY CLOSE THROUGH = CANCELLED", "BODY ปิดผ่าน = ยกเลิก")),
    fresh=dict(res=False),
    use=dict(kind="chart", dir=1, lv="FRESH OCL"),
    mist=[("CONFUSING IT WITH A GAP LEVEL", "สับสนกับ GAP LEVEL"), ("MARKING IT IN A CHOPPY MOVE", "มาร์คในช่วงราคาแกว่ง"), ("IGNORING THE CANCEL CLOSE", "มองข้าม BODY CLOSE ที่ยกเลิก")],
    dis=[("FIRST CLOSE OF A RUN", "CLOSE แท่งแรกของช่วงวิ่ง"), ("CLOSE + OPEN OF A PAIR", "CLOSE + OPEN ของแท่งคู่")],
    recap=[("SAME-COLOUR RUN OR PAIR", "แท่งสีเดียวกัน วิ่งหรือคู่"), ("FRESH UNTIL A WICK RETURNS", "เฟรช จนกว่าไส้เทียนจะกลับมา"), ("BODY CLOSE THROUGH = CANCELLED", "BODY ปิดผ่าน = ยกเลิก")],
    caps=dict(hook=("TWO MEANINGS, ONE NAME", "ชื่อเดียว สองความหมาย"), defn=("V1: FIRST CLOSE OF A STRONG RUN", "V1: CLOSE แรกของช่วงวิ่ง"), def2=("V2: A SAME-COLOUR PAIR", "V2: แท่งสีเดียวกันหนึ่งคู่"),
              valid=("A STRONG, CLEAR RUN", "วิ่งออกแรงและชัด"), invalid=("BODY CLOSE BACK = CANCELLED", "BODY ปิดย้อน = ยกเลิก"),
              fresh=("FRESH UNTIL A WICK RETURNS", "เฟรช จนกว่าไส้เทียนจะกลับมา"), unfresh=("FIRST TOUCH = UNFRESH", "แตะครั้งแรก = อันเฟรช"),
              use=("STORYLINE → FRESH OCL → CONFIRM", "สตอรี่ไลน์ → OCL เฟรช → ยืนยัน"), stop=("EXAMPLE STOP: BEYOND THE WICK", "ตัวอย่าง SL: เลยไส้เทียน"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 5
5: dict(
    title="RBS", sub=("RESISTANCE BECOMES SUPPORT", "แนวต้านกลายเป็นแนวรับ"), cover=("RBS", "WHEN A CEILING FLIPS", "RBS", "แนวต้านพลิกเป็นแนวรับ"),
    nxt=("THE SBR", "SBR"),
    en="""[hook] When resistance breaks, does it really become support? Here is the rule behind the RBS.
[def] RBS means resistance becomes support. Start with an A level. [def2] When a candle body closes above it, the old ceiling becomes a floor.
[valid] The break must be a body close. [invalid] A wick above the level is not a break. Some teachers even want two closes, or a close a set distance beyond it.
[fresh] After the flip, the level counts as fresh again on its new side. [unfresh] So the first retest is the one traders watch. Later retests are weaker.
[use] In use: the storyline points up, price breaks the A level with a body close, then comes back down to retest it. [stop] An example stop sits below the retest wick, [target] and an example target is the next fresh level above.
[m1] Mistakes: calling a wick a break, [m2] buying the third or fourth retest, [m3] and chasing the breakout candle instead of waiting for the retest.
[disagree] Teachers disagree here. One routine says that if price closes through the level you were trading, that setup is gone. [d2] Others treat the flipped level as a brand new retest setup. [pick] Pick one view and keep it.
[recap] Save this. An A level, a body close above, then the first retest. Wicks don't break levels. [next] Next: the SBR.
""" + OUT_EN,
    th="""[hook] แนวต้านที่ถูกเบรก จะกลายเป็นแนวรับจริงไหม? มาดูกฎของ อาร์ บี เอส กัน
[def] อาร์ บี เอส คือแนวต้านกลายเป็นแนวรับ เริ่มจากระดับคลาสสิก เอ [def2] เมื่อเนื้อเทียนปิดเหนือมัน เพดานเดิมจะกลายเป็นพื้น
[valid] การเบรกต้องเป็นเนื้อเทียนปิด [invalid] ไส้เทียนที่ทะลุขึ้นไป ไม่นับว่าเบรก บางคนถึงขั้นต้องการสองแท่งปิด หรือปิดห่างจากระดับตามระยะที่กำหนด
[fresh] หลังพลิกแล้ว ระดับนั้นนับว่าเฟรชอีกครั้งในฝั่งใหม่ [unfresh] รีเทสต์ครั้งแรกจึงเป็นครั้งที่เทรดเดอร์จับตา ครั้งหลังๆ จะอ่อนลง
[use] ใช้ยังไง? สตอรี่ไลน์ชี้ขึ้น ราคาเบรกคลาสสิก เอ ด้วยเนื้อเทียนปิด แล้วย่อกลับมารีเทสต์ [stop] ตัวอย่างจุดตัดขาดทุน อยู่ใต้ไส้เทียนตอนรีเทสต์ [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไปด้านบน
[m1] ข้อผิดพลาด คือเรียกไส้เทียนว่าเบรก [m2] ซื้อตอนรีเทสต์ครั้งที่สามหรือสี่ [m3] และไล่ซื้อแท่งเบรก แทนที่จะรอรีเทสต์
[disagree] ตรงนี้แต่ละคนสอนต่างกัน บางคนบอกว่า ถ้าราคาปิดผ่านระดับที่เราเทรดอยู่ เซ็ตอัพนั้นจบแล้ว [d2] บางคนมองว่าระดับที่พลิก คือเซ็ตอัพรีเทสต์ใหม่ [pick] เลือกมุมมองเดียวแล้วยึดไว้
[recap] เซฟไว้เลย ระดับเอ เนื้อเทียนปิดเหนือ แล้วรอรีเทสต์ครั้งแรก ไส้เทียนไม่ได้เบรกระดับ [next] ตอนต่อไป เอส บี อาร์
""" + OUT_TH,
    hero=dict(pts=[(0, 0.2), (0.2, 0.6), (0.35, 0.3), (0.55, 0.85), (0.7, 0.62), (1, 0.95)], lvl=0.6, txt="RBS"),
    defn=dict(kind="candles", cs=[(40, 62, 38, 60), (60, 64, 44, 46), (46, 50, 36, 40), (40, 58, 38, 56), (56, 76, 54, 72), (72, 74, 61, 70)], lvl=60,
              ring=(0, 60), lt=("A LEVEL", "A LEVEL"), ring2=(4, 72), t2=("BODY CLOSE ABOVE → FLOOR", "BODY ปิดเหนือ → กลายเป็นพื้น")),
    valid=dict(kind="wb", res=True, ta=("WICK ABOVE = NO BREAK", "WICK ทะลุ = ไม่เบรก"), tb=("BODY CLOSE ABOVE = BREAK", "BODY ปิดเหนือ = เบรก")),
    fresh=dict(res=False, ta=("1ST RETEST", "รีเทสต์ครั้งแรก"), tb=("LATER RETESTS: WEAKER", "ครั้งหลัง: อ่อนลง")),
    use=dict(kind="chart", dir=1, lv="RBS", flip=True),
    mist=[("CALLING A WICK A BREAK", "เรียกไส้เทียนว่าเบรก"), ("BUYING THE 3RD OR 4TH RETEST", "ซื้อรีเทสต์ครั้งที่ 3-4"), ("CHASING THE BREAKOUT CANDLE", "ไล่ซื้อแท่งเบรก")],
    dis=[("CLOSED THROUGH: SETUP IS GONE", "ปิดผ่าน: เซ็ตอัพจบแล้ว"), ("FLIPPED: A NEW RETEST SETUP", "พลิกแล้ว: เซ็ตอัพรีเทสต์ใหม่")],
    recap=[("A LEVEL + BODY CLOSE ABOVE", "A LEVEL + BODY ปิดเหนือ"), ("TRADE THE FIRST RETEST", "รอรีเทสต์ครั้งแรก"), ("WICKS DON'T BREAK LEVELS", "ไส้เทียนไม่ได้เบรกระดับ")],
    caps=dict(hook=("DOES BROKEN RESISTANCE HOLD?", "แนวต้านที่เบรก จะรับได้ไหม?"), defn=("START WITH AN A LEVEL", "เริ่มจาก A LEVEL"), def2=("CEILING → FLOOR", "เพดาน → พื้น"),
              valid=("A BODY CLOSE, NOT A WICK", "BODY CLOSE ไม่ใช่ไส้เทียน"), invalid=("SOME WANT TWO CLOSES", "บางคนต้องการ 2 แท่งปิด"),
              fresh=("FRESH AGAIN ON THE NEW SIDE", "เฟรชอีกครั้งในฝั่งใหม่"), unfresh=("THE FIRST RETEST MATTERS", "รีเทสต์ครั้งแรกสำคัญสุด"),
              use=("BREAK → RETEST → CONFIRM", "เบรก → รีเทสต์ → ยืนยัน"), stop=("EXAMPLE STOP: BELOW THE RETEST", "ตัวอย่าง SL: ใต้รีเทสต์"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 6
6: dict(
    title="SBR", sub=("SUPPORT BECOMES RESISTANCE", "แนวรับกลายเป็นแนวต้าน"), cover=("SBR", "WHEN A FLOOR FLIPS", "SBR", "แนวรับพลิกเป็นแนวต้าน"),
    nxt=("THE QUASIMODO", "QUASIMODO"),
    en="""[hook] Support that breaks often turns into resistance. That is the SBR, the mirror of the RBS.
[def] SBR means support becomes resistance. Start with a V level. [def2] When a candle body closes below it, the old floor becomes a ceiling.
[valid] Only a body close counts as a break. [invalid] A wick under the level is just a touch, and the V still holds.
[fresh] After the flip, the SBR is fresh again on its new side. [unfresh] The first retest from below is the one that matters. Once a wick tags it, it is unfresh.
[use] In use: the storyline points down, price breaks the V with a body close, then rallies back up into it. [stop] An example stop goes above the retest wick, [target] and an example target is the next fresh level below.
[m1] Mistakes: shorting a wick that only poked below, [m2] selling a retest that was already used, [m3] and shorting straight into a fresh support just underneath.
[disagree] Teachers disagree on how strong the break must be. One body close, [d2] two closes, or a close a set distance below. [pick] Pick one rule and apply it every time.
[recap] Save this. A V level, a body close below, then the first retest from below. [next] Next: the Quasimodo.
""" + OUT_EN,
    th="""[hook] แนวรับที่ถูกเบรก มักกลายเป็นแนวต้าน นั่นคือ เอส บี อาร์ ภาพกลับด้านของ อาร์ บี เอส
[def] เอส บี อาร์ คือแนวรับกลายเป็นแนวต้าน เริ่มจากระดับคลาสสิก วี [def2] เมื่อเนื้อเทียนปิดต่ำกว่ามัน พื้นเดิมจะกลายเป็นเพดาน
[valid] นับว่าเบรก ก็ต่อเมื่อเนื้อเทียนปิดเท่านั้น [invalid] ไส้เทียนที่จิ้มลงไปใต้ระดับ เป็นแค่การแตะ และวียังยืนอยู่
[fresh] หลังพลิกแล้ว เอส บี อาร์ จะเฟรชอีกครั้งในฝั่งใหม่ [unfresh] รีเทสต์ครั้งแรกจากด้านล่างคือครั้งที่สำคัญ พอไส้เทียนแตะแล้ว ก็อันเฟรช
[use] ใช้ยังไง? สตอรี่ไลน์ชี้ลง ราคาเบรกวีด้วยเนื้อเทียนปิด แล้วเด้งกลับขึ้นมาหาระดับ [stop] ตัวอย่างจุดตัดขาดทุน อยู่เหนือไส้เทียนตอนรีเทสต์ [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไปด้านล่าง
[m1] ข้อผิดพลาด คือเข้าขายเพราะไส้เทียนจิ้มลงไปนิดเดียว [m2] ขายที่รีเทสต์ที่ถูกใช้ไปแล้ว [m3] และเข้าขายทั้งที่มีแนวรับเฟรชอยู่ข้างใต้
[disagree] แต่ละคนสอนต่างกัน ว่าการเบรกต้องแรงแค่ไหน ปิดแท่งเดียว [d2] ปิดสองแท่ง หรือปิดห่างจากระดับตามระยะที่กำหนด [pick] เลือกกฎเดียว แล้วใช้ทุกครั้ง
[recap] เซฟไว้เลย ระดับวี เนื้อเทียนปิดต่ำกว่า แล้วรอรีเทสต์ครั้งแรกจากด้านล่าง [next] ตอนต่อไป ควอซิโมโด
""" + OUT_TH,
    hero=dict(pts=[(0, 0.8), (0.2, 0.4), (0.35, 0.7), (0.55, 0.15), (0.7, 0.38), (1, 0.05)], lvl=0.4, txt="SBR"),
    defn=dict(kind="candles", cs=_mir([(40, 62, 38, 60), (60, 64, 44, 46), (46, 50, 36, 40), (40, 58, 38, 56), (56, 76, 54, 72), (72, 74, 61, 70)]), lvl=40,
              ring=(0, 40), lt=("V LEVEL", "V LEVEL"), ring2=(4, 28), t2=("BODY CLOSE BELOW → CEILING", "BODY ปิดต่ำกว่า → กลายเป็นเพดาน")),
    valid=dict(kind="wb", res=False, ta=("WICK BELOW = JUST A TOUCH", "WICK จิ้มลง = แค่แตะ"), tb=("BODY CLOSE BELOW = BREAK", "BODY ปิดต่ำกว่า = เบรก")),
    fresh=dict(res=True, ta=("1ST RETEST FROM BELOW", "รีเทสต์แรกจากด้านล่าง"), tb=("TAGGED: UNFRESH", "แตะแล้ว: อันเฟรช")),
    use=dict(kind="chart", dir=-1, lv="SBR", flip=True),
    mist=[("SHORTING A WICK POKE", "ขายเพราะไส้เทียนจิ้ม"), ("SELLING A USED RETEST", "ขายรีเทสต์ที่ใช้ไปแล้ว"), ("SHORTING INTO FRESH SUPPORT", "ขายทั้งที่มีแนวรับเฟรชข้างใต้")],
    dis=[("BREAK = ONE BODY CLOSE", "เบรก = ปิด 1 แท่ง"), ("BREAK = TWO CLOSES", "เบรก = ปิด 2 แท่ง"), ("BREAK = CLOSE A SET DISTANCE", "เบรก = ปิดห่างตามระยะ")],
    recap=[("V LEVEL + BODY CLOSE BELOW", "V LEVEL + BODY ปิดต่ำกว่า"), ("FIRST RETEST FROM BELOW", "รีเทสต์แรกจากด้านล่าง"), ("WICKS ARE ONLY TOUCHES", "ไส้เทียน = แค่การแตะ")],
    caps=dict(hook=("THE MIRROR OF THE RBS", "ภาพกลับด้านของ RBS"), defn=("START WITH A V LEVEL", "เริ่มจาก V LEVEL"), def2=("FLOOR → CEILING", "พื้น → เพดาน"),
              valid=("ONLY A BODY CLOSE BREAKS", "เบรกด้วย BODY CLOSE เท่านั้น"), invalid=("A WICK: THE V STILL HOLDS", "ไส้เทียน: V ยังยืน"),
              fresh=("FRESH AGAIN ON THE NEW SIDE", "เฟรชอีกครั้งในฝั่งใหม่"), unfresh=("FIRST RETEST FROM BELOW", "รีเทสต์แรกจากด้านล่าง"),
              use=("BREAK → RALLY BACK → CONFIRM", "เบรก → เด้งกลับ → ยืนยัน"), stop=("EXAMPLE STOP: ABOVE THE RETEST", "ตัวอย่าง SL: เหนือรีเทสต์"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 7
7: dict(
    title="QM / QML", sub=("THE QUASIMODO · TWO MEANINGS", "ควอซิโมโด · สองความหมาย"), cover=("QUASIMODO", "QM vs QML", "QUASIMODO", "QM กับ QML"),
    nxt=("TRENDLINES", "TRENDLINE"),
    en="""[hook] The Quasimodo, or QM, has two meanings, and mixing them up costs traders.
[def] The MSNR version is a role reversal that failed. For a buy QM, a V level forms, then a body closes below it, so it looks like an SBR. [def2] Then a body closes above the A level in between. The flip has failed, and the original V price is now the buy QM level. The sell QM is the mirror.
[valid] It is only valid after both body closes. [invalid] Without the close above the A level, it is just an SBR.
[fresh] The QM level is fresh until price returns to it, [unfresh] and that first return is the one traders wait for.
[use] In use: wait for price to come back to the QM level, then look for confirmation. [stop] Example stops vary: beyond the head, beyond the last high, or beyond the shoulder. [target] An example target is the next fresh opposite level.
[m1] Mistakes: calling it a head and shoulders, which is a different pattern, [m2] entering before the second body close, [m3] and mixing the chart pattern rules with MSNR levels.
[disagree] The chart pattern version is different: higher highs and higher lows, then a lower low, and the right shoulder level is the QML. [d2] Both versions exist. [pick] Say which one you mean, and use only that one.
[recap] Save this. A failed flip. Two body closes. Wait for the first return. [next] Next: trendlines.
""" + OUT_EN,
    th="""[hook] ควอซิโมโด หรือ คิวเอ็ม มีสองความหมาย และถ้าใช้ปนกัน จะพลาดง่าย
[def] แบบเอ็ม เอส เอ็น อาร์ คือการพลิกบทบาทที่ล้มเหลว สำหรับคิวเอ็มฝั่งซื้อ เริ่มจากระดับวี แล้วเนื้อเทียนปิดต่ำกว่า ดูเหมือนเป็น เอส บี อาร์ [def2] จากนั้นเนื้อเทียนปิดเหนือระดับเอที่อยู่ตรงกลาง การพลิกล้มเหลว ราคาวีเดิมจึงกลายเป็นระดับคิวเอ็มฝั่งซื้อ ส่วนฝั่งขายก็กลับด้านกัน
[valid] จะใช้ได้ ต้องครบทั้งสองแท่งปิด [invalid] ถ้าไม่มีแท่งปิดเหนือระดับเอ ก็เป็นแค่ เอส บี อาร์
[fresh] ระดับคิวเอ็มจะเฟรช จนกว่าราคาจะกลับมา [unfresh] และการกลับมาครั้งแรก คือจังหวะที่เทรดเดอร์รอ
[use] ใช้ยังไง? รอราคากลับมาที่ระดับคิวเอ็ม แล้วหาสัญญาณยืนยัน [stop] ตัวอย่างจุดตัดขาดทุนมีหลายแบบ เลยหัว เลยไฮล่าสุด หรือเลยไหล่ [target] และตัวอย่างเป้าหมาย คือระดับเฟรชฝั่งตรงข้ามถัดไป
[m1] ข้อผิดพลาด คือเรียกมันว่าหัวและไหล่ ซึ่งเป็นคนละแพทเทิร์น [m2] เข้าก่อนแท่งปิดที่สอง [m3] และเอากฎของแพทเทิร์นกราฟ มาปนกับระดับเอ็ม เอส เอ็น อาร์
[disagree] แบบแพทเทิร์นกราฟจะต่างออกไป ไฮสูงขึ้น โลว์สูงขึ้น แล้วทำโลว์ต่ำลง ระดับไหล่ขวาคือคิวเอ็มแอล [d2] ทั้งสองแบบมีจริง [pick] บอกให้ชัดว่าหมายถึงแบบไหน แล้วใช้แค่แบบนั้น
[recap] เซฟไว้เลย การพลิกที่ล้มเหลว สองแท่งปิด แล้วรอการกลับมาครั้งแรก [next] ตอนต่อไป เทรนด์ไลน์
""" + OUT_TH,
    hero=dict(pts=[(0, 0.75), (0.15, 0.4), (0.3, 0.65), (0.45, 0.15), (0.65, 0.8), (0.82, 0.42), (1, 0.7)], lvl=0.4, txt="QM"),
    defn=dict(kind="candles", cs=[(60, 62, 38, 40), (40, 58, 38, 56), (56, 66, 54, 64), (64, 66, 48, 50), (50, 52, 30, 32), (32, 50, 30, 48), (48, 70, 46, 68)], lvl=40,
              ring=(0, 40), lt=("V LEVEL → BUY QM", "V LEVEL → BUY QM"), lvl2=64, ring2=(4, 32), ring3=(6, 68), t2=("CLOSE BELOW V, THEN ABOVE A", "ปิดต่ำกว่า V แล้วปิดเหนือ A")),
    valid=dict(kind="custom_qm", ta=("ONE CLOSE: JUST AN SBR", "ปิดแท่งเดียว: แค่ SBR"), tb=("BOTH CLOSES: QM", "ครบสองแท่งปิด: QM")),
    fresh=dict(res=False, ta=("FIRST RETURN", "กลับมาครั้งแรก"), tb=("ALREADY RETURNED: USED", "กลับมาแล้ว: ใช้ไปแล้ว")),
    use=dict(kind="chart", dir=1, lv="BUY QM"),
    mist=[("CALLING IT HEAD & SHOULDERS", "เรียกว่าหัวและไหล่"), ("ENTERING BEFORE CLOSE #2", "เข้าก่อนแท่งปิดที่ 2"), ("MIXING PATTERN + MSNR RULES", "ปนกฎแพทเทิร์นกับ MSNR")],
    dis=[("MSNR: A FAILED FLIP", "MSNR: การพลิกที่ล้มเหลว"), ("PATTERN: HH, HL, THEN LL → QML", "แพทเทิร์น: HH, HL แล้ว LL → QML")],
    recap=[("A FAILED FLIP", "การพลิกที่ล้มเหลว"), ("TWO BODY CLOSES", "สองแท่งปิด"), ("WAIT FOR THE FIRST RETURN", "รอการกลับมาครั้งแรก")],
    caps=dict(hook=("TWO MEANINGS", "สองความหมาย"), defn=("CLOSE BELOW THE V: LOOKS LIKE AN SBR", "ปิดต่ำกว่า V: ดูเหมือน SBR"), def2=("CLOSE ABOVE THE A: THE FLIP FAILED", "ปิดเหนือ A: พลิกไม่สำเร็จ"),
              valid=("BOTH BODY CLOSES NEEDED", "ต้องครบสองแท่งปิด"), invalid=("NO CLOSE ABOVE A = JUST AN SBR", "ไม่ปิดเหนือ A = แค่ SBR"),
              fresh=("FRESH UNTIL PRICE RETURNS", "เฟรช จนกว่าราคาจะกลับมา"), unfresh=("THE FIRST RETURN", "การกลับมาครั้งแรก"),
              use=("RETURN → CONFIRM", "กลับมา → ยืนยัน"), stop=("EXAMPLE STOPS VARY", "ตัวอย่าง SL มีหลายแบบ"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 8
8: dict(
    title="TRENDLINES", sub=("CONFLUENCE · NOT CORE MSNR", "ตัวเสริม · ไม่ใช่แกน MSNR"), cover=("TRENDLINES", "IN MSNR?", "TRENDLINE", "ใช้กับ MSNR ยังไง?"),
    nxt=("THE 50% WICK", "50% WICK"),
    en="""[hook] Trendlines are not part of core MSNR. So why do so many MSNR traders draw them?
[def] Core MSNR levels are horizontal prices. A trendline is an extra layer. [def2] It joins swing points, and it adds weight when it meets a fresh level at the same spot.
[valid] In our own practice, a line needs a touch, a reaction, and then a third touch to count. [invalid] Once a body closes through it, it is broken.
[fresh] The level still does the work. Only use the spot where the trendline meets a fresh level. [unfresh] A trendline crossing an unfresh level adds nothing.
[use] In use: storyline first, then the fresh level, then check whether a trendline crosses it. [stop] An example stop goes beyond the reaction wick, [target] and an example target is the next fresh level.
[m1] Mistakes: trading a trendline on its own, [m2] redrawing the line until it fits, [m3] and treating it as a core MSNR rule.
[disagree] The honest answer: core MSNR sources don't define trendline rules at all. [d2] The three touch rule is our own practice, not a standard. [pick] Use it as confluence, never as the reason.
[recap] Save this. Level first, trendline second. Three touches. A body close breaks it. [next] Next: the fifty percent wick.
""" + OUT_EN,
    th="""[hook] เทรนด์ไลน์ไม่ได้อยู่ในแกนหลักของเอ็ม เอส เอ็น อาร์ แล้วทำไมคนเทรดสายนี้ถึงชอบลากกัน?
[def] ระดับหลักของเอ็ม เอส เอ็น อาร์ เป็นราคาแนวนอน เทรนด์ไลน์คือชั้นเสริม [def2] มันเชื่อมจุดสวิง และเพิ่มน้ำหนัก เมื่อไปบรรจบกับระดับที่ยังเฟรชตรงจุดเดียวกัน
[valid] ในแบบที่เราใช้เอง เส้นต้องมีการแตะ มีการเด้ง แล้วมีการแตะครั้งที่สาม ถึงจะนับ [invalid] ถ้าเนื้อเทียนปิดทะลุ ถือว่าเบรก
[fresh] ตัวที่ทำงานจริงยังเป็นระดับ ใช้เฉพาะจุดที่เทรนด์ไลน์ ตัดกับระดับที่ยังเฟรช [unfresh] เทรนด์ไลน์ที่ตัดกับระดับอันเฟรช ไม่ได้ช่วยอะไร
[use] ใช้ยังไง? สตอรี่ไลน์ก่อน แล้วระดับที่เฟรช แล้วค่อยดูว่ามีเทรนด์ไลน์ตัดผ่านไหม [stop] ตัวอย่างจุดตัดขาดทุน อยู่เลยไส้เทียนที่เด้ง [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไป
[m1] ข้อผิดพลาด คือเทรดเทรนด์ไลน์อย่างเดียว [m2] ลากเส้นใหม่จนกว่าจะพอดี [m3] และคิดว่ามันเป็นกฎหลักของเอ็ม เอส เอ็น อาร์
[disagree] พูดตรงๆ แหล่งข้อมูลหลักของเอ็ม เอส เอ็น อาร์ ไม่ได้กำหนดกฎเทรนด์ไลน์ไว้เลย [d2] กฎการแตะสามครั้ง เป็นวิธีของเราเอง ไม่ใช่มาตรฐาน [pick] ใช้เป็นตัวเสริม ไม่ใช่เหตุผลหลัก
[recap] เซฟไว้เลย ระดับมาก่อน เทรนด์ไลน์ทีหลัง แตะสามครั้ง เนื้อเทียนปิดทะลุคือเบรก [next] ตอนต่อไป ไส้เทียนห้าสิบเปอร์เซ็นต์
""" + OUT_TH,
    hero=dict(pts=[(0, 0.1), (0.15, 0.4), (0.27, 0.25), (0.45, 0.68), (0.57, 0.42), (0.72, 0.8), (0.86, 0.6), (1, 0.9)], lvl=0.6, txt="FRESH LEVEL",
              tline=[(0.0, 0.12), (1, 0.72)]),
    defn=dict(kind="trend"),
    valid=dict(kind="custom_tl", ta=("TOUCH · REACT · 3RD TOUCH", "แตะ · เด้ง · แตะครั้งที่ 3"), tb=("BODY CLOSE THROUGH = BROKEN", "BODY ปิดทะลุ = เบรก")),
    fresh=dict(res=False, ta=("LINE + FRESH LEVEL", "เส้น + ระดับเฟรช"), tb=("LINE + UNFRESH: NOTHING", "เส้น + อันเฟรช: ไม่ช่วย")),
    use=dict(kind="chart", dir=1, lv="FRESH LEVEL", tline=True),
    mist=[("TRADING A TRENDLINE ALONE", "เทรดเทรนด์ไลน์อย่างเดียว"), ("REDRAWING UNTIL IT FITS", "ลากใหม่จนกว่าจะพอดี"), ("CALLING IT CORE MSNR", "คิดว่าเป็นกฎหลัก MSNR")],
    dis=[("CORE MSNR: NO TRENDLINE RULES", "แกน MSNR: ไม่มีกฎเทรนด์ไลน์"), ("3-TOUCH RULE: OUR OWN PRACTICE", "กฎแตะ 3 ครั้ง: วิธีของเราเอง")],
    recap=[("LEVEL FIRST, LINE SECOND", "ระดับก่อน เส้นทีหลัง"), ("THREE TOUCHES TO COUNT", "แตะสามครั้งถึงนับ"), ("BODY CLOSE THROUGH = BROKEN", "BODY ปิดทะลุ = เบรก")],
    caps=dict(hook=("NOT CORE MSNR", "ไม่ใช่แกนหลัก MSNR"), defn=("LEVELS ARE HORIZONTAL", "ระดับเป็นแนวนอน"), def2=("LINE MEETS A FRESH LEVEL", "เส้นตัดกับระดับเฟรช"),
              valid=("OUR RULE: 3 TOUCHES", "กฎของเรา: แตะ 3 ครั้ง"), invalid=("BODY CLOSE THROUGH = BROKEN", "BODY ปิดทะลุ = เบรก"),
              fresh=("THE LEVEL DOES THE WORK", "ระดับคือตัวทำงานจริง"), unfresh=("UNFRESH LEVEL: NO HELP", "ระดับอันเฟรช: ไม่ช่วย"),
              use=("STORYLINE → LEVEL → LINE", "สตอรี่ไลน์ → ระดับ → เส้น"), stop=("EXAMPLE STOP: BEYOND THE WICK", "ตัวอย่าง SL: เลยไส้เทียน"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 9
9: dict(
    title="50% WICK", sub=("CONSEQUENT ENCROACHMENT (CE)", "CONSEQUENT ENCROACHMENT (CE)"), cover=("THE 50% WICK", "CE EXPLAINED", "50% WICK", "CE คืออะไร?"),
    nxt=("STORYLINE & TIMEFRAMES", "STORYLINE & TIMEFRAME"),
    en="""[hook] Why do traders mark the middle of a long wick? It is called the CE, and it does not come from MSNR.
[def] CE means consequent encroachment, an ICT term for the fifty percent point, mainly of a fair value gap. [def2] The wick CE is the middle of a long wick. For an upper wick, halfway between the top of the body and the high. For a lower wick, halfway between the low and the bottom of the body.
[valid] It matters most on long wicks. One tool only counts wicks that are at least half of the candle's range. [invalid] The middle of a short wick means very little.
[fresh] Treat it like a level: fresh until price comes back to it. [unfresh] After the first return, it is used.
[use] In use: traders often watch the higher timeframe wick CE as a reaction point, together with a fresh MSNR level. [stop] An example stop goes beyond the full wick, [target] and an example target is the next fresh level.
[m1] Mistakes: measuring the whole candle instead of just the wick, [m2] marking the CE of every tiny wick, [m3] and calling it core MSNR.
[disagree] Teachers disagree on which wicks count: any long wick, [d2] or only wicks that are at least half of the candle. [pick] Pick one filter and keep it.
[recap] Save this. The middle of the wick, measured from the body. Long wicks only. Borrowed from ICT. [next] Next: storyline and timeframes.
""" + OUT_EN,
    th="""[hook] ทำไมเทรดเดอร์ถึงมาร์คกึ่งกลางของไส้เทียนยาวๆ? มันเรียกว่า ซีอี และไม่ได้มาจากเอ็ม เอส เอ็น อาร์
[def] ซีอี ย่อมาจาก คอนซีเควนท์ เอ็นโครชเมนท์ เป็นคำของไอซีที หมายถึงจุดห้าสิบเปอร์เซ็นต์ ส่วนใหญ่ใช้กับแฟร์แวลู แก๊ป [def2] ซีอีของไส้เทียน คือกึ่งกลางของไส้ยาว ไส้บน คือกึ่งกลางระหว่างขอบบนของเนื้อเทียนกับไฮ ไส้ล่าง คือกึ่งกลางระหว่างโลว์กับขอบล่างของเนื้อเทียน
[valid] มันมีความหมายที่สุดกับไส้ยาว เครื่องมือบางตัวนับเฉพาะไส้ที่ยาวอย่างน้อยครึ่งหนึ่งของทั้งแท่ง [invalid] กึ่งกลางของไส้สั้นๆ แทบไม่มีความหมาย
[fresh] ให้มองเหมือนระดับ เฟรชจนกว่าราคาจะกลับมา [unfresh] หลังกลับมาครั้งแรก ถือว่าใช้ไปแล้ว
[use] ใช้ยังไง? เทรดเดอร์มักดูซีอีของไส้ในไทม์เฟรมใหญ่ เป็นจุดที่ราคาอาจเด้ง ควบคู่กับระดับเอ็ม เอส เอ็น อาร์ ที่ยังเฟรช [stop] ตัวอย่างจุดตัดขาดทุน อยู่เลยปลายไส้ทั้งเส้น [target] และตัวอย่างเป้าหมาย คือระดับเฟรชถัดไป
[m1] ข้อผิดพลาด คือวัดทั้งแท่ง แทนที่จะวัดแค่ไส้ [m2] มาร์คซีอีของไส้เล็กๆ ทุกอัน [m3] และคิดว่ามันเป็นแกนหลักของเอ็ม เอส เอ็น อาร์
[disagree] แต่ละคนสอนต่างกันว่าไส้ไหนนับ ไส้ยาวทุกอัน [d2] หรือเฉพาะไส้ที่ยาวอย่างน้อยครึ่งแท่ง [pick] เลือกตัวกรองเดียว แล้วยึดไว้
[recap] เซฟไว้เลย กึ่งกลางของไส้ วัดจากขอบเนื้อเทียน ใช้กับไส้ยาวเท่านั้น และยืมมาจากไอซีที [next] ตอนต่อไป สตอรี่ไลน์ และไทม์เฟรม
""" + OUT_TH,
    hero=None,
    defn=dict(kind="wick"),
    valid=dict(kind="custom_wick", ta=("LONG WICK ✓", "ไส้ยาว ✓"), tb=("SHORT WICK: LITTLE MEANING", "ไส้สั้น: แทบไม่มีความหมาย")),
    fresh=dict(res=True, ta=("CE NOT RETURNED: FRESH", "ยังไม่กลับมา: เฟรช"), tb=("RETURNED ONCE: USED", "กลับมาแล้ว: ใช้แล้ว")),
    use=dict(kind="chart", dir=-1, lv="HTF WICK CE", ce=True),
    mist=[("MEASURING THE WHOLE CANDLE", "วัดทั้งแท่ง"), ("THE CE OF EVERY TINY WICK", "มาร์ค CE ทุกไส้เล็ก"), ("CALLING IT CORE MSNR", "คิดว่าเป็นแกน MSNR")],
    dis=[("ANY LONG WICK", "ไส้ยาวทุกอัน"), ("ONLY WICKS ≥ 50% OF THE RANGE", "เฉพาะไส้ ≥ 50% ของแท่ง")],
    recap=[("MIDDLE OF THE WICK, FROM THE BODY", "กึ่งกลางไส้ วัดจากเนื้อเทียน"), ("LONG WICKS ONLY", "ไส้ยาวเท่านั้น"), ("BORROWED FROM ICT", "ยืมมาจาก ICT")],
    caps=dict(hook=("THE MIDDLE OF A LONG WICK", "กึ่งกลางของไส้ยาว"), defn=("AN ICT TERM: THE 50% POINT", "คำของ ICT: จุด 50%"), def2=("BODY EDGE → TIP, HALFWAY", "ขอบเนื้อเทียน → ปลายไส้ ครึ่งทาง"),
              valid=("LONG WICKS MATTER MOST", "ไส้ยาวสำคัญที่สุด"), invalid=("SHORT WICK: LITTLE MEANING", "ไส้สั้น: แทบไม่มีความหมาย"),
              fresh=("FRESH UNTIL PRICE RETURNS", "เฟรช จนกว่าราคาจะกลับมา"), unfresh=("FIRST RETURN = USED", "กลับมาครั้งแรก = ใช้แล้ว"),
              use=("HTF WICK CE + FRESH LEVEL", "CE ไส้ TF ใหญ่ + ระดับเฟรช"), stop=("EXAMPLE STOP: BEYOND THE FULL WICK", "ตัวอย่าง SL: เลยปลายไส้"), target=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"))),
# ---------------------------------------------------------------------------------------------------------------- 10
10: dict(
    title="STORYLINE", sub=("AND TIMEFRAMES", "และไทม์เฟรม"), cover=("STORYLINE", "& TIMEFRAMES", "STORYLINE", "และไทม์เฟรม"),
    nxt=("FRESH VS UNFRESH", "FRESH vs UNFRESH"),
    en="""[hook] Many losing MSNR trades are taken at a good level, in the wrong direction. The storyline fixes that.
[def] The storyline is the higher timeframe story: which fresh level price last reacted from, and which fresh level it is heading to. [def2] Ask three questions on the daily or weekly line chart. Where did price last react? Was it confirmed by a body close? Where is it going next? That next fresh level is also the target.
[valid] A reaction counts when a body closes away from the level. [invalid] A wick alone does not confirm the story.
[fresh] The target in the story must be a fresh level. [unfresh] Opposite levels on the next lower timeframe are roadblocks on the way.
[use] Then step down the timeframes. One stack: weekly for the story, daily for the map, four hour for levels, one hour to confirm. [stop] Another: daily for direction, four hour for levels, thirty minutes for the entry. [target] Either way, the target stays the storyline level.
[m1] Mistakes: trading lower timeframe levels against the higher story, [m2] using too many timeframes, [m3] and ignoring the roadblocks.
[disagree] Teachers disagree on the exact stack. [d2] But they agree that the higher timeframe wins, and that levels stacked across timeframes add weight. [pick] Pick one stack and keep it.
[recap] Save this. Three questions. The higher timeframe wins. Respect the roadblocks. [next] Next: fresh versus unfresh.
""" + OUT_EN,
    th="""[hook] เทรดที่แพ้ในสายเอ็ม เอส เอ็น อาร์ หลายครั้ง เข้าถูกระดับ แต่ผิดทิศ สตอรี่ไลน์คือตัวแก้
[def] สตอรี่ไลน์ คือเรื่องราวในไทม์เฟรมใหญ่ ราคาเพิ่งเด้งจากระดับเฟรชไหน และกำลังไปหาระดับเฟรชไหน [def2] ถามสามคำถามบนกราฟเส้นรายวันหรือรายสัปดาห์ ราคาเด้งล่าสุดที่ไหน? ยืนยันด้วยเนื้อเทียนปิดหรือยัง? แล้วกำลังจะไปไหนต่อ? ระดับเฟรชถัดไปนั้น ก็คือเป้าหมายด้วย
[valid] การเด้งจะนับ เมื่อเนื้อเทียนปิดห่างออกจากระดับ [invalid] ไส้เทียนอย่างเดียว ยังไม่ยืนยันเรื่องราว
[fresh] เป้าหมายในสตอรี่ไลน์ ต้องเป็นระดับที่ยังเฟรช [unfresh] ระดับฝั่งตรงข้ามในไทม์เฟรมถัดลงมา คือสิ่งกีดขวางระหว่างทาง
[use] จากนั้นไล่ลงไทม์เฟรม แบบหนึ่ง รายสัปดาห์ดูเรื่องราว รายวันดูแผนที่ สี่ชั่วโมงหาระดับ หนึ่งชั่วโมงหาสัญญาณยืนยัน [stop] อีกแบบ รายวันดูทิศ สี่ชั่วโมงหาระดับ สามสิบนาทีหาจุดเข้า [target] ไม่ว่าแบบไหน เป้าหมายยังเป็นระดับของสตอรี่ไลน์
[m1] ข้อผิดพลาด คือเทรดระดับไทม์เฟรมเล็กสวนเรื่องราวใหญ่ [m2] ใช้ไทม์เฟรมเยอะเกินไป [m3] และมองข้ามสิ่งกีดขวาง
[disagree] แต่ละคนสอนลำดับไทม์เฟรมต่างกัน [d2] แต่เห็นตรงกันว่า ไทม์เฟรมใหญ่ชนะเสมอ และระดับที่ซ้อนกันหลายไทม์เฟรม มีน้ำหนักมากขึ้น [pick] เลือกลำดับเดียว แล้วยึดไว้
[recap] เซฟไว้เลย สามคำถาม ไทม์เฟรมใหญ่ชนะ และเคารพสิ่งกีดขวาง [next] ตอนต่อไป เฟรช กับ อันเฟรช
""" + OUT_TH,
    hero=dict(pts=[(0, 0.2), (0.2, 0.75), (0.35, 0.45), (0.6, 0.55), (0.8, 0.35), (1, 0.15)], lvl=0.75, txt="LAST REACTION"),
    defn=dict(kind="rows", items=[("WHERE DID PRICE LAST REACT?", "ราคาเด้งล่าสุดที่ไหน?"), ("CONFIRMED BY A BODY CLOSE?", "ยืนยันด้วย BODY CLOSE?"), ("WHERE IS IT GOING NEXT?", "จะไปไหนต่อ? (= เป้า)")]),
    valid=dict(kind="wb", res=True, flipcol=True, ta=("WICK ONLY: NOT CONFIRMED", "แค่ไส้: ยังไม่ยืนยัน"), tb=("BODY CLOSES AWAY: CONFIRMED", "BODY ปิดห่าง: ยืนยัน")),
    fresh=dict(kind="road"),
    use=dict(kind="stack"),
    mist=[("LOW-TF LEVELS VS THE HIGH-TF STORY", "ระดับ TF เล็ก สวนเรื่อง TF ใหญ่"), ("TOO MANY TIMEFRAMES", "ใช้ไทม์เฟรมเยอะเกินไป"), ("IGNORING THE ROADBLOCKS", "มองข้ามสิ่งกีดขวาง")],
    dis=[("STACKS DIFFER BY TEACHER", "ลำดับ TF ต่างกันแต่ละคน"), ("ALL AGREE: HIGHER TF WINS", "ทุกคนเห็นตรงกัน: TF ใหญ่ชนะ")],
    recap=[("ASK THE THREE QUESTIONS", "ถามสามคำถาม"), ("THE HIGHER TIMEFRAME WINS", "ไทม์เฟรมใหญ่ชนะ"), ("RESPECT THE ROADBLOCKS", "เคารพสิ่งกีดขวาง")],
    caps=dict(hook=("RIGHT LEVEL, WRONG WAY", "ระดับถูก ทิศผิด"), defn=("THE HIGHER-TIMEFRAME STORY", "เรื่องราวในไทม์เฟรมใหญ่"), def2=("THREE QUESTIONS", "สามคำถาม"),
              valid=("BODY CLOSE AWAY = CONFIRMED", "BODY ปิดห่าง = ยืนยัน"), invalid=("A WICK ALONE IS NOT ENOUGH", "ไส้เทียนอย่างเดียวไม่พอ"),
              fresh=("TARGET = A FRESH LEVEL", "เป้า = ระดับเฟรช"), unfresh=("LOWER-TF OPPOSITE LEVELS = ROADBLOCKS", "ระดับตรงข้าม TF เล็ก = สิ่งกีดขวาง"),
              use=("STACK 1", "แบบที่ 1"), stop=("STACK 2", "แบบที่ 2"), target=("TARGET = STORYLINE LEVEL", "เป้า = ระดับสตอรี่ไลน์"))),
# ---------------------------------------------------------------------------------------------------------------- 11
11: dict(
    title="FRESH", sub=("VS UNFRESH", "กับ อันเฟรช"), cover=("FRESH", "VS UNFRESH", "FRESH", "กับ UNFRESH"),
    nxt=("THE ENTRY ROUTINE", "ENTRY ROUTINE"),
    en="""[hook] Two levels at the same price can be worth very different things. The difference is freshness, and most traders never check it on the lower timeframe.
[def] A level is fresh from the moment it forms until a wick reaches it. [def2] After that touch, it is unfresh. The orders waiting there have been used, so the next reaction is often smaller.
[valid] One teacher adds that a body close through an unfresh level makes it fresh again on the other side. [invalid] Others don't mention that rule at all.
[fresh] So what do you do with an unfresh level? [unfresh] Teachers split into three views.
[use] View one: no new trade on an unfresh level. [stop] View two: it is weaker, but not dead. [target] View three: it is a likely breakout point, not a place to fade.
[m1] Mistakes: calling a level fresh when a wick already tagged it, [m2] forgetting to check the lower timeframe for touches, [m3] and treating an unfresh level like a fresh one.
[disagree] So which view is right? [d2] No source shows tested numbers for any of them. [pick] Pick one view and apply it every time.
[recap] Save this. Fresh until a wick touches it. Unfresh means no trade, weaker, or breakout. Choose one. [next] Next: the full entry routine.
""" + OUT_EN,
    th="""[hook] สองระดับที่ราคาเดียวกัน อาจมีค่าต่างกันมาก ความต่างอยู่ที่ความเฟรช และคนส่วนใหญ่ไม่เคยเช็คมันในไทม์เฟรมเล็กเลย
[def] ระดับจะเฟรช ตั้งแต่ตอนเกิดขึ้น จนกว่าไส้เทียนจะมาแตะ [def2] หลังแตะแล้ว มันจะอันเฟรช ออเดอร์ที่รออยู่ตรงนั้นถูกใช้ไปแล้ว การเด้งครั้งต่อไปจึงมักเล็กลง
[valid] บางคนเสริมว่า ถ้าเนื้อเทียนปิดทะลุระดับที่อันเฟรช มันจะกลับมาเฟรชอีกครั้งในอีกฝั่ง [invalid] บางคนไม่ได้พูดถึงกฎนี้เลย
[fresh] แล้วระดับที่อันเฟรช ควรทำยังไง? [unfresh] ตรงนี้แบ่งเป็นสามมุมมอง
[use] มุมมองที่หนึ่ง ไม่เปิดเทรดใหม่ที่ระดับอันเฟรช [stop] มุมมองที่สอง มันอ่อนลง แต่ยังไม่ตาย [target] มุมมองที่สาม มันคือจุดที่มีโอกาสเบรก ไม่ใช่จุดเทรดสวน
[m1] ข้อผิดพลาด คือนับว่าเฟรช ทั้งที่ไส้เทียนแตะไปแล้ว [m2] ลืมเช็คการแตะในไทม์เฟรมเล็ก [m3] และใช้ระดับอันเฟรชเหมือนระดับเฟรช
[disagree] แล้วมุมมองไหนถูก? [d2] ไม่มีแหล่งไหนแสดงตัวเลขที่ผ่านการทดสอบเลย [pick] เลือกมุมมองเดียว แล้วใช้ทุกครั้ง
[recap] เซฟไว้เลย เฟรชจนกว่าไส้เทียนจะแตะ อันเฟรช คือไม่เทรด อ่อนลง หรือจุดเบรก เลือกแบบเดียว [next] ตอนต่อไป ขั้นตอนเข้าเทรดแบบครบ
""" + OUT_TH,
    hero=dict(pts=[(0, 0.2), (0.25, 0.7), (0.45, 0.35), (0.62, 0.68), (0.8, 0.4), (1, 0.3)], lvl=0.7, txt="TOUCHED?"),
    defn=dict(kind="candles", cs=[(40, 62, 38, 60), (60, 63, 44, 46), (46, 48, 34, 36), (36, 50, 34, 48), (48, 61, 46, 52), (52, 54, 40, 42)], lvl=60,
              ring=(0, 60), lt=("FRESH LEVEL", "ระดับเฟรช"), ring2=(4, 61), red2=True, t2=("WICK TOUCH → UNFRESH", "ไส้เทียนแตะ → อันเฟรช")),
    valid=dict(kind="wb", res=True, ta=("WICK TOUCH: UNFRESH", "ไส้แตะ: อันเฟรช"), tb=("BODY CLOSE THROUGH: FRESH AGAIN?", "BODY ปิดทะลุ: เฟรชอีกครั้ง?")),
    fresh=dict(res=True),
    use=dict(kind="cards", items=[("NO NEW TRADE", "ไม่เปิดเทรดใหม่"), ("WEAKER, NOT DEAD", "อ่อนลง ยังไม่ตาย"), ("LIKELY BREAKOUT", "จุดที่น่าจะเบรก")]),
    mist=[("CALLING A TAGGED LEVEL FRESH", "นับว่าเฟรช ทั้งที่โดนแตะแล้ว"), ("NOT CHECKING THE LOWER TF", "ไม่เช็ค TF เล็ก"), ("UNFRESH TREATED AS FRESH", "ใช้อันเฟรชเหมือนเฟรช")],
    dis=[("THREE VIEWS ON UNFRESH", "สามมุมมองต่ออันเฟรช"), ("NO TESTED NUMBERS FOR ANY", "ไม่มีตัวเลขที่ผ่านการทดสอบ")],
    recap=[("FRESH UNTIL A WICK TOUCHES", "เฟรช จนกว่าไส้เทียนจะแตะ"), ("UNFRESH: NO TRADE / WEAKER / BREAKOUT", "อันเฟรช: ไม่เทรด / อ่อนลง / เบรก"), ("CHOOSE ONE VIEW", "เลือกมุมมองเดียว")],
    caps=dict(hook=("SAME PRICE, DIFFERENT VALUE", "ราคาเดียวกัน ค่าต่างกัน"), defn=("FRESH FROM THE MOMENT IT FORMS", "เฟรชตั้งแต่ตอนเกิด"), def2=("A WICK TOUCH = UNFRESH", "ไส้เทียนแตะ = อันเฟรช"),
              valid=("ONE TEACHER: FRESH AGAIN", "บางคน: กลับมาเฟรช"), invalid=("OTHERS DON'T MENTION IT", "บางคนไม่พูดถึง"),
              fresh=("WHAT ABOUT UNFRESH LEVELS?", "ระดับอันเฟรช ทำยังไง?"), unfresh=("THREE VIEWS", "สามมุมมอง"),
              use=("VIEW 1", "มุมมองที่ 1"), stop=("VIEW 2", "มุมมองที่ 2"), target=("VIEW 3", "มุมมองที่ 3"))),
# ---------------------------------------------------------------------------------------------------------------- 12
12: dict(
    title="THE ROUTINE", sub=("ENTRY · STOP · TARGET", "ENTRY · STOP · TARGET"), cover=("THE ROUTINE", "ENTRY · STOP · TARGET", "ROUTINE", "เข้า · ตัดขาดทุน · เป้า"),
    nxt=None, last=True,
    en="""[hook] A good level is not a trade. Here is the full routine, step by step.
[def] The order never changes: storyline, fresh level, confirmation, entry, stop, target. [def2] The storyline gives the direction. The fresh level gives the place.
[valid] Confirmation has options. A limit order at the fresh four hour level, or an engulfing candle at the level on the one hour or fifteen minute chart, entering at the next open. [invalid] Or the thirty minute turn after a four hour reaction.
[fresh] Then the stop, shown here only as an example: beyond the wick of the reaction. [unfresh] And the target: the next fresh opposite level.
[use] Now filter. One rule wants at least one to two, risk to reward. [stop] Another skips the trade if the target is less than one and a half times the stop. [target] One source also closes a trade if nothing happens within two hundred candles on the thirty minute chart.
[m1] Mistakes: entering before confirmation, [m2] moving the stop further away, [m3] and taking trades with a tiny target.
[disagree] Teachers disagree on the confirmation and the filters. [d2] None of them shows a tested win rate. [pick] Pick one routine, write it down, and follow it the same way every time.
[recap] Save this. Storyline, level, confirmation, entry, stop, target. [next] That completes the MSNR deep dive.
""" + OUT_EN_LAST,
    th="""[hook] ระดับที่ดี ยังไม่ใช่เทรด นี่คือขั้นตอนทั้งหมด ทีละขั้น
[def] ลำดับไม่เคยเปลี่ยน สตอรี่ไลน์ ระดับเฟรช สัญญาณยืนยัน จุดเข้า จุดตัดขาดทุน เป้าหมาย [def2] สตอรี่ไลน์บอกทิศทาง ระดับเฟรชบอกตำแหน่ง
[valid] สัญญาณยืนยันมีหลายแบบ ตั้งลิมิตออเดอร์ที่ระดับเฟรชในสี่ชั่วโมง หรือรอแท่งกลืนกินที่ระดับในหนึ่งชั่วโมงหรือสิบห้านาที แล้วเข้าที่ราคาเปิดแท่งถัดไป [invalid] หรือรอจุดกลับตัวในสามสิบนาที หลังราคาเด้งในสี่ชั่วโมง
[fresh] ต่อมาคือจุดตัดขาดทุน ที่นี่เป็นแค่ตัวอย่าง เลยไส้เทียนของจุดเด้ง [unfresh] และเป้าหมาย คือระดับเฟรชฝั่งตรงข้ามถัดไป
[use] จากนั้นคัดกรอง กฎหนึ่งต้องการความเสี่ยงต่อผลตอบแทนอย่างน้อยหนึ่งต่อสอง [stop] อีกกฎ ข้ามเทรดถ้าเป้าน้อยกว่าหนึ่งจุดห้าเท่าของระยะตัดขาดทุน [target] และมีแหล่งหนึ่งที่ปิดเทรด ถ้าไม่มีอะไรเกิดขึ้นภายในสองร้อยแท่ง บนกราฟสามสิบนาที
[m1] ข้อผิดพลาด คือเข้าก่อนมีสัญญาณยืนยัน [m2] ขยับจุดตัดขาดทุนให้ไกลขึ้น [m3] และรับเทรดที่เป้าสั้นนิดเดียว
[disagree] แต่ละคนสอนเรื่องสัญญาณยืนยันและตัวกรองต่างกัน [d2] และไม่มีใครแสดงวินเรทที่ผ่านการทดสอบ [pick] เลือกขั้นตอนเดียว จดไว้ แล้วทำแบบเดิมทุกครั้ง
[recap] เซฟไว้เลย สตอรี่ไลน์ ระดับ สัญญาณยืนยัน จุดเข้า จุดตัดขาดทุน เป้าหมาย [next] จบซีรีส์ เอ็ม เอส เอ็น อาร์ เจาะลึก
""" + OUT_TH,
    hero=None,
    defn=dict(kind="flow", items=[("STORYLINE", "STORYLINE"), ("FRESH LEVEL", "FRESH LEVEL"), ("CONFIRMATION", "CONFIRMATION"), ("ENTRY", "ENTRY"), ("STOP", "STOP"), ("TARGET", "TARGET")]),
    valid=dict(kind="rows", items=[("LIMIT ORDER AT A FRESH 4H LEVEL", "LIMIT ORDER ที่ระดับเฟรช 4H"), ("1H / 15M ENGULFING → NEXT OPEN", "แท่งกลืนกิน 1H/15M → OPEN ถัดไป"), ("30M TURN AFTER A 4H REACTION", "จุดกลับตัว 30M หลัง 4H เด้ง")]),
    fresh=dict(kind="pos"),
    use=dict(kind="rows", items=[("R:R AT LEAST 1 : 2", "R:R อย่างน้อย 1 : 2"), ("SKIP IF TARGET < 1.5 × STOP", "ข้ามถ้าเป้า < 1.5 × SL"), ("TIME STOP: 200 × M30 (ONE SOURCE)", "ปิดตามเวลา: 200 แท่ง M30 (แหล่งเดียว)")]),
    mist=[("ENTERING BEFORE CONFIRMATION", "เข้าก่อนมีสัญญาณยืนยัน"), ("MOVING THE STOP FURTHER AWAY", "ขยับ SL ให้ไกลขึ้น"), ("TAKING A TINY TARGET", "รับเทรดเป้าสั้นนิดเดียว")],
    dis=[("CONFIRMATION + FILTERS DIFFER", "สัญญาณยืนยัน + ตัวกรองต่างกัน"), ("NO TESTED WIN RATE ANYWHERE", "ไม่มีวินเรทที่ผ่านการทดสอบ")],
    recap=[("STORYLINE → LEVEL → CONFIRM", "สตอรี่ไลน์ → ระดับ → ยืนยัน"), ("ENTRY → STOP → TARGET", "เข้า → SL → เป้า"), ("ONE ROUTINE, EVERY TIME", "ขั้นตอนเดียว ทุกครั้ง")],
    caps=dict(hook=("A LEVEL IS NOT A TRADE", "ระดับ ยังไม่ใช่เทรด"), defn=("THE ORDER NEVER CHANGES", "ลำดับไม่เคยเปลี่ยน"), def2=("DIRECTION, THEN PLACE", "ทิศทาง แล้วตำแหน่ง"),
              valid=("CONFIRMATION OPTIONS", "ตัวเลือกสัญญาณยืนยัน"), invalid=("OR THE 30M TURN", "หรือจุดกลับตัว 30M"),
              fresh=("EXAMPLE STOP: BEYOND THE WICK", "ตัวอย่าง SL: เลยไส้เทียน"), unfresh=("EXAMPLE TARGET: NEXT FRESH LEVEL", "ตัวอย่างเป้า: ระดับเฟรชถัดไป"),
              use=("FILTER 1", "ตัวกรอง 1"), stop=("FILTER 2", "ตัวกรอง 2"), target=("ONE SOURCE ONLY", "จากแหล่งเดียว"))),
}
