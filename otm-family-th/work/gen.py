"""OTM story "The other side of the door" (th): for the families of traders. OTM motivation look, scenes in work/motiv.py.
Writes ../index.html, work/cues.json and work/timing.json."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from motiv import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-family-th", "mix_familyth")
build()
