#!/bin/bash
# Mix for 'The market is not against you'. Usage: bash otm-notagainst/work/mix_na.sh otm-notagainst|otm-notagainst-th mix_na|mix_na_th [novoice]
# Voice (default): ElevenLabs voice at -16 LUFS (msnr-deep/work/mix.sh) + soft kit SFX, then the owner's music2
#   (git-ignored, never committed) 4 dB under the voice with light ducking (add_music.sh), final -16 LUFS.
# novoice: silent base + SFX + music2, loudnorm to -16 LUFS.
set -e
cd "$(dirname "$0")/../.."
D=$1; M=$2; T=$(cat $D/work/total.txt); SR=48000
MUS=owner-music/music2-vyzee-slowed_loop.mp3
if [ "$3" = novoice ]; then
  ffmpeg -loglevel error -y -f lavfi -i anullsrc=r=$SR:cl=stereo -t $T -c:a pcm_s16le $D/work/base.wav
  python3 msnr-deep/work/mix_sfx.py $D ${M}_sfx
  F=$(python3 -c "print(max(0.5, $T - 1.6))")
  ffmpeg -loglevel error -y -i $MUS -i $D/assets/audio/${M}_sfx.wav -filter_complex \
   "[0:a]atrim=0:$T,asetpts=N/SR/TB,aresample=$SR,afade=t=in:d=0.6,afade=t=out:st=$F:d=1.6,volume=-3dB[m];[1:a]volume=2dB[s];[m][s]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[o]" \
   -map "[o]" -ar $SR -c:a pcm_s16le $D/assets/audio/$M.wav
else
  bash msnr-deep/work/mix.sh $D
  python3 msnr-deep/work/mix_sfx.py $D ${M}_sfx
  DUCK_RATIO=1.5 bash .claude/skills/news-video/scripts/add_music.sh $D/assets/audio/${M}_sfx.wav $MUS $D/assets/audio/$M.wav 4
fi
rm -f $D/assets/audio/${M}_sfx.wav
echo "$D/assets/audio/$M.wav"
