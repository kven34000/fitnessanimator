# Free English voice (Kokoro-82M, onnx), phrase by phrase. python3 make_vo_kokoro.py <video_dir> [voice] [speed]
# -> <dir>/vo/vo.wav, segs.json (start/end of every phrase), dur.txt. Optional <dir>/vo_style.py: PAUSE={i:sec}, SPEED={i:x}, VOICE={i:name}, SAY={i:text}
import sys, os, json, re, runpy
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from num2words import num2words
VD = sys.argv[1]; VOICE0 = sys.argv[2] if len(sys.argv) > 2 else 'bm_george'; SP0 = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
sys.path.insert(0, VD)
from script_en import SEG
ST = runpy.run_path(f'{VD}/vo_style.py') if os.path.exists(f'{VD}/vo_style.py') else {}
K = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
LEAD, GAP = 0.25, 0.32
clean = lambda s: re.sub(r'(\d+)', lambda m: num2words(int(m.group(1))), s)
parts, segs, SR = [], [], 24000
t = LEAD; parts.append(np.zeros(int(LEAD * SR), np.float32))
for i, (_, s) in enumerate(SEG):
    v = ST.get('VOICE', {}).get(i, VOICE0); sp = ST.get('SPEED', {}).get(i, 1.0) * SP0
    x, SR = K.create(clean(ST.get('SAY', {}).get(i, s)), voice=v, speed=sp, lang='en-gb' if str(v)[0] == 'b' else 'en-us')
    nz = np.nonzero(np.abs(x) > 0.008)[0]; x = x[max(0, nz[0] - 240): nz[-1] + 900].astype(np.float32)
    segs.append((round(t, 3), round(t + len(x) / SR, 3)))
    g = ST.get('PAUSE', {}).get(i, GAP)
    parts += [x, np.zeros(int(g * SR), np.float32)]; t += len(x) / SR + int(g * SR) / SR
b = np.concatenate(parts); b = b / np.abs(b).max() * 0.92
os.makedirs(f'{VD}/vo', exist_ok=True)
sf.write(f'{VD}/vo/vo.wav', b, SR, subtype='PCM_16'); json.dump(segs, open(f'{VD}/vo/segs.json', 'w')); open(f'{VD}/vo/dur.txt', 'w').write(str(round(len(b) / SR, 3)))
print(round(len(b) / SR, 1), 's', len(segs), 'phrases')
