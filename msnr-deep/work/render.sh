#!/bin/bash
# Render one episode to out/ (MP4) and copy it to msnr-deep/out/. Usage: render.sh <n> en|th
set -e
W="$(cd "$(dirname "$0")" && pwd)"; REPO="$(dirname "$(dirname "$W")")"
N=$1; LG=$2; SFX=""; [ "$LG" = th ] && SFX="-th"
D="$REPO/msnr-deep-ep$N$SFX"; mkdir -p "$REPO/msnr-deep/out"
cd "$D" && npx --yes hyperframes@0.8.214 render -o "out.mp4" --quiet >/dev/null 2>&1
cp out.mp4 "$REPO/msnr-deep/out/msnr-deep-ep$N-$LG.mp4"
echo "rendered ep$N $LG"
