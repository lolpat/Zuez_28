"""otm-spotlight-th (th): "The market isn't watching you". Scenes in work/spotlight.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import spotlight
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-spotlight-th", "mix_spotlightth")
spotlight.build()
write()
import cover
cover.add(ROOT, ("ตลาดไม่ได้", "จ้องคุณอยู่"))  # bright first frame for the TikTok / IG cover
