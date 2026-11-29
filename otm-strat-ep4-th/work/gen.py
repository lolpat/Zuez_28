"""OTM STRATEGIES series, episode 4: Support & Resistance (th):
the answer to ep 3's quiz, zones not lines, the reaction rule, touches weaken a level, role reversal, a gold
example, the save-this recap, the think-along quiz and the follow-for-more outro. Scenes in work/strat.py (ep4). Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import strat
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-strat-ep4-th", "mix_st4th")
strat.ep4()
write()
