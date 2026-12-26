"""Landscape (16:9) cut of otm-worm: python3 build_wormw.py en|th -> otm-wormw[-th]/ (voice, words, marks and the
music1 mix come from the vertical otm-worm[-th]/)."""
import os, sys, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_wormw
from scenes import REPO
import cover, gwide
from otm import init
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
NV = len(sys.argv) > 2 and sys.argv[2] == "novoice"     # voice-free cut (reading-pace text timing, no AI label)
SRC, ROOT = f"{REPO}/otm-worm{sfx}", f"{REPO}/otm-wormw{'-nv' if NV else ''}{sfx}"
os.makedirs(f"{ROOT}/work", exist_ok=True); os.makedirs(f"{ROOT}/assets/audio", exist_ok=True)
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{SRC}/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json"):
    shutil.copy(f"{SRC}/{f}", f"{ROOT}/{f}")
mix = "mix_worm" + ("_th" if lang == "th" else "")
if NV:
    import subprocess
    subprocess.run([sys.executable, f"{HERE}/fakealign.py", lang, ROOT, "worm"], check=True)
else:
    for f in ("words.json", "marks.json", "script.txt"):
        shutil.copy(f"{SRC}/work/{f}", f"{ROOT}/work/{f}")
    shutil.copy(f"{SRC}/assets/audio/{mix}.wav", f"{ROOT}/assets/audio/{mix}.wav")
open(f"{ROOT}/.gitignore", "w").write(f"out*.mp4\nassets/audio/{mix}.wav\n")
init(ROOT, lang, os.path.basename(ROOT), mix)
scenes_wormw.build()
gwide.write_wide()
from otm import G
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
cover.add(ROOT, ("คุณกำลังฟัง", "คำแนะนำจากไส้เดือน") if lang == "th" else ("WHO ARE YOU", "TAKING ADVICE FROM?"), "ข้อคิด" if lang == "th" else "MINDSET")
