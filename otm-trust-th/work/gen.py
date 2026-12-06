"""OTM "Dinner with Satan" (th): blind trust, re-made in the OTM motivation look. Scenes in work/trust.py.
Writes ../index.html, work/cues.json and work/timing.json."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from trust import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-trust-th", "mix_trustth")
build()
