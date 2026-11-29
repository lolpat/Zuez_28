#!/bin/bash
# usage: new_project.sh <slug>        e.g. new_project.sh otm-news-cpi
# Creates <slug> (English) and <slug>-th (Thai) in the repo root from the skill template, with the OTM kit, fonts,
# emblem and a gen.py that calls work/scenes.py:build(). Run from the repo root.
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"
SLUG="$1"; [ -z "$SLUG" ] && { echo "usage: new_project.sh <slug>"; exit 1; }
KIT=$(ls -d otm-fed-gold 2>/dev/null || ls -d otm-strat-ep3)
for L in en th; do
  sfx=""; [ $L = th ] && sfx="-th"; D=$SLUG$sfx
  mkdir -p $D/work $D/assets/audio $D/assets/pics
  cp -r $KIT/assets/kit $KIT/assets/vendor $KIT/assets/otm_emblem.png $KIT/assets/otm_logo.png $D/assets/
  cp -r otm-fed-gold-th/assets/fonts $D/assets/
  cp $KIT/hyperframes.json $KIT/package.json $D/
  cp $K/template/work/*.py $K/template/work/mix.sh $D/work/
  TH=""; [ $L = th ] && TH=th
  MIX=mix_$(echo "$SLUG" | tr -cd 'a-z0-9' | tail -c 12)$TH
  sed -i "s/MIXNAME/$MIX/g" $D/work/mix_sfx.py
  cat > $D/work/gen.py <<G
"""$SLUG ($L): paper-style news explainer. Scenes in work/scenes.py, style in work/paper.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from otm import *
import scenes
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
init(ROOT, "$L", "$D", "$MIX")
scenes.build()
G
  echo "created $D (mix $MIX)"
done
echo "next: write $SLUG/work/script.txt and $SLUG-th/work/script.txt, then work/scenes.py (start from work/example_fedgold.py)"
