"""OTM STRATEGIES series, episode 5: Supply & Demand (th):
the answer to ep 4's quiz, what supply and demand zones are, how to draw one (strong move, base, DBR / RBD, bodies to
the furthest wick), what makes a zone strong, fresh zones, a gold example (no trade prices), the save-this recap, the
think-along quiz and the follow-for-more outro. Scenes in work/strat.py (ep5). Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import strat
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-strat-ep5-th", "mix_st5th")
strat.ep5()
write()
