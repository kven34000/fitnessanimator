# make.sh <slug> <workdir> : audio + picture + 1080p + 720p for the chat
set -e; V=/home/claude/fitnessanimator/videos/$1; O=/home/claude/an/$2; mkdir -p $O; cd $V
python3 ../_story/audio.py $V $O/mix.wav; python3 scenes.py full $O/v.mp4
ffmpeg -nostdin -v error -y -i $O/v.mp4 -i $O/mix.wav -c:v copy -c:a aac -b:a 192k -shortest $O/full.mp4
ffmpeg -nostdin -v error -y -i $O/full.mp4 -vf scale=1280:720 -c:v libx264 -preset veryfast -crf 27 -maxrate 1100k -bufsize 2200k -c:a aac -b:a 128k -movflags +faststart $O/small.mp4
rm -f $O/v.mp4; ls -la $O; echo MADE $1
