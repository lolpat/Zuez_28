"""OTM mentor story ep1 "Learn each lesson once" (th). Scenes in work/mentor.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from mentor import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-mentor-ep1-th", "mix_mentor1th")
build()
