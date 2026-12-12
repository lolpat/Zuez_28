"""Re-time each animated clip (work/src/cN.mp4, 704x1280, 6 s) to its voice beat (work/clips.json from gen.py):
stretch with setpts, scale and crop to 1080x1920, 30 fps, no audio -> assets/clips/cN.mp4."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(os.path.dirname(ROOT), "otm-cheetah", "work", "src")       # both languages share the source clips
os.makedirs(os.path.join(ROOT, "assets", "clips"), exist_ok=True)
for sp in json.load(open(os.path.join(ROOT, "work", "clips.json"))):
    src = os.path.join(SRC, f"c{sp['n']}.mp4")
    raw = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    dur = sp["t1"] - sp["t0"]; f = dur / raw
    out = os.path.join(ROOT, "assets", "clips", f"c{sp['n']}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"setpts=PTS*{f:.4f},scale=1080:1964,crop=1080:1920,fps=30",
                    "-an", "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", out], check=True)
    print(f"c{sp['n']}: {dur:.2f}s (x{f:.2f})")
