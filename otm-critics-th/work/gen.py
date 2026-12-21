"""otm-critics-th (th): "Critics". Scenes in work/critics.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import critics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-critics-th", "mix_criticsth")
critics.build()
write()
import cover
cover.add(ROOT, ("ตอนที่เพื่อน", "หัวเราะใส่คุณ"))  # bright first frame for the TikTok / IG cover
