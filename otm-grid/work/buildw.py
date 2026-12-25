"""Build the landscape (16:9) cut of one OTM GRID episode in otm-grid-ep<n>w[-th]/ from the vertical episode's
voice, words and marks. Usage: python3 buildw.py <n> en|th"""
import os, sys, importlib, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import geng, gscripts
REPO = geng.REPO
import cover, gwide
from otm import init
n, lang = int(sys.argv[1]), sys.argv[2]
sfx = "-th" if lang == "th" else ""
SRC, ROOT = f"{REPO}/otm-grid-ep{n}{sfx}", f"{REPO}/otm-grid-ep{n}w{sfx}"
os.makedirs(f"{ROOT}/work", exist_ok=True); os.makedirs(f"{ROOT}/assets/audio", exist_ok=True)
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json"):
    if os.path.exists(f"{SRC}/{f}"): shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
for f in os.listdir(f"{SRC}/work"):
    if f.endswith(".json") or f.endswith(".txt"): shutil.copy(f"{SRC}/work/{f}", f"{ROOT}/work/{f}")
mix = f"mix_grid{n}" + ("_th" if lang == "th" else "")
init(ROOT, lang, f"otm-grid-ep{n}w{sfx}", mix)
geng.SPEC.clear(); geng.SPEC.update(dict(gscripts.EP[n], n=n))
importlib.import_module(f"g{n:02d}w").build()
gwide.write_wide()
c = gscripts.EP[n]["cover"]
cover.add(ROOT, (c[2], c[3]) if lang == "th" else (c[0], c[1]), "ตัวเลขไม่โกหก" if lang == "th" else "BY THE NUMBERS")
