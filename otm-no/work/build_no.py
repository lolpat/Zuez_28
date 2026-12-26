"""Build 'Told no' (landscape): python3 build_no.py en|th [mono] -> otm-no[-th]/
Default = the usual OTM look (gold accents, green glow). "mono" = the pure black-and-white test version."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_no
from scenes import REPO
import cover, gwide
from otm import init, G
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-no{sfx}"
init(ROOT, lang, f"otm-no{sfx}", "mix_no" + ("_th" if lang == "th" else ""))
scenes_no.build()
gwide.write_wide()
import cover_news   # news-style cover with pictures (owner's choice)
if lang == "th":
    cover_news.add(ROOT, "ทุกไอเดียใหญ่", "เคยโดนปฏิเสธ", "OTM · ข้อคิด", "@mindset_th", ["workshop", "manuscript", "rocket"])
else:
    cover_news.add(ROOT, "EVERY BIG IDEA", "WAS TOLD NO", "OTM · MINDSET", "@fxzuez_28", ["workshop", "manuscript", "rocket"])
p = f"{ROOT}/index.html"; h = open(p).read()
MONO = "mono" in sys.argv[2:]
if MONO:
    a = "background: radial-gradient(ellipse at 50% 45%, rgba(24,52,40,0.42) 0%, rgba(6,14,10,0.2) 55%, rgba(0,0,0,0.7) 100%);"
    assert a in h
    h = h.replace(a, "background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 0%, rgba(0,0,0,0.15) 60%, rgba(0,0,0,0.8) 100%), "
                     "radial-gradient(rgba(255,255,255,0.08) 1.6px, transparent 1.8px) 0 0 / 44px 44px;")
    # subtitles: spoken words light up white over grey (no gold anywhere)
    h = h.replace('fill="#ffffff">', 'fill="#8a9099">')          # tspans start grey
    h = h.replace('{attr: {fill: "#ffffff"}}', '{attr: {fill: "#ffffff"}}')
    h = h.replace('#e8c26a', '#ffffff').replace('#f2c75c', '#ffffff')
    h = h.replace('232,194,106', '255,255,255').replace('242,199,92', '255,255,255')
    h = h.replace('#4a3812', '#5c5c5c').replace('#241a08', '#262626').replace('#0b0905', '#0a0a0a').replace('#050403', '#030303')
    # glowing white lines; emblem in greyscale
    h = h.replace("</style>", "#stage { filter: drop-shadow(0 0 6px rgba(255,255,255,0.45)); }\n"
                  "#mark, #cover img, #stage image { filter: grayscale(1) brightness(1.15) !important; }\n</style>", 1)
open(p, "w").write(h)
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
