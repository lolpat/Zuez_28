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
