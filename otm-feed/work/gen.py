"""otm-feed (en): "Your feed is your circle". Scenes in work/feed.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import feed
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-feed", "mix_feed")
feed.build()
write()
import cover_en
cover_en.add(ROOT, ("YOUR FEED IS", "YOUR CIRCLE"))  # bright first frame for the Instagram cover
