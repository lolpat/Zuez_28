"""otm-fivemoves (th): "Five moves ahead". Scenes in work/fivemoves.py (captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import fivemoves
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-fivemoves-th", "mix_fivemovesth")
fivemoves.build()
write()
