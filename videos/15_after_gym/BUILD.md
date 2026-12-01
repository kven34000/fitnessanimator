# Сборка 15 · 8 Things After the Gym That Kill Your Gains
1. `bash tools/setup_env.sh`; Piper-модель en_US-ryan-high в /home/claude/tts (huggingface rhasspy/piper-voices).
2. Голос: `python3 videos/_batch5/make_vo.py $PWD/videos/15_after_gym` → `python3 tools/es_dub/whisper_words.py videos/15_after_gym/vo/vo.wav videos/15_after_gym/vo/words.json`.
3. `cd videos/_batch5 && bash build.sh 15_after_gym "15 · 8 Things After the Gym That Kill Your Gains" draft1`.
4. Стоп-кадры: `VDIR=$PWD/../15_after_gym python3 stills5.py /tmp/s $(VDIR=$PWD/../15_after_gym python3 seg_times.py 0.7)` (NPROC=1 при нехватке памяти).
5. QA: `NOSHEETS=1 python3 qa/qa.py b5:15_after_gym`; `python3 videos/_batch10/lint_tl.py videos/15_after_gym/timeline.py`.
