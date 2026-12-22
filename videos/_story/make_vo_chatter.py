# Free expressive voice (open model Chatterbox Turbo, CPU). Run with the venv python: /home/claude/cbx/bin/python make_vo_chatter.py <video_dir>
# takes go to <TK>/ (cached), the best take = whisper hears the right words + the liveliest intonation. Then vo.wav, segs.json, dur.txt
import sys, os, json, re, runpy, difflib, subprocess
import numpy as np, soundfile as sf
VD = sys.argv[1]; TK = sys.argv[2]; STAGE = sys.argv[3]; sys.path.insert(0, VD); os.makedirs(TK, exist_ok=True); HERE = os.path.dirname(os.path.abspath(__file__))
from script_en import SEG
C = runpy.run_path(f'{VD}/vo_cast.py')
PARTS = [(i, j, sp, s) for i, (_, t) in enumerate(SEG) for j, (sp, s) in enumerate(C['CAST'].get(i, [('N', t)]))]
f = lambda i, j, k: f'{TK}/{i:02d}_{j}_{k}.wav'
if STAGE == 'gen':
    import torch; torch.set_num_threads(2)
    from chatterbox.tts_turbo import ChatterboxTurboTTS as M
    m = M.from_pretrained('cpu')
    for sp, ref in C['REF'].items():
        if sp == 'N' and C.get('RECORDED'): continue
        todo = [(i, j, s, k) for i, j, q, s in PARTS if q == sp for k in range(int(sys.argv[4])) if not os.path.exists(f(i, j, k))]
        if not todo: continue
        m.prepare_conditionals(f'{HERE}/voices/ref_{ref}.wav', exaggeration=.6)
        for i, j, s, k in todo: torch.manual_seed(100 + k * 7 + i); sf.write(f(i, j, k), m.generate(s, temperature=.85).squeeze().numpy(), m.sr); print('@', i, j, k, flush=True)
    print('@ done')
else:
    from faster_whisper import WhisperModel; from num2words import num2words; from scipy.signal import resample_poly
    W = WhisperModel('base.en', device='cpu', compute_type='int8'); nm = lambda s: re.sub(r"[^a-z ]", '', re.sub(r'(\d+)', lambda q: ' ' + num2words(int(q[1])) + ' ', s.lower().replace(',', '').replace('-', ' '))).split()
    rep = {}; SR = 24000
    def trim(x): a = np.nonzero(np.abs(x) > .012 * np.abs(x).max() + .003)[0]; return x[max(0, a[0] - 300):a[-1] + 1400]
    def spread(x):
        x = x / np.abs(x).max(); n = 960; r = []
        for a in range(0, len(x) - n, 480):
            w = x[a:a + n] * np.hanning(n)
            if (w ** 2).mean() < 1e-3: continue
            c = np.correlate(w, w, 'full')[n - 1:]; k = 60 + c[60:400].argmax()
            if c[k] > .45 * c[0]: r.append(12 * np.log2(SR / k))
        return np.percentile(r, 90) - np.percentile(r, 10) if len(r) > 8 else 0
    best = {}
    for i, j, sp, s in PARTS:
        rec = f'{TK}/{i:02d}_{j}_N.wav'   # recorded narrator (split_narrator.py) wins over the free takes
        if sp == 'N' and os.path.exists(rec) and C.get('RECORDED'): best[i, j] = (1, 'N', 1, '', trim(sf.read(rec)[0])); continue
        c = []
        for k in range(9):
            if not os.path.exists(f(i, j, k)): break
            x, _ = sf.read(f(i, j, k)); x = trim(x); h = nm(''.join(q.text for q in W.transcribe(resample_poly(x, 2, 3).astype(np.float32), beam_size=1)[0])); w = nm(s)
            r = difflib.SequenceMatcher(None, w, h, autojunk=False).ratio(); d = len(x) / SR; ex = .25 + .36 * len(w)
            c.append((r - max(0, d / ex - 1.35) * .5 + .006 * min(14, spread(x)), k, round(r, 2), ' '.join(h), x))
        c.sort(key=lambda q: -q[0]); best[i, j] = c[0]
        if c[0][2] < .93: print('CHECK', i, j, sp, c[0][2], '|', s, '|', c[0][3])
    out = [np.zeros(int(.2 * SR))]; segs = []; t = .2
    for i, (_, s) in enumerate(SEG):
        P = [p for p in PARTS if p[0] == i]; a = t
        for n, (_, j, sp, _) in enumerate(P):
            x = best[i, j][4]; x = x / (np.sqrt((x[np.abs(x) > .02] ** 2).mean()) + 1e-9) * .11; tp = C['TEMPO'][sp] * C['SLOW'].get(i, 1)
            sf.write(f'{TK}/_a.wav', x, SR); subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', f'{TK}/_a.wav', '-af', f'atempo={tp}', '-ar', str(SR), f'{TK}/_b.wav'], check=True); x, _ = sf.read(f'{TK}/_b.wav')
            x[:120] *= np.linspace(0, 1, 120); x[-600:] *= np.linspace(1, 0, 600)
            if n: g = np.zeros(int(C['INNER'] * SR)); out.append(g); t += len(g) / SR
            out.append(x); t += len(x) / SR
        segs.append((round(a, 3), round(t - .03, 3))); g = np.zeros(int(C['PAUSE'].get(i, C['GAP']) * SR)); out.append(g); t += len(g) / SR
    b = np.concatenate(out); b = b / np.abs(b).max() * .92; os.makedirs(f'{VD}/vo', exist_ok=True)
    sf.write(f'{VD}/vo/vo.wav', b, SR, subtype='PCM_16'); json.dump(segs, open(f'{VD}/vo/segs.json', 'w')); open(f'{VD}/vo/dur.txt', 'w').write(str(round(len(b) / SR, 3))); print(round(len(b) / SR, 1), 's')
