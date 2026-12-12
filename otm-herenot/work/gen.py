"""otm-herenot (en): "Here, not here" trade-placement short. Scenes in work/herenot.py.
Render with OTM_TIKTOK=1: one file for TikTok and Instagram (content inside TikTok's safe zone)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import herenot
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-herenot", "mix_herenot")
G["MARK"] = "left: 56px; top: 196px; width: 60px;"
herenot.build()
write()
