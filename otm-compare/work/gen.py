"""otm-compare (en): "Chapter one vs chapter twenty". Scenes in work/compare.py (helpers in work/mind.py and work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone). Frame 0 is the cover (work/cover2.py), which fades out at 0.45 s."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import compare
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-compare", "mix_compare")
compare.build()
write()
import cover2
cover2.add(ROOT, ('YOUR CHAPTER 1', 'VS THEIR CHAPTER 20'), "en")  # bright first frame for the Reels / TikTok cover
