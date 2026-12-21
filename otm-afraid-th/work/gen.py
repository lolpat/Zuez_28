"""otm-afraid-th (th): "Afraid to win". Scenes in work/afraid.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import afraid
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-afraid-th", "mix_afraidth")
afraid.build()
write()
import cover
cover.add(ROOT, ("เขาไม่ได้กลัวแพ้", "เขากลัวชนะ"))  # bright first frame for the TikTok / IG cover
