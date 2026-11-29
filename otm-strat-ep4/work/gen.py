"""OTM STRATEGIES series, episode 4: Support & Resistance (en):
the answer to ep 3's quiz, zones not lines, the reaction rule, touches weaken a level, role reversal, a gold
example, the save-this recap, the think-along quiz and the follow-for-more outro. Scenes in work/strat.py (ep4). Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import strat
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-strat-ep4", "mix_st4")
strat.ep4()
write()
