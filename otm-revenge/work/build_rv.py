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
VOICE = os.path.exists(f"{ROOT}/work/voice.mp3") and "novoice" not in sys.argv[1:]
if VOICE:   # Quentin (ElevenLabs), timed by align.py
    shutil.copy(f"{HERE}/rv_en.txt", f"{ROOT}/work/script.txt")
    if not os.path.exists(f"{ROOT}/work/words.json") or os.path.getmtime(f"{ROOT}/work/words.json") < os.path.getmtime(f"{ROOT}/work/voice.mp3"):
        subprocess.run([sys.executable, f"{REPO}/msnr-deep/work/align.py", "en", ROOT], check=True)
else:
    subprocess.run([sys.executable, f"{HERE}/fakealign.py", "en", ROOT, "rv"], check=True)
open(f"{ROOT}/.gitignore", "w").write("out*.mp4\nwork/base.wav\n")
init(ROOT, "en", "otm-revenge", "mix_rv")
scenes_rv.build(); write()
if os.path.exists(f"{ROOT}/assets/cover_art.png") and "nocover" not in sys.argv[1:]:
    cover2.add(ROOT, ("YOU DIDN'T LOSE ON", "THAT TRADE"), "en")
if VOICE:   # small "AI VOICE" tag, top right inside the safe box, whole clip
    p = f"{ROOT}/index.html"; h = open(p).read()
    css = ("#aitag { position: absolute; top: 170px; right: 120px; z-index: 60; padding: 6px 18px; border: 2px solid rgba(214,217,222,0.6); "
           "border-radius: 20px; background: rgba(0,0,0,0.55); color: #d6d9de; font: 700 26px 'Montserrat', sans-serif; letter-spacing: 0.12em; }")
    h = h.replace("</style>", css + "\n</style>", 1).replace('<div id="vig"></div>', '<div id="vig"></div>\n      <div id="aitag">AI VOICE</div>', 1)
    open(p, "w").write(h)
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
