#!/bin/bash
# Mix for the Scale Method reel. Voice (default): Quentin at -16 LUFS (msnr-deep/work/mix.sh) + soft kit SFX, then our own
# code-made bed otm-grid/music/otm-bed-slow-dark_loop.mp3 8 dB under the voice with light ducking, final -16 LUFS.
# novoice: silent base + SFX + the bed, loudnorm -16 LUFS.
set -e
cd "$(dirname "$0")/../.."
D=${D:-otm-revenge}; M=mix_rv; T=$(cat $D/work/total.txt); SR=48000
MUS=${MUS:-owner-music/music2-vyzee-slowed_loop.mp3}   # owner's track (git-ignored), owner 2 Jan 2027: "use my music"
if [ "$1" = novoice ]; then
  ffmpeg -loglevel error -y -f lavfi -i anullsrc=r=$SR:cl=stereo -t $T -c:a pcm_s16le $D/work/base.wav
  python3 msnr-deep/work/mix_sfx.py $D ${M}_sfx
  F=$(python3 -c "print(max(0.5, $T - 1.6))")
  ffmpeg -loglevel error -y -i $MUS -i $D/assets/audio/${M}_sfx.wav -filter_complex \
   "[0:a]atrim=0:$T,asetpts=N/SR/TB,aresample=$SR,afade=t=in:d=0.4,afade=t=out:st=$F:d=1.6,volume=-3dB[m];[1:a]volume=2dB[s];[m][s]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[o]" \
   -map "[o]" -ar $SR -c:a pcm_s16le $D/assets/audio/$M.wav
else
  bash msnr-deep/work/mix.sh $D
  python3 msnr-deep/work/mix_sfx.py $D ${M}_sfx
  DUCK_RATIO=1.5 bash .claude/skills/news-video/scripts/add_music.sh $D/assets/audio/${M}_sfx.wav $MUS $D/assets/audio/$M.wav 4
fi
rm -f $D/assets/audio/${M}_sfx.wav
