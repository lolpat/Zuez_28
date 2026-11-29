"""OTM explainer: The Fed & gold (th), paper style. Scenes in work/fedgold.py, style in work/paper.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import fedgold
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "th", "otm-fed-gold-th", "mix_fedth")
fedgold.build()
