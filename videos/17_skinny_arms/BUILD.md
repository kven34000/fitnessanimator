# Сборка 17 · Why Your Arms Stay Skinny
1. `bash tools/setup_env.sh`; Piper-модель en_US-ryan-high в /home/claude/tts (huggingface rhasspy/piper-voices).
2. Голос: `python3 videos/_batch5/make_vo.py $PWD/videos/17_skinny_arms` → `python3 tools/es_dub/whisper_words.py videos/17_skinny_arms/vo/vo.wav videos/17_skinny_arms/vo/words.json`.
3. `cd videos/_batch5 && bash build.sh 17_skinny_arms "17 · Why Your Arms Stay Skinny" draft1`.
4. Стоп-кадры: `VDIR=$PWD/../17_skinny_arms python3 stills5.py /tmp/s $(VDIR=$PWD/../17_skinny_arms python3 seg_times.py 0.7)` (NPROC=1 при нехватке памяти).
5. QA: `NOSHEETS=1 python3 qa/qa.py b5:17_skinny_arms`; `python3 videos/_batch10/lint_tl.py videos/17_skinny_arms/timeline.py`.
