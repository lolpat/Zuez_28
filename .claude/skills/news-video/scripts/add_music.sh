#!/bin/bash
# usage: add_music.sh <voice mix .wav> <music file> <out .wav> [music dB under voice, default 26]
# Lays an original instrumental bed under a finished voice mix (the -16 LUFS voice-only wav from mix.sh / mix_sfx.py):
#   - the music is trimmed to the voice length, high-passed at 150 Hz (no boomy bass), faded in (1.5 s) and out (3 s),
#   - set by one static gain to sit DB below the voice (measured LUFS vs LUFS),
#   - ducked a few dB more while the voice speaks (sidechain compressor keyed by the voice),
#   - then the sum gets one static gain back to -16 LUFS and a -1 dBFS look-ahead limiter.
set -e
V="$1"; M="$2"; O="$3"; UNDER="${4:-26}"; RATIO="${DUCK_RATIO:-6}"   # DUCK_RATIO=2 for lighter ducking
lufs() { ffmpeg -nostats -i "$1" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | awk '/I:/{print $2}'; }
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
FO=$(python3 -c "print(max(0.0, $DUR - 3.0))")
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
ffmpeg -v error -y -i "$M" -af "aresample=48000,aformat=channel_layouts=stereo,atrim=end=$DUR,highpass=f=150,afade=t=in:d=1.5,afade=t=out:st=$FO:d=3,apad=whole_dur=$DUR" \
  -ar 48000 -c:a pcm_f32le "$T/m.wav"
LV=$(lufs "$V"); LM=$(lufs "$T/m.wav")
GM=$(python3 -c "print(round(($LV) - $UNDER - ($LM), 2))")
ffmpeg -v error -y -i "$V" -i "$T/m.wav" -filter_complex "\
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[v][key];\
[1:a]volume=${GM}dB[m];\
[m][key]sidechaincompress=threshold=0.02:ratio=${RATIO}:attack=30:release=500:knee=4[md];\
[v][md]amix=inputs=2:normalize=0:duration=first[o]" -map "[o]" -ar 48000 -c:a pcm_f32le "$T/s.wav"
LS=$(lufs "$T/s.wav"); G=$(python3 -c "print(round(-16 - ($LS), 2))")
ffmpeg -v error -y -i "$T/s.wav" -af "volume=${G}dB,alimiter=limit=0.891:attack=5:release=100:asc=1:level=false" -ar 48000 -c:a pcm_s16le "$O"
echo "voice $LV LUFS, music gain ${GM} dB (${UNDER} dB under), final $(lufs "$O") LUFS -> $O"
