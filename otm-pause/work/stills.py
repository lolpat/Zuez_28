"""Prepares the painted stills (work/img/kN.png in otm-pause, 752x1344 from Higgsfield gpt_image_2_6) for both languages:
upscale to 1080x1930 (lanczos), JPEG q 92 -> assets/img/kN.jpg (not in git)."""
import os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(os.path.dirname(ROOT), "otm-pause", "work", "img")
os.makedirs(os.path.join(ROOT, "assets", "img"), exist_ok=True)
for f in sorted(os.listdir(SRC)):
    if f.endswith(".png"):
        out = os.path.join(ROOT, "assets", "img", f.replace(".png", ".jpg"))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(SRC, f), "-vf", "scale=1080:1930:flags=lanczos", "-q:v", "2", out], check=True)
        print(out)
