"""OTM "Learn each lesson once" (th), OTM motivation look. Scenes in work/lesson.py. Writes ../index.html, cues, timing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
from lesson import build
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-lesson-once-th", "mix_lesson1th")
build()
