"""otm-eitherway (th): "You lose either way". Scenes in work/eitherway.py (captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import eitherway
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-eitherway-th", "mix_eitherwayth")
eitherway.build()
write()
