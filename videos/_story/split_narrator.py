# cut one long narrator recording (paid voice) into the parts of vo_narrator.PARTS: python3 split_narrator.py <video_dir> <voice.mp3> <takes_dir>
# -> <takes_dir>/NN_j_N.wav (24 kHz); cuts are made at the quietest point between the last word of a part and the first word of the next
import sys, os, re, difflib, subprocess, numpy as np, soundfile as sf
VD, SRC, TK = sys.argv[1:4]; sys.path.insert(0, VD); os.makedirs(TK, exist_ok=True)
from vo_narrator import PARTS; from num2words import num2words; from faster_whisper import WhisperModel
rd = lambda sr: np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', SRC, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
x16, x = rd(16000), rd(24000); SR = 24000
nm = lambda s: re.sub(r"[^a-z ]", '', re.sub(r'(\d+)', lambda q: ' ' + num2words(int(q[1])) + ' ', s.lower().replace(',', '').replace('-', ' '))).split()
W = []
for s in WhisperModel('small.en', device='cpu', compute_type='int8').transcribe(x16, word_timestamps=True, language='en')[0]:
    for w in s.words:
        q = nm(w.word); W += [(t, w.start + (w.end - w.start) * k / len(q), w.start + (w.end - w.start) * (k + 1) / len(q)) for k, t in enumerate(q)]
S = [(w, n) for n, (i, j, s) in enumerate(PARTS) for w in nm(s)]; m = {}
sm = difflib.SequenceMatcher(None, [a for a, _ in S], [w[0] for w in W], autojunk=False); print('match', round(sm.ratio(), 3), 'length', round(len(x) / SR, 1))
for t, a, b, c, d in sm.get_opcodes():
    if t == 'equal' or (t == 'replace' and b - a == d - c): m.update({a + k: c + k for k in range(b - a)})
    if t != 'equal': print(t, [q[0] for q in S[a:b]], [w[0] for w in W[c:d]], 'part', PARTS[S[min(a, len(S) - 1)][1]][:2])
F, Z = [], []
for n in range(len(PARTS)):
    k = [m[i] for i, (_, p) in enumerate(S) if p == n and i in m]; assert k, PARTS[n]; F.append(W[k[0]][1]); Z.append(W[k[-1]][2])
h = 240; e = np.convolve([np.abs(x[i:i + h]).mean() for i in range(0, len(x) - h, h)], np.ones(5) / 5, 'same'); cut = [0]
for n in range(len(PARTS) - 1):
    a, b = int(max(Z[n] - .12, F[n] + .1) * 100), int((F[n + 1] + .1) * 100); b = max(b, a + 3); cut.append((a + int(np.argmin(e[a:b]))) * h)
cut.append(len(x))
for n, (i, j, s) in enumerate(PARTS): sf.write(f'{TK}/{i:02d}_{j}_N.wav', x[cut[n]:cut[n + 1]], SR)
q = [e[c // h] for c in cut[1:-1]]; print('loudest cut', round(max(q), 4), 'at part', PARTS[int(np.argmax(q)) + 1][:2], 'speech level', round(float(np.percentile(e, 80)), 3))
