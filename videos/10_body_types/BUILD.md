# Сборка 10 · Every Body Type and How to Train for It
1. `bash tools/setup_env.sh`; Piper-модель en_US-ryan-high в /home/claude/tts (huggingface rhasspy/piper-voices).
2. Голос: `python3 videos/_batch5/make_vo.py $PWD/videos/10_body_types` → `python3 tools/es_dub/whisper_words.py videos/10_body_types/vo/vo.wav videos/10_body_types/vo/words.json`.
3. `cd videos/_batch5 && bash build.sh 10_body_types "10 · Every Body Type and How to Train for It" draft1`.
4. Стоп-кадры: `VDIR=$PWD/../10_body_types python3 stills5.py /tmp/s $(VDIR=$PWD/../10_body_types python3 seg_times.py 0.7)` (NPROC=1 при нехватке памяти).
5. QA: `NOSHEETS=1 python3 qa/qa.py b5:10_body_types`; `python3 videos/_batch10/lint_tl.py videos/10_body_types/timeline.py`.
