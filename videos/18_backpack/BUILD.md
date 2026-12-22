# Сборка 18
1. Kokoro: kokoro-v1.0.onnx и voices-v1.0.bin (github thewh1teagle/kokoro-onnx, релиз model-files-v1.0) в /home/claude/tts; `pip install kokoro-onnx soundfile num2words faster-whisper`.
2. `python3 videos/_story/make_vo_kokoro.py $PWD/videos/18_backpack bm_george 1.04`, затем `tools/es_dub/whisper_words.py vo/vo.wav vo/words.json`.
3. В папке ролика: `python3 ../_story/audio.py $PWD mix.wav`; `python3 scenes.py full out.mp4` (5 мин на 2 ядрах); ffmpeg mux.
4. Стоп-кадры: `python3 scenes.py sheet out.jpg 32` (по 2 кадра на фразу) или с моментами времени.
5. Лёгкая версия для чата: `ffmpeg -i out.mp4 -vf scale=1280:-2 -c:v libx264 -preset slow -crf 26 -c:a aac -b:a 128k -movflags +faststart light.mp4`.
6. Голос v3: `uv venv -p 3.11 /home/claude/cbx`; torch==2.6.0 torchaudio==2.6.0 (cpu index), `setuptools<81`, chatterbox-tts. `python3 _story/make_refs.py` (в `_story/voices/`), затем `/home/claude/cbx/bin/python _story/make_vo_chatter.py <ролик> <папка дублей> gen 2` (25 мин, при нехватке памяти просто перезапустить: дубли кэшируются), потом обычным python3 `… mix`, whisper_words, audio.py, scenes.py full, `_story/strayshots.py out.mp4`.
7. Голос v4: скачать creation `KLvdLjakqp` → `python3 _story/split_narrator.py <ролик> voice.mp3 <папка дублей>` → `make_vo_chatter.py <ролик> <папка дублей> mix` (`RECORDED = True` в vo_cast.py) → whisper_words, audio.py, scenes.py full.
