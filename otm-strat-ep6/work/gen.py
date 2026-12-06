"""OTM STRATEGIES series, episode 6: Order Blocks (en): the answer to ep 5's quiz, zone vs order block, how to mark one,
the three validity checks, the best ones, the liquidity trap, two entries, a gold example (no trade prices), the save-this
recap, the think-along quiz and the follow-for-more outro. Scenes in work/strat.py (ep6). Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import strat
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-strat-ep6", "mix_st6")
strat.ep6()
write()
