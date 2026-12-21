"""otm-twominute-th (th): "The two-minute start". Scenes in work/twominute.py (helpers in work/mind.py and work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone). Frame 0 is the cover (work/cover2.py), which fades out at 0.45 s."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import twominute
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-twominute-th", "mix_twominuteth")
twominute.build()
write()
import cover2
cover2.add(ROOT, ('เริ่มแค่', '2 นาที'), "th")  # bright first frame for the Reels / TikTok cover
