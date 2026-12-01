"""OTM mentor story ep1 "Learn each lesson once" (en). Scenes in work/mentor.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from mentor import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-mentor-ep1", "mix_mentor1")
build()
