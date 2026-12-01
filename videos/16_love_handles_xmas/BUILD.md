# Сборка 16 · Lose Love Handles by Christmas
1. `bash tools/setup_env.sh`; Piper-модель en_US-ryan-high в /home/claude/tts (huggingface rhasspy/piper-voices).
2. Голос: `python3 videos/_batch5/make_vo.py $PWD/videos/16_love_handles_xmas` → `python3 tools/es_dub/whisper_words.py videos/16_love_handles_xmas/vo/vo.wav videos/16_love_handles_xmas/vo/words.json`.
3. `cd videos/_batch5 && bash build.sh 16_love_handles_xmas "16 · Lose Love Handles by Christmas" draft1`.
4. Стоп-кадры: `VDIR=$PWD/../16_love_handles_xmas python3 stills5.py /tmp/s $(VDIR=$PWD/../16_love_handles_xmas python3 seg_times.py 0.7)` (NPROC=1 при нехватке памяти).
5. QA: `NOSHEETS=1 python3 qa/qa.py b5:16_love_handles_xmas`; `python3 videos/_batch10/lint_tl.py videos/16_love_handles_xmas/timeline.py`.
