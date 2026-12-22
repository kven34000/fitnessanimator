# synthetic reference voices (Kokoro) for the open Chatterbox model: no real person is imitated
import soundfile as sf
from kokoro_onnx import Kokoro
K=Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin')
T="Okay, listen to this! You are never going to believe what happened next. He picked it up, he looked at me, and he just started running. I mean, who does that? It was amazing!"
G="Listen to me, kid. I have been walking up that hill for sixty years. You do not quit. You go slow, you go steady, and one day you look back, and the hill is behind you."
for v in ('am_michael','am_fenrir','am_puck','am_adam','am_echo','bm_george','am_liam'):
    x,sr=K.create(T,voice=v,speed=1.08,lang='en-us' if v[0]=='a' else 'en-gb'); sf.write(f'voices/ref_{v}.wav',x,sr)
for v in ('bm_lewis','am_onyx','am_santa'):
    x,sr=K.create(G,voice=v,speed=.95,lang='en-us' if v[0]=='a' else 'en-gb'); sf.write(f'voices/ref_{v}.wav',x,sr)
for v, t in (('bf_isabella', "Oh, sit down, dear, and have some tea. I have seen a lot of winters, you know. This one is my favourite, because you came to visit me. Now tell me everything."), ('af_sky', "Hey! Are you coming or not? I told you we would be late! Look, look, I can do it too. Watch me. One, two, three. See? I told you!")):
    x, sr = K.create(t, voice=v, speed=.92 if v[0] == 'b' else 1.1, lang='en-us' if v[0] == 'a' else 'en-gb'); sf.write(f'voices/ref_{v}.wav', x, sr)
