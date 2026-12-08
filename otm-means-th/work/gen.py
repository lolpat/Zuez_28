"""OTM "Live below your means" (th), OTM motivation look. Scenes in work/means.py.
Writes ../index.html, work/cues.json and work/timing.json."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from means import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-means-th", "mix_meansth")
build()
