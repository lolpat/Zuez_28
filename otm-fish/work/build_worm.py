"""Build otm-worm (en) / otm-worm-th (th): python3 build_worm.py en|th"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_worm
from scenes import eng, REPO
import cover
from otm import init
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-worm{sfx}"
init(ROOT, lang, f"otm-worm{sfx}", "mix_worm" + ("_th" if lang == "th" else ""))
scenes_worm.build()
eng.write()
cover.add(ROOT, ("คุณกำลังฟัง", "คำแนะนำจากไส้เดือน") if lang == "th" else ("WHO ARE YOU", "TAKING ADVICE FROM?"), "ข้อคิด" if lang == "th" else "MINDSET")
