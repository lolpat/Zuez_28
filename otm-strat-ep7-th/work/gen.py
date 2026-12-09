"""OTM STRATEGIES series, episode 7: Breaker Blocks (th). Scenes in work/ep7.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import ep7
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-strat-ep7-th", "mix_st7th")
ep7.ep7()
write()
