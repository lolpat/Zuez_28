"""Build one OTM GRID episode page. Usage: python3 build.py <n> en|th (needs work/words.json + marks.json)."""
import os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import geng, gscripts
REPO = geng.REPO
import eng, cover
from otm import init
n, lang = int(sys.argv[1]), sys.argv[2]
sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/otm-grid-ep{n}{sfx}"
spec = dict(gscripts.EP[n], n=n)
init(ROOT, lang, f"otm-grid-ep{n}{sfx}", f"mix_grid{n}" + ("_th" if lang == "th" else ""))
geng.SPEC.clear(); geng.SPEC.update(spec)
importlib.import_module(f"g{n:02d}").build()
eng.write()
c = spec["cover"]
cover.add(ROOT, (c[2], c[3]) if lang == "th" else (c[0], c[1]), "ตัวเลขไม่โกหก" if lang == "th" else "BY THE NUMBERS")
