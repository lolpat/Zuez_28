"""Build otm-fish (en) / otm-fish-th (th): python3 build.py en|th  (needs <root>/work/words.json + marks.json)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes
from scenes import eng, REPO
import cover
from otm import init
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-fish{sfx}"
init(ROOT, lang, f"otm-fish{sfx}", "mix_fish" + ("_th" if lang == "th" else ""))
scenes.build()
eng.write()
cover.add(ROOT, ("คุณกำลังฟัง", "คำแนะนำจากปลา") if lang == "th" else ("WHO ARE YOU", "TAKING ADVICE FROM?"), "ข้อคิด" if lang == "th" else "MINDSET")
