#!/bin/bash
# Free dub tracks for videos 10+.  bash tools/dub/run_tr.sh <lang> <key> [key ...]  -> /tmp/dub/out/NN_<lang>.m4a
# Translations: tools/dub/tr/<lang>/<key>.txt (one line per EN phrase). Stories 18+: S.DUR.
R=/home/claude/fitnessanimator; cd $R; W=/tmp/dub; mkdir -p $W/out; L=$1; shift
declare -A DUR=([10]=314.867 [11]=240.067 [12]=297.1 [13]=204.534 [14]=212.067 [15]=204.0 [16]=185.1 [17]=164.0)   # length of the finished EN video
for key in "$@"; do n=${key:0:2}; D=${DUR[$n]}
  [ -f $W/out/${n}_$L.m4a ] && continue
  [ -z "$D" ] && D=$(cd videos/$key; python3 -c "import sys; sys.argv=['x','none']; import scenes as S; print(S.DUR)")
  python3 tools/dub/make_dub.py $L $key $W/${n}_$L.wav $D || { echo "FAIL $n $L"; continue; }
  if [ $n -ge 18 ]; then VO_OVERRIDE=$W/${n}_$L.wav python3 videos/_story/audio.py videos/$key $W/${n}_${L}_mix.wav
  else VDIR=$R/videos/$key LANG_MIX=b5vo VO_OVERRIDE=$W/${n}_$L.wav OUT_OVERRIDE=$W/${n}_${L}_mix.wav DUR_OVERRIDE=$D python3 engine/audio.py; fi
  ffmpeg -nostdin -v error -y -i $W/${n}_${L}_mix.wav -c:a aac -aac_tns 0 -b:a 192k $W/out/${n}_$L.m4a && rm -f $W/${n}_${L}_mix.wav && echo "OK $n $L"
done
