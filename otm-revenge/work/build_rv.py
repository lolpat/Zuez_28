"""Build Scale Method v1 (vertical, voice-free): python3 build_rv.py -> otm-revenge/ (text timed at reading pace)."""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.dirname(os.path.dirname(HERE)); ROOT = f"{REPO}/otm-revenge"; SRC = f"{REPO}/otm-no"
sys.path.insert(0, f"{REPO}/otm-discipline/work")
import scenes_rv, cover2
from otm import init, write, G
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
os.makedirs(f"{ROOT}/assets/audio", exist_ok=True)
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json"):
    shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
subprocess.run([sys.executable, f"{HERE}/fakealign.py", "en", ROOT, "rv"], check=True)
open(f"{ROOT}/.gitignore", "w").write("out*.mp4\nwork/base.wav\n")
init(ROOT, "en", "otm-revenge", "mix_rv")
scenes_rv.build(); write()
if os.path.exists(f"{ROOT}/assets/cover_art.png") and "nocover" not in sys.argv[1:]:
    cover2.add(ROOT, ("YOU DIDN'T LOSE ON", "THAT TRADE"), "en")
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
