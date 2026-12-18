"""otm-pause (th): story short "Need leaks". Scenes in work/pause.py; stills prepared by work/stills.py.
Render with OTM_TIKTOK=1: the captions, overlays and outro sit inside the safe zone, the paintings stay full-bleed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import pause
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-pause-th", "mix_pauseth")
G["MARK"] = "left: 56px; top: 210px; width: 64px;"
pause.build()
write()
