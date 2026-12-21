"""otm-notnormal (en): "Not normal". Scenes in work/notnormal.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import notnormal
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-notnormal", "mix_notnormal")
notnormal.build()
write()
import cover_en
cover_en.add(ROOT, ("NOT NORMAL", ""))  # bright first frame for the Instagram cover
