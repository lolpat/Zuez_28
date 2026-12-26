"""Landscape (16:9) cut of otm-tera: python3 build_teraw.py en|th -> otm-teraw[-th]/
Voice, words, marks and the voice+SFX mix come from the vertical otm-tera[-th]/. The final mix (with the owner's music1)
is made by mix_teraw.sh and kept out of git. Photos: assets/photos (see CREDITS.md)."""
import os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import scenes_teraw
from scenes import REPO
import cover, gwide
from otm import init
lang = sys.argv[1]; sfx = "-th" if lang == "th" else ""
PHOTO_SRC = sys.argv[2] if len(sys.argv) > 2 else None        # folder with the original downloads (first build only)
SRC, ROOT = f"{REPO}/otm-tera{sfx}", f"{REPO}/otm-teraw{sfx}"
os.makedirs(f"{ROOT}/work", exist_ok=True); os.makedirs(f"{ROOT}/assets/audio", exist_ok=True); os.makedirs(f"{ROOT}/assets/photos", exist_ok=True)
for d in ("kit", "vendor", "fonts"):
    if not os.path.isdir(f"{ROOT}/assets/{d}"): shutil.copytree(f"{REPO}/otm-tera/assets/{d}", f"{ROOT}/assets/{d}")
for f in ("assets/otm_emblem.png", "hyperframes.json", "package.json"):
    shutil.copy(f"{REPO}/otm-tera/{f}", f"{ROOT}/{f}")
for f in ("words.json", "marks.json", "script.txt"):
    shutil.copy(f"{SRC}/work/{f}", f"{ROOT}/work/{f}")
mix = "mix_tera" + ("_th" if lang == "th" else "")
shutil.copy(f"{SRC}/assets/audio/{mix}_voice.wav", f"{ROOT}/assets/audio/{mix}_voice.wav")
if PHOTO_SRC:   # photos: max 1600 px wide, jpeg q4
    for f, _, _ in scenes_teraw.PHOTOS.values():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{PHOTO_SRC}/{f}", "-vf", "scale='min(1600,iw)':-2", "-q:v", "4",
                        f"{ROOT}/assets/photos/{f}"], check=True)
open(f"{ROOT}/.gitignore", "w").write(f"out*.mp4\nrenders/\nassets/audio/{mix}.wav\n")
init(ROOT, lang, os.path.basename(ROOT), mix)
scenes_teraw.build()
gwide.write_wide()
from otm import G
open(f"{ROOT}/work/total.txt", "w").write(f"{G['TOTAL']:.3f}")
cover.add(ROOT, ("เขาอยากได้ชิป", "มากกว่าทั้งโลก") if lang == "th" else ("HE WANTS MORE CHIPS", "THAN THE WHOLE WORLD"), "ข่าว" if lang == "th" else "NEWS")
