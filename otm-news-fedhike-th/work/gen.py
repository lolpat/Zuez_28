"""otm-news-fedhike (th): paper-style news explainer. Scenes in work/scenes.py, style in work/paper.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import scenes
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-news-fedhike-th", "mix_mnewsfedhiketh")
scenes.build()
