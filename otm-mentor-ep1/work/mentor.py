"""OTM mentor story ep1, "Learn each lesson once" (en / th): an original script told by a fictional mentor, in a
black-and-white documentary look. Eight generated stills (assets/m1..m8.jpg, a fictional man, not a real person)
with a slow push-in, one big word (EN) or chunk (TH) at a time with the keywords in gold, then the Order the Market
outro (handles + educational-only line). Built on work/otm.py and the caption code in work/mind.py."""
from otm import *
import mind

mind.KEY_EN = ("TEACH", "PROBLEM", "REPEATS", "SAME", "MISTAKE", "EDGE", "DISCIPLINE", "STOP", "FIFTY", "ONE", "QUIT", "REPEATING", "ONCE")
mind.KEY_TH = ("สอน", "ปัญหา", "ทำซ้ำ", "ผิดพลาด", "edge", "วินัย", "หยุด", "ห้าสิบ", "เดียว", "เลิก", "ผิดซ้ำ")

SHOTS = [("hook", "50% 45%"), ("ask", "45% 35%"), ("silent", "45% 60%"), ("prob", "50% 35%"),
         ("mkt", "35% 40%"), ("stop", "55% 60%"), ("s3", "60% 55%"), ("end", "50% 45%")]


def scenes():
    for k, (key, origin) in enumerate(SHOTS):
        o = 0 if k == 0 else K(key) - 0.15
        c = (K(SHOTS[k + 1][0]) + 0.2) if k + 1 < len(SHOTS) else K("order") - 0.05
        s = S(o, c, first=(k == 0))
        im = s.raw(f'<image id="@ID@" href="assets/m{k + 1}.jpg" x="0" y="0" width="1080" height="1920" preserveAspectRatio="xMidYMid slice"/>', "im")
        tl(f'tl.fromTo("#{im}", {{scale: 1.0, transformOrigin: "{origin}"}}, {{scale: 1.10, duration: {c - o:.3f}, ease: "none", immediateRender: false}}, {o:.3f});')
        gid, vid = s.uid("gd"), s.uid("vg")
        s.raw(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
              f'<stop offset="1" stop-color="#000" stop-opacity="0.8"/></linearGradient>'
              f'<radialGradient id="{vid}" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
              f'<stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient></defs>'
              f'<rect id="@ID@" x="0" y="0" width="1080" height="1920" fill="url(#{vid})"/>', "vg")
        s.raw(f'<rect id="@ID@" x="0" y="950" width="1080" height="970" fill="url(#{gid})"/>', "gr")
        if k > 0: cue(o + 0.05, "whoosh-short_%d" % (1 + k % 2), -28)


def build():
    for w in G["words"]:                                   # no quote marks on screen
        w["text"] = w["text"].replace('"', "").replace("“", "").replace("”", "")
    scenes(); mind.word_captions()
    outro(K("order") - 0.05)
    write()
