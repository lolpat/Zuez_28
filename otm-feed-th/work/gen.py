"""otm-feed-th (th): "Your feed is your circle". Scenes in work/feed.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import feed
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-feed-th", "mix_feedth")
feed.build()
write()
import cover
cover.add(ROOT, ("ฟีดของคุณ", "คือวงของคุณ"))  # bright first frame for the TikTok / IG cover
