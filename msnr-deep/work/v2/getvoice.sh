#!/bin/bash
# Download a v2 voice take and fit it to <= 96.5 s (atempo up to 1.07). Usage: getvoice.sh <n> en|th '<media url>'
set -e
V="$(cd "$(dirname "$0")" && pwd)"; REPO="$(dirname "$(dirname "$(dirname "$V")")")"
SFX=""; [ "$2" = th ] && SFX="-th"; D="$REPO/msnr-deep-ep$1$SFX/work"; mkdir -p "$D"
curl -sS -o "$D/voice_raw.mp3" "$3"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/voice_raw.mp3")
AT=$(python3 -c "print(round(min(${MAXAT:-1.07}, max(1.0, $DUR / 96.5)), 3))")
ffmpeg -y -loglevel error -i "$D/voice_raw.mp3" -af "atempo=$AT" -c:a libmp3lame -b:a 192k "$D/voice.mp3"
echo "ep$1 $2 raw $DUR atempo $AT -> $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$D/voice.mp3")"
