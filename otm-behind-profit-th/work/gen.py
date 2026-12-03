"""OTM "Behind the profit" (th), OTM motivation look. Scenes in work/behind.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from behind import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-behind-profit-th", "mix_behind1th")
build()
