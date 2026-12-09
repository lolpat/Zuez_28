"""OTM STRATEGIES bonus episode: Quarterly Theory (th). Scenes in work/qt.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import qt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-strat-qt-th", "mix_stqtth")
qt.ep()
write()
