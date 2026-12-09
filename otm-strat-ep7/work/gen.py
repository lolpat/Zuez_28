"""OTM STRATEGIES series, episode 7: Breaker Blocks (en). Scenes in work/ep7.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import ep7
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-strat-ep7", "mix_st7")
ep7.ep7()
write()
