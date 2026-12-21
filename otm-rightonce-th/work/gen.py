"""otm-rightonce-th (th): "Right once". Scenes in work/rightonce.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import rightonce
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-rightonce-th", "mix_rightonceth")
rightonce.build()
write()
import cover
cover.add(ROOT, ("ผิด 6 ใน 10 ไม้", "แต่ยังกำไร"))  # bright first frame for the TikTok / IG cover
