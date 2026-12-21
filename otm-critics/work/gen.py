"""otm-critics (en): "Critics". Scenes in work/critics.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import critics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-critics", "mix_critics")
critics.build()
write()
import cover_en
cover_en.add(ROOT, ("CRITICS", ""))  # bright first frame for the Instagram cover
