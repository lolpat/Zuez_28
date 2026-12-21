"""otm-tree-th (th): "Plant the tree". Scenes in work/tree.py (shared helpers in work/motlib.py, captions in work/pause_caps.py).
Render with OTM_TIKTOK=1 (everything inside the safe zone; one file for TikTok and Instagram)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import tree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-tree-th", "mix_treeth")
tree.build()
write()
import cover
cover.add(ROOT, ("เวลา คือ", "EDGE ที่แท้จริง"))  # bright first frame for the TikTok / IG cover
