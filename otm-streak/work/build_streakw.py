"""Build the landscape black-and-white 'losing streak' clip: python3 build_streakw.py en|th -> otm-streak[-th]/"""
import os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_streakw
from scenes import REPO
import cover, gwide
from otm import init, G
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-streak{sfx}"
init(ROOT, lang, f"otm-streak{sfx}", "mix_streak" + ("_th" if lang == "th" else ""))
scenes_streakw.build()
gwide.write_wide()
p = f"{ROOT}/index.html"; h = open(p).read()
# black-and-white look: neutral vignette over a faint dot grid instead of the green glow
a = "background: radial-gradient(ellipse at 50% 45%, rgba(24,52,40,0.42) 0%, rgba(6,14,10,0.2) 55%, rgba(0,0,0,0.7) 100%);"
assert a in h
h = h.replace(a, "background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 0%, rgba(0,0,0,0.15) 60%, rgba(0,0,0,0.75) 100%), "
                 "radial-gradient(rgba(255,255,255,0.07) 1.6px, transparent 1.8px) 0 0 / 48px 48px;")
open(p, "w").write(h)
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
cover.add(ROOT, ("แพ้ 6 ไม้ติด", "ระบบพังจริงไหม?") if lang == "th" else ("6 LOSSES IN A ROW.", "IS IT BROKEN?"), "ข้อคิดเทรด" if lang == "th" else "TRADING MINDSET")
