"""otm-goquiet-th (th): "Go quiet". Scenes in work/goquiet.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import goquiet
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-goquiet-th", "mix_goquietth")
goquiet.build()
write()
import cover
cover.add(ROOT, ("ออกจากกลุ่มเทรด", "แล้วเทรดดีขึ้น"))  # bright first frame for the TikTok / IG cover
