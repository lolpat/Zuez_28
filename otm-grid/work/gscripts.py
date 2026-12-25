"""OTM GRID series (statistics made visual: a crowd of figures on a grid, one big counter, one gold figure).
Original scripts; real statistics carry a citable source (also in the captions); arithmetic examples are labelled
as such. No profit claims, no signals, no course pitches. 9:16, about 40-45 s voice + outro.
Style learned (technique only) from a reference the owner sent; nothing of its wording, scenes or drawings is copied."""

OUT_EN = "[order] Order the market. [dont] Don't let the market order you. [follow] Follow for more."
OUT_TH = "[order] Order the market. [dont] อย่าให้ตลาดเป็นฝ่ายสั่งคุณ [follow] กดติดตามไว้นะครับ"

TOPICS = [
    ("97 OF 100", "Day traders who traded 300+ days: 97% lost money (Chague, De Losso & Giovannetti, 2019)"),
    ("1% A DAY", "1.01^365 = 37.8 vs 0.99^365 = 0.03 (arithmetic)"),
    ("4,000 WEEKS", "An 80-year life is about 4,160 weeks; how many are left? (arithmetic)"),
    ("-50% NEEDS +100%", "After a 50% loss you need +100% to get back (arithmetic)"),
    ("THE LOSING STREAK", "At a 50% win rate, a run of 5+ losses in 100 trades is very likely (probability)"),
]

EP = {}
EP[1] = dict(
    cover=("97 OUT OF 100", "LOST MONEY", "97 จาก 100 คน", "ขาดทุน"),
    source=("Source: Chague, De Losso & Giovannetti (2019), Day Trading for a Living?",
            "ที่มา: Chague, De Losso & Giovannetti (2019), Day Trading for a Living?"),
    en="""
[hook] Picture a hundred people who day trade, every day, for more than a year. [h2] How many of them can live off it?
[study] Researchers in Brazil checked every person who did exactly that in the futures market. [lost] Ninety-seven out of a hundred lost money. [wage] About one earned more than the minimum wage.
[q] So is trading hopeless? [q2] Don't decide that by feel.
[wrong] Here's where most people go wrong. [w2] They trade real money for months, and never count. [w3] Win rate. Average loss. Costs.
[cta] So tonight, write down your last twenty trades. [c2] Then choose: trade on hope, or trade on numbers.
""" + OUT_EN,
    th="""
[hook] ลองนึกถึงคนร้อยคน ที่เดย์เทรดทุกวัน นานกว่าหนึ่งปี [h2] จะมีกี่คน ที่เลี้ยงชีพได้จริง
[study] นักวิจัยในบราซิล ตรวจทุกคนที่ทำแบบนั้น ในตลาดฟิวเจอร์ส [lost] เก้าสิบเจ็ดคนจากร้อย ขาดทุน [wage] มีราวหนึ่งคน ที่ได้มากกว่าค่าแรงขั้นต่ำ
[q] แปลว่าเทรดไม่มีทางรอดเหรอ [q2] อย่าตัดสินด้วยความรู้สึก
[wrong] คนส่วนใหญ่พลาดตรงนี้ [w2] เทรดเงินจริงเป็นเดือนๆ แต่ไม่เคยนับ [w3] วินเรท ขาดทุนเฉลี่ย ค่าใช้จ่าย
[cta] คืนนี้ จดเทรดยี่สิบไม้ล่าสุดของคุณ [c2] แล้วเลือก จะเทรดด้วยความหวัง หรือด้วยตัวเลข
""" + OUT_TH,
)

EP[2] = dict(
    cover=("WHY 97%", "OF DAY TRADERS LOSE", "ทำไม 97%", "ของเดย์เทรดเดอร์ขาดทุน"),
    source=("Source: Chague, De Losso & Giovannetti (2019), Day Trading for a Living? Trend vs noise numbers are illustrative.",
            "ที่มา: Chague, De Losso & Giovannetti (2019), Day Trading for a Living? ตัวเลขเทรนด์กับนอยส์เป็นตัวเลขตัวอย่าง"),
    en="""
[hook] Someone posts a day-trading win. It looks easy. [h2] Here's what the post doesn't show.
[study] A study followed everyone in Brazil who day traded futures for over three hundred days. [s2] Ninety-seven percent lost money. [s3] About one in a hundred earned more than the minimum wage.
[who] So who's on the other side of your trade? [big] Big funds don't send one giant order. [b2] Algorithms slice it into thousands of tiny ones, so their footprint on a five-minute chart is mostly hidden.
[hft] When a price is briefly wrong, high-frequency firms next to the exchange fix it in microseconds, [h3] long before your candle closes.
[math] Then there's the math. [m2] A price move is trend plus random noise. [m3] The trend grows with time. The noise grows with the square root of time. [m4] Zoom in to five minutes, and the trend almost vanishes. [m5] You're trading noise, and paying the spread every time.
[decay] And when a pattern works, everyone uses it. [d2] Orders pile in before the level, and the edge fades. [d3] That's alpha decay.
[cta] So if you still trade: zoom out, keep costs low, size small, and count every trade. [c2] And be careful with anyone selling certainty.
""" + OUT_EN,
    th="""
[hook] มีคนโพสต์กำไรจากเดย์เทรด ดูง่ายมาก [h2] แต่นี่คือสิ่งที่โพสต์ไม่ได้บอก
[study] งานวิจัยหนึ่ง ตามดูทุกคนในบราซิล ที่เดย์เทรดฟิวเจอร์สเกินสามร้อยวัน [s2] เก้าสิบเจ็ดเปอร์เซ็นต์ขาดทุน [s3] มีแค่ราวหนึ่งในร้อย ที่ได้มากกว่าค่าแรงขั้นต่ำ
[who] แล้วใครอยู่อีกฝั่งของเทรดคุณ [big] กองทุนใหญ่ไม่ส่งออเดอร์ก้อนเดียว [b2] อัลกอริทึมหั่นเป็นออเดอร์เล็กๆ นับพัน รอยเท้ารายใหญ่บนกราฟห้านาที จึงแทบมองไม่เห็น
[hft] เวลาราคาเพี้ยนแวบเดียว บริษัทเทรดความถี่สูงที่อยู่ติดตลาด แก้มันในไมโครวินาที [h3] นานก่อนแท่งเทียนของคุณจะปิด
[math] แล้วยังมีเรื่องคณิตศาสตร์ [m2] การเคลื่อนไหวของราคา คือเทรนด์ บวกนอยส์แบบสุ่ม [m3] เทรนด์โตตามเวลา แต่นอยส์โตตามรากที่สองของเวลา [m4] ซูมลงไปที่ห้านาที เทรนด์แทบหายไปเลย [m5] คุณกำลังเทรดนอยส์ และจ่ายสเปรดทุกครั้ง
[decay] และถ้ารูปแบบไหนได้ผล ทุกคนจะใช้มัน [d2] ออเดอร์จะกองรอก่อนถึงระดับ แล้วความได้เปรียบก็จางไป [d3] นี่คือ อัลฟ่าดีเคย์
[cta] ถ้ายังจะเทรด ให้ซูมออก คุมค่าใช้จ่าย ใช้ไซส์เล็ก และนับทุกเทรด [c2] และระวังใครก็ตาม ที่ขายความแน่นอน
""" + OUT_TH,
)
