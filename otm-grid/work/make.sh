#!/bin/bash
# One OTM GRID episode after work/voice.mp3 is in place: script -> align (+ gap repair) -> page -> voice mix + SFX + music.
# Usage: make.sh <n> en|th <music file> [nolign]      (render with render.sh)
set -e
V="$(cd "$(dirname "$0")" && pwd)"; REPO="$(dirname "$(dirname "$V")")"; MW="$REPO/msnr-deep/work"
N=$1; LG=$2; MUS=$3; SFX=""; MX="mix_grid$N"; [ "$LG" = th ] && SFX="-th" && MX="mix_grid${N}_th"
D="$REPO/otm-grid-ep$N$SFX"
mkdir -p "$D/assets/audio" "$D/assets/fonts" "$D/work"
[ -d "$D/assets/kit" ] || cp -r "$REPO/msnr-pro-ep1/assets/"{kit,vendor,otm_emblem.png} "$D/assets/"
cp "$REPO/otm-tree-th/assets/fonts/"* "$REPO/msnr-deep/fonts/"* "$D/assets/fonts/"
cp "$REPO/msnr-pro-ep1/"{hyperframes.json,package.json} "$D/" 2>/dev/null || true
python3 -c "import sys; sys.path.insert(0,'$V'); import gscripts; open('$D/work/script.txt','w').write(gscripts.EP[$N]['$LG'].strip()+'\n')"
[ "$4" = nolign ] || { python3 "$MW/align.py" $LG "$D" 2>&1 | grep -v Warning | tail -3; python3 "$MW/fixgap.py" "$D" 2>&1 | grep -v Warning; }
python3 "$V/build.py" $N $LG
bash "$MW/mix.sh" "$D"
python3 "$MW/mix_sfx.py" "$D" ${MX}_voice
# GRID default bed: otm-bed-slow-dark (owner's pick), 8 dB under the voice, light ducking
DUCK_RATIO=2 bash "$REPO/.claude/skills/news-video/scripts/add_music.sh" "$D/assets/audio/${MX}_voice.wav" "${MUS:-$REPO/otm-grid/music/otm-bed-slow-dark_loop.mp3}" "$D/assets/audio/$MX.wav" 8
