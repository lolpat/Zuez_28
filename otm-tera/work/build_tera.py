"""Build otm-tera (en) / otm-tera-th (th): python3 build_tera.py en|th"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_tera
from scenes import eng, REPO
import cover
from otm import init
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-tera{sfx}"
init(ROOT, lang, f"otm-tera{sfx}", "mix_tera" + ("_th" if lang == "th" else ""))
scenes_tera.build()
eng.write()
cover.add(ROOT, ("เขาอยากได้ชิป", "มากกว่าทั้งโลก") if lang == "th" else ("HE WANTS MORE CHIPS", "THAN THE WHOLE WORLD"), "ข่าว" if lang == "th" else "NEWS")
