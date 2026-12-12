"""otm-cheetah-th (th): storybook short "The cheetah doesn't race dogs". Scenes in work/cheetah.py; clips re-timed by work/clips.py.
Render with OTM_TIKTOK=1: the captions and the outro sit inside TikTok's safe zone, the paintings stay full-bleed."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import cheetah
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-cheetah-th", "mix_cheetahth")
G["MARK"] = "left: 56px; top: 210px; width: 64px;"
cheetah.build()
write()
