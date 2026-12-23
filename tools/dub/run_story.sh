#!/bin/bash
# ES+FR+AR dubs of one story (18+), music computed once.  bash tools/dub/run_story.sh <key> [langs]  -> /tmp/dub/out/NN_<lang>.m4a
R=/home/claude/fitnessanimator; cd $R; W=/tmp/dub; mkdir -p $W/out; key=$1; n=${key:0:2}; L=${2:-"es fr ar"}; LIST=""
D=$(cd videos/$key; python3 -c "import sys; sys.argv=['x','none']; import scenes as S; print(S.DUR)")
for l in $L; do [ -f $W/out/${n}_$l.m4a ] && continue; python3 -W ignore tools/dub/make_dub.py $l $key $W/${n}_$l.wav $D || { echo "FAIL $n $l"; continue; }; LIST="$LIST${LIST:+|}$W/${n}_$l.wav>$W/${n}_${l}_mix.wav"; done
[ -z "$LIST" ] && exit; VO_LIST="$LIST" python3 videos/_story/audio.py $R/videos/$key /dev/null > /dev/null || echo "FAIL $n mix"
for l in $L; do [ -f $W/${n}_${l}_mix.wav ] && ffmpeg -nostdin -v error -y -i $W/${n}_${l}_mix.wav -c:a aac -aac_tns 0 -b:a 192k $W/out/${n}_$l.m4a && rm -f $W/${n}_${l}_mix.wav && echo "OK $n $l"; done
