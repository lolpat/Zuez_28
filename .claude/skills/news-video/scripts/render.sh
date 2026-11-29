#!/bin/bash
# usage: render.sh <project dir> <out dir>
# gen -> voice mix -> sfx mix -> render <out>/<name>.mp4 (IG, full frame) and <out>/<name>-tiktok.mp4 (paper full-bleed,
# content at 80%), then a 4x4 frame sheet <out>/<name>_sheet.png, loudness and duplicate-id checks.
set -e
D="$1"; OUT="$2"; N=$(basename "$D"); mkdir -p "$OUT"
cd "$D"
python3 work/gen.py && bash work/mix.sh >/dev/null && python3 work/mix_sfx.py >/dev/null
npx --yes hyperframes@0.8.214 render -o "$OUT/$N.mp4" --quiet 2>&1 | grep -iE "error|fail" | head -5 || true
PAPER_TIKTOK=1 python3 work/gen.py >/dev/null
npx --yes hyperframes@0.8.214 render -o "$OUT/$N-tiktok.mp4" --quiet 2>&1 | grep -iE "error|fail" | head -5 || true
python3 work/gen.py >/dev/null            # leave the normal index.html in the repo
T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT/$N.mp4")
mkdir -p "$OUT/${N}_f"; L=""
for k in $(seq 0 15); do t=$(python3 -c "print('%.2f'%(0.4+$T*$k/16))"); ffmpeg -v error -y -ss $t -i "$OUT/$N.mp4" -frames:v 1 -vf scale=270:-1 "$OUT/${N}_f/f$k.png"; L="$L file $OUT/${N}_f/f$k.png"; done
(for k in $(seq 0 15); do echo "file $OUT/${N}_f/f$k.png"; done) > "$OUT/${N}_f/l.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$OUT/${N}_f/l.txt" -vf "tile=4x4" -frames:v 1 "$OUT/${N}_sheet.png"
echo "$N  $T s  $(ffmpeg -nostats -i "$OUT/$N.mp4" -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1 | xargs)  dup-ids:$(grep -o 'id="[^"]*"' index.html | sort | uniq -d | wc -l)"
echo "sheet: $OUT/${N}_sheet.png   files: $OUT/$N.mp4  $OUT/$N-tiktok.mp4"
