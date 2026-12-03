"""OTM "Behind the profit" (en), OTM motivation look. Scenes in work/behind.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from behind import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-behind-profit", "mix_behind1")
build()
