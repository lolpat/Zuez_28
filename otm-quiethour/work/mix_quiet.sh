#!/bin/bash
# Voice-free mix: owner's music2 (git-ignored, never committed) + soft kit SFX, final -16 LUFS.
# Usage: bash otm-quiethour/work/mix_quiet.sh otm-quiethour|otm-quiethour-th mix_quiet|mix_quiet_th
set -e
cd "$(dirname "$0")/../.."
D=$1; M=$2; T=$(cat $D/work/total.txt)
SR=$(python3 -c "import soundfile as sf;print(sf.info('$D/assets/kit/whoosh-short_1.wav').samplerate)")
ffmpeg -loglevel error -y -f lavfi -i anullsrc=r=$SR:cl=stereo -t $T -c:a pcm_s16le $D/work/base.wav
python3 msnr-deep/work/mix_sfx.py $D ${M}_sfx
F=$(python3 -c "print(max(0.5, $T - 1.6))")
ffmpeg -loglevel error -y -i owner-music/music2-vyzee-slowed_loop.mp3 -i $D/assets/audio/${M}_sfx.wav -filter_complex \
 "[0:a]atrim=0:$T,asetpts=N/SR/TB,aresample=$SR,afade=t=in:d=0.6,afade=t=out:st=$F:d=1.6,volume=-3dB[m];[1:a]volume=2dB[s];[m][s]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[o]" \
 -map "[o]" -ar $SR -c:a pcm_s16le $D/assets/audio/$M.wav
rm -f $D/assets/audio/${M}_sfx.wav
echo "$D/assets/audio/$M.wav"
