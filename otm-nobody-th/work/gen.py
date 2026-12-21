"""otm-nobody-th (th): "Nobody is coming". Scenes in work/nobody.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import nobody
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-nobody-th", "mix_nobodyth")
nobody.build()
write()
import cover
cover.add(ROOT, ("ไม่มีใคร", "มาช่วยคุณ"))  # bright first frame for the TikTok / IG cover
