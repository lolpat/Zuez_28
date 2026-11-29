"""OTM explainer: The Fed & gold (en), paper style. Scenes in work/fedgold.py, style in work/paper.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import fedgold
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "en", "otm-fed-gold", "mix_fed")
fedgold.build()
