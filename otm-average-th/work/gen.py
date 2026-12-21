"""otm-average-th (th): "Average effort, average results". Scenes in work/average.py (helpers in work/mind.py and work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone). Frame 0 is the cover (work/cover2.py), which fades out at 0.45 s."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import average
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-average-th", "mix_averageth")
average.build()
write()
import cover2
cover2.add(ROOT, ('พยายามธรรมดา', 'ได้ผลธรรมดา'), "th")  # bright first frame for the Reels / TikTok cover
