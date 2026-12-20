"""Phrase captions for the OTM black-style shorts (from otm-pause): white with a dark outline, at SVG y 1380 (about 58 %
on screen with OTM_TIKTOK=1, the subtitle band); gold from the mark `gold_key` on."""
from otm import *

CAP_SVG_Y = 1380
GOLDC = "#f2c75c"


def chunks():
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
        return tw(" ".join(x[1] for x in toks), 48, 0.02)

    def split(toks):
        if len(toks) < 2 or width(toks) <= 880:
            return [toks]
        k = min(range(1, len(toks)), key=lambda k: max(width(toks[:k]), width(toks[k:])))
        return split(toks[:k]) + split(toks[k:])

    out_ = []
    for ph in phrases:
        for piece in split(ph):
            out_.append((W(piece[0][0]), " ".join(x[1] for x in piece)))
    return out_


def capline(s, gold_key):
    cs = chunks()
    gold_from = K(gold_key) - 0.01
    for k, (t, text) in enumerate(cs):
        t_end = cs[k + 1][0] if k + 1 < len(cs) else K("order") - 0.1
        thai = TH() and any(0x0E00 <= ord(ch) <= 0x0E7F for ch in text)
        fam, size, weight, sp = ("Kanit", 54, 700, 0) if thai else ("Montserrat", 48, 800, 0.02)
        col = GOLDC if t >= gold_from else "#ffffff"
        i = s.add(f'<text id="@ID@" x="540" y="{CAP_SVG_Y}" text-anchor="middle" font-family="{fam}" font-weight="{weight}" font-size="{size}" '
                  f'letter-spacing="{sp}em" fill="{col}" stroke="#0b0b0b" stroke-width="9" stroke-linejoin="round" paint-order="stroke" '
                  f'style="opacity:0">{text}</text>', "cp")
        s.fade(i, t - 0.05, 0.22, y=8)
        tl(f'tl.to("#{i}", {{opacity: 0, duration: 0.15}}, {t_end - 0.16:.3f});')
