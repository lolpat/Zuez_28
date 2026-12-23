"""Build one MSNR DEEP DIVE episode page. Usage: python3 build.py <n> en|th
Needs <episode dir>/work/words.json + marks.json (align.py). Writes index.html (with the frame-0 cover), cues, timing."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE))
n, lang = int(sys.argv[1]), sys.argv[2]
sfx = "-th" if lang == "th" else ""
ROOT = f"{REPO}/msnr-deep-ep{n}{sfx}"
import eps
from otm import init, write
import deep, cover
spec = dict(eps.EPS[n], n=n)
init(ROOT, lang, f"msnr-deep-ep{n}{sfx}", f"mix_deep{n}" + ("_th" if lang == "th" else ""))
deep.build(spec)
write()
c = spec["cover"]
cover.add(ROOT, (c[2], c[3]) if lang == "th" else (c[0], c[1]),
          f"MSNR เจาะลึก • {n}/12" if lang == "th" else f"MSNR DEEP DIVE • {n}/12")
