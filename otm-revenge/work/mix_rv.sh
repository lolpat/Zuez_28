#!/bin/bash
# Music-only mix for Scale Method v1: our own code-made bed (otm-grid/music/otm-bed-slow-dark_loop.mp3) + soft kit SFX, -16 LUFS.
set -e
cd "$(dirname "$0")/../.."
D=otm-revenge; M=mix_rv; T=$(cat $D/work/total.txt); SR=48000
MUS=otm-grid/music/otm-bed-slow-dark_loop.mp3
ffmpeg -loglevel error -y -f lavfi -i anullsrc=r=$SR:cl=stereo -t $T -c:a pcm_s16le $D/work/base.wav
python3 msnr-deep/work/mix_sfx.py $D ${M}_sfx
F=$(python3 -c "print(max(0.5, $T - 1.6))")
ffmpeg -loglevel error -y -i $MUS -i $D/assets/audio/${M}_sfx.wav -filter_complex \
 "[0:a]atrim=0:$T,asetpts=N/SR/TB,aresample=$SR,afade=t=in:d=0.4,afade=t=out:st=$F:d=1.6,volume=-3dB[m];[1:a]volume=2dB[s];[m][s]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[o]" \
 -map "[o]" -ar $SR -c:a pcm_s16le $D/assets/audio/$M.wav
rm -f $D/assets/audio/${M}_sfx.wav
