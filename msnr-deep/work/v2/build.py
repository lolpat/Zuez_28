"""Build one MSNR DEEP DIVE v2 episode page. Usage: python3 build.py <n> en|th
Needs <episode dir>/work/words.json + marks.json (align.py). Scenes come from v2/epNN.py (function build())."""
import os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(1, os.path.dirname(HERE))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
n, lang = int(sys.argv[1]), sys.argv[2]
sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/msnr-deep-ep{n}{sfx}"
import scripts, eng, cover
from otm import init
spec = dict(scripts.EP[n], n=n)
init(ROOT, lang, f"msnr-deep-ep{n}{sfx}", f"mix_deep{n}" + ("_th" if lang == "th" else ""))
eng.EP.clear(); eng.EP.update(spec)
importlib.import_module(f"ep{n:02d}").build()
eng.write()
c = spec["cover"]
cover.add(ROOT, (c[2], c[3]) if lang == "th" else (c[0], c[1]),
          f"MSNR เจาะลึก • {n}/12" if lang == "th" else f"MSNR DEEP DIVE • {n}/12")
