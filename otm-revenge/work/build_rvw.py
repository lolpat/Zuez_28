"""Build Scale Method v2 (landscape): python3 build_rvw.py [nocover] -> otm-revenge-w/ (reuses v1's Quentin take and timing)."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE)); ROOT = f"{REPO}/otm-revenge-w"; SRC = f"{REPO}/otm-no"
sys.path.insert(0, f"{REPO}/otm-no/work")
import scenes_rvw, gwide, cover_news
from otm import init, G
os.makedirs(f"{ROOT}/work", exist_ok=True); os.makedirs(f"{ROOT}/assets/audio", exist_ok=True); os.makedirs(f"{ROOT}/assets/img", exist_ok=True)
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json", "assets/img/paper_w.jpg"):
    shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
for f in ("voice.mp3", "words.json", "marks.json", "script.txt"):
    shutil.copy(f"{REPO}/otm-revenge/work/{f}", f"{ROOT}/work/{f}")
open(f"{ROOT}/.gitignore", "w").write("out*.mp4\nwork/base.wav\nassets/audio/mix_rv.wav\n")
init(ROOT, "en", "otm-revenge-w", "mix_rv")
scenes_rvw.build(); gwide.write_wide()
if "nocover" not in sys.argv[1:]:
    cover_news.add(ROOT, "YOU DIDN'T LOSE", "ON THAT TRADE", "OTM · TRADER MINDSET", "@fxzuez_28", ["w1", "w2", "w3"])
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
print(ROOT, G["TOTAL"])
