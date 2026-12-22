"""otm-solve-th (th): "Money pays for problems solved" — landscape 16:9 pilot of the money-and-mindset explainers.
Scenes in work/solve.py, engine in work/land.py, cover in work/cover16.py. Frame 0 is the cover, which fades out at 0.45 s."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import land
from land import init, write, T
import solve, cover16
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-solve-th", "mix_solve_th")
solve.build()
html, css, line = "", "", ""
if os.path.exists(f"{ROOT}/assets/cover_art.png") and os.environ.get("NO_COVER") != "1":
    html, css, line = cover16.cover("เงินจ่ายให้", "ปัญหาที่คุณแก้ได้", "MONEY MINDSET • TH", thai=True)
    T.append(line)
write(html, css)
