#!/bin/bash
# Render one OTM GRID episode to otm-grid/out/. Usage: render.sh <n> en|th
set -e
V="$(cd "$(dirname "$0")" && pwd)"; REPO="$(dirname "$(dirname "$V")")"
N=$1; LG=$2; SFX=""; [ "$LG" = th ] && SFX="-th"
D="$REPO/otm-grid-ep$N$SFX"; mkdir -p "$REPO/otm-grid/out"
cd "$D" && npx --yes hyperframes@0.8.214 render -o "out.mp4" --quiet >/dev/null 2>&1
cp out.mp4 "$REPO/otm-grid/out/otm-grid-ep$N-$LG.mp4"
echo "rendered grid ep$N $LG"
