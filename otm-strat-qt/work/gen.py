"""OTM STRATEGIES bonus episode: Quarterly Theory (en). Scenes in work/qt.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import qt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-strat-qt", "mix_stqt")
qt.ep()
write()
