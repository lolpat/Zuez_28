"""OTM news "Bitcoin's quantum scare" (th), dark glowing timeline look. Scenes in work/quantum.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from quantum import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-btc-quantum-th", "mix_btcqth")
build()
