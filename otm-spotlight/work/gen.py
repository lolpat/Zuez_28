"""otm-spotlight (en): "The market isn't watching you". Scenes in work/spotlight.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import spotlight
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-spotlight", "mix_spotlight")
spotlight.build()
write()
import cover_en
cover_en.add(ROOT, ("THE MARKET", "ISN'T WATCHING YOU"))  # bright first frame for the Instagram cover
