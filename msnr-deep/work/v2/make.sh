#!/bin/bash
# One MSNR DEEP DIVE v2 episode, after work/voice.mp3 is in place: script -> align -> page -> voice mix + soft SFX.
# Usage: make.sh <n> en|th [nolign]     (render with ../render.sh)
set -e
V="$(cd "$(dirname "$0")" && pwd)"; W="$(dirname "$V")"; REPO="$(dirname "$(dirname "$W")")"
N=$1; LG=$2; SFX=""; MX="mix_deep$N"; [ "$LG" = th ] && SFX="-th" && MX="mix_deep${N}_th"
D="$REPO/msnr-deep-ep$N$SFX"
mkdir -p "$D/assets/audio" "$D/assets/fonts"
[ -d "$D/assets/kit" ] || cp -r "$REPO/msnr-pro-ep1/assets/"{kit,vendor,otm_emblem.png} "$D/assets/"
cp "$REPO/otm-tree-th/assets/fonts/"* "$W/../fonts/"* "$D/assets/fonts/"
cp "$REPO/msnr-pro-ep1/"{hyperframes.json,package.json} "$D/" 2>/dev/null || true
python3 "$V/script.py" $N $LG
[ "$3" = nolign ] || { python3 "$W/align.py" $LG "$D" 2>&1 | grep -v Warning | tail -4
  python3 "$W/fixgap.py" "$D" 2>&1 | grep -v Warning; }   # repair stretches whisper dropped
python3 "$V/build.py" $N $LG
bash "$W/mix.sh" "$D"
python3 "$W/mix_sfx.py" "$D" $MX
