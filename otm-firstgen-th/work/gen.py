"""otm-firstgen-th (th): "Born without a head start". Scenes in work/firstgen.py (helpers in work/mind.py and work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone). Frame 0 is the cover (work/cover2.py), which fades out at 0.45 s."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import firstgen
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-firstgen-th", "mix_firstgenth")
firstgen.build()
write()
import cover2
cover2.add(ROOT, ('ไม่มีต้นทุน', 'ก็เป็นคนแรกได้'), "th")  # bright first frame for the Reels / TikTok cover
