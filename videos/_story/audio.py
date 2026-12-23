# Score + SFX + voice for the story engine. All synthesised (numpy), no samples. python3 audio.py <video_dir> <out.wav>
import sys, os, json, math, subprocess
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; rng = np.random.default_rng(5)
VD = sys.argv[1]; OUT = sys.argv[2]; sys.argv = ['x', 'none']; sys.path.insert(0, VD)
import scenes as S
N = int((S.DUR + 1) * SR); T, at = S.T, S.at
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, min(hi, SR / 2 - 200)], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def ts(d): return np.arange(int(d * SR)) / SR
def nz(d): return rng.normal(0, 1, int(d * SR))
def env(t, a, d): return np.minimum(t / max(a, 1e-4), 1) * np.exp(-np.maximum(t - a, 0) / d)
def swp(t, f0, f1, k): f = f1 + (f0 - f1) * np.exp(-t * k); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def norm(x, g=1.): return x / (np.abs(x).max() + 1e-9) * g
def stone(f): t = ts(.12); return norm(sum(np.sin(2 * np.pi * f * m * t) * np.exp(-t * q) * g for m, q, g in ((1, 55, 1), (2.76, 80, .6), (4.1, 120, .35))) + nz(.12) * np.exp(-t * 400) * .5)
def mk(n, i=0):
    j = 1 + .12 * math.sin(i * 2.4)
    if n == 'whoosh': t = ts(.42); u = t / .42; return norm(lp(bp(nz(.42), 250, 3800 * j), 3200 * j) * np.sin(np.pi * u ** .75) ** 2, .55)
    if n == 'tick': t = ts(.03); return norm(hp(nz(.03), 3000) * np.exp(-t * 220), .12)
    if n == 'click': t = ts(.05); return norm(np.sin(2 * np.pi * 1700 * j * t) * np.exp(-t * 120) + .4 * nz(.05) * np.exp(-t * 300), .35)
    if n == 'step': t = ts(.13); return norm(lp(nz(.13), 900 * j) * np.exp(-t * 45) + swp(t, 130, 70, 30) * np.exp(-t * 35), .32)
    if n == 'march': t = ts(.2); return norm(lp(nz(.2), 1500 * j) * np.exp(-t * 32) + swp(t, 120, 55, 30) * np.exp(-t * 22), .5)
    if n == 'snowstep': t = ts(.24); return norm(bp(nz(.24), 900, 5200) * np.exp(-((t - .06) / .06) ** 2) * (1 + .6 * np.sign(np.sin(t * 700))), .28)
    if n == 'thud': t = ts(.45); return norm(swp(t, 120 * j, 42, 16) * np.exp(-t * 11) + .35 * lp(nz(.45), 500) * np.exp(-t * 28), .8)
    if n == 'slam': t = ts(.9); return norm(swp(t, 160, 44, 14) * np.exp(-t * 6) + .5 * lp(nz(.9), 2600) * np.exp(-t * 24) + .12 * bp(nz(.9), 1500, 6000) * np.exp(-t * 9), .75)
    if n == 'boom': t = ts(2.2); return norm(np.tanh(2 * swp(t, 110, 30, 7)) * np.exp(-t * 2.6) + .6 * lp(nz(2.2), 900) * np.exp(-t * 9) + .2 * bp(nz(2.2), 700, 5000) * np.exp(-t * 6), 1.)
    if n == 'pebble': return stone(1500 * j) * .45
    if n == 'pebbles':
        o = np.zeros(int(4.2 * SR))
        for k in range(330):
            a = int(min(3.9, abs(rng.normal(1.1, .8))) * SR); s = stone(rng.uniform(1000, 2600)) * rng.uniform(.05, .3); o[a:a + len(s)] += s[:len(o) - a]
        return norm(o, .7)
    if n == 'coin': t = ts(.7); return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * q) for f, q in ((2350, 7), (3940, 9), (5620, 14))), .22)
    if n == 'snap': t = ts(.35); return norm(hp(nz(.35), 1200) * np.exp(-t * 70) + .8 * swp(t, 900, 120, 40) * np.exp(-t * 30) + .5 * np.roll(hp(nz(.35), 2000) * np.exp(-t * 90), 1800), .8)
    if n in ('riser', 'riser2'):
        d = 1.0 if n == 'riser' else max(1., at(54, 'leave') - T(52)); t = ts(d); u = t / d; f = 90 * 2 ** (2.2 * u); return norm((np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .25 + bp(nz(d), 500, 6000) * .5 * u) * u ** 2, .4)
    if n == 'low': t = ts(2.4); return norm((np.sin(2 * np.pi * 55 * t) + .6 * np.sin(2 * np.pi * 58.3 * t)) * np.sin(np.pi * t / 2.4), .5)
    if n == 'pop': t = ts(.1); return norm(np.sin(2 * np.pi * np.cumsum(420 * j + 900 * t / .1) / SR) * env(t, .004, .03), .38)
    if n == 'reveal': t = ts(1.3); return norm(sum(np.sin(2 * np.pi * f * t) * env(np.maximum(t - k * .07, 0), .004, .32) * (t > k * .07) for k, f in enumerate((880, 1108.7, 1318.5, 1760))), .32)
    if n == 'scribble': t = ts(.6); return norm(bp(nz(.6), 1800, 7000) * (.5 + .5 * np.sin(2 * np.pi * 11 * j * t)) ** 2 * np.minimum(1, (.6 - t) * 8), .16)
    if n == 'alarm': t = ts(.5); return norm(np.sin(2 * np.pi * np.where((t * 12).astype(int) % 2, 1250, 940) * t) * np.minimum(1, (.5 - t) * 12), .3)
    if n == 'bell': t = ts(.9); return norm(np.sin(2 * np.pi * 2600 * t) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 26 * t))) * np.minimum(1, (.9 - t) * 6), .22)
    if n == 'engine': t = ts(2.6); f = 62 + 26 * t; return norm(lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) + .6 * nz(2.6), 520) * np.sin(np.pi * t / 2.6), .42)
    if n == 'creak': t = ts(.7); f = 210 + 70 * np.sin(t * 9); return norm(bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 500, 2600) * np.sin(np.pi * t / .7) * (.6 + .4 * np.sin(t * 160)), .2)
    if n == 'rattle': o = np.zeros(int(1.2 * SR)); 
    if n == 'rattle':
        for k in range(26): a = int(rng.uniform(0, .95) ** 1.5 * SR); s = mk('coin' if k % 4 == 0 else 'click', k)[:int(.2 * SR)] * rng.uniform(.2, .7); o[a:a + len(s)] += s[:len(o) - a]
        return norm(o, .32)
    if n == 'clock':
        o = np.zeros(int(3.4 * SR))
        for k in range(4): s = stone(2100 if k % 2 else 1700) * .5; a = int(k * .85 * SR); o[a:a + len(s)] += s
        return norm(lp(o, 4000), .2)
    if n == 'scream': t = ts(.8); f = 1050 + 420 * np.exp(-((t - .18) / .16) ** 2); s = np.sin(2 * np.pi * np.cumsum(f * (1 + .012 * np.sin(t * 60))) / SR); return norm((s + .5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)) * env(t, .03, .3), .3)
    if n == 'crash': return norm(mk('boom')[:int(1.2 * SR)] * .7 + np.pad(mk('rattle') * 1.6, (0, int(1.2 * SR) - len(mk('rattle')))), .7)
    if n == 'strain': d = max(1., T(53) - T(52)) if '18_' in VD else 1.4; t = ts(d); return norm(lp(np.sign(np.sin(2 * np.pi * (44 + 1.5 * np.sin(t * 5)) * t)), 260) * (t / d) ** .7 * (1 + .3 * np.sin(t * 90)), .5)
    if n == 'cough': t = ts(.5); return norm(bp(nz(.5), 350, 1900) * (np.exp(-((t - .06) / .035) ** 2) + .8 * np.exp(-((t - .28) / .04) ** 2)), .3)
    if n == 'drop': return norm(mk('boom') + np.pad(mk('slam') * .7, (0, len(mk('boom')) - len(mk('slam')))), 1.)
    if n.startswith('rain'): d = float(n.split(':')[1]); x = bp(nz(d), 900, 7500) * .5 + lp(nz(d), 500) * .5; t = ts(d); return norm(x * np.minimum(1, t * 3) * np.minimum(1, (d - t) * 3), .16)
    if n.startswith('crowd'): d = float((n + ':2').split(':')[1]); t = ts(d); x = sum(bp(nz(d), f, f * 1.5) * (1 + .5 * np.sin(2 * np.pi * r * t + r)) for f, r in ((420, 3.1), (760, 4.3), (1250, 5.2), (2100, 3.7))); return norm(x * np.minimum(1, t * 6) * np.minimum(1, (d - t) * 1.6) ** 1.5, .34)
    if n == 'clap': 
        o = np.zeros(int(1.8 * SR))
        for k in range(60): a = int(rng.uniform(0, 1.6) * SR); s = bp(nz(.03), 900, 3500) * np.exp(-ts(.03) * 160) * rng.uniform(.3, 1); o[a:a + len(s)] += s[:len(o) - a]
        return norm(o, .3)
    if n == 'firework': t = ts(1.5); return norm(swp(t, 240, 50, 18) * np.exp(-t * 9) + .5 * lp(nz(1.5), 1800) * np.exp(-t * 7) + .25 * hp(nz(1.5), 4000) * np.exp(-((t - .45) / .25) ** 2) * (rng.random(len(t)) > .93), .45)
    if n == 'gong': t = ts(3.); return norm(sum(np.sin(2 * np.pi * f * t) * np.exp(-t * q) * g for f, q, g in ((196, .9, 1), (392.6, 1.4, .6), (587, 2, .4), (823, 3, .3), (1174, 4, .2))), .55)
    if n == 'ding': t = ts(1.4); return norm(np.sin(2 * np.pi * 1318.5 * t) * np.exp(-t * 3.2) + .4 * np.sin(2 * np.pi * 2637 * t) * np.exp(-t * 6), .4)
    if n == 'splash': t = ts(1.2); return norm(bp(nz(1.2), 300, 5500) * np.minimum(t / .02, 1) * np.exp(-t * 5) + .7 * swp(t, 220, 60, 12) * np.exp(-t * 9), .7)
    if n == 'bark': t = ts(.26); f = 520 + 260 * np.exp(-((t - .05) / .04) ** 2); return norm(np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * env(t, .012, .06) + .3 * bp(nz(.26), 500, 3000) * env(t, .01, .05), .4)
    if n == 'heart': o = np.zeros(int(.6 * SR)); t = ts(.25); s = swp(t, 90, 42, 20) * np.exp(-t * 18); o[:len(s)] += s; a = int(.22 * SR); o[a:a + len(s)] += .7 * s[:len(o) - a]; return norm(o, .6)
    if n == 'whistle': t = ts(.5); return norm(np.sin(2 * np.pi * (2300 + 60 * np.sin(2 * np.pi * 32 * t)) * t) * np.minimum(1, t * 60) * np.minimum(1, (.5 - t) * 14), .22)
    if n == 'paper': t = ts(.35); return norm(hp(nz(.35), 2200) * (np.exp(-((t - .06) / .04) ** 2) + .7 * np.exp(-((t - .22) / .06) ** 2)), .16)
    if n == 'clank': t = ts(.6); return norm(sum(np.sin(2 * np.pi * f * j * t) * np.exp(-t * q) for f, q in ((640, 9), (1530, 13), (2470, 18), (3890, 26))) + .4 * nz(.6) * np.exp(-t * 90), .42)
    if n == 'knock': t = ts(.16); return norm(swp(t, 420, 160, 40) * np.exp(-t * 34) + .3 * lp(nz(.16), 1800) * np.exp(-t * 60), .5)
    if n == 'thunder': t = ts(3.); return norm(lp(nz(3.), 220) * np.exp(-t * 1.1) * (1 + .5 * np.sin(t * 9)) + .4 * lp(nz(3.), 1500) * np.exp(-t * 7), .8)
    if n == 'magic': t = ts(1.6); return norm(sum(np.sin(2 * np.pi * f * t) * env(np.maximum(t - k * .09, 0), .004, .4) * (t > k * .09) for k, f in enumerate((523, 659, 784, 988, 1175, 1568, 1976))) + .15 * bp(nz(1.6), 2000, 9000) * np.sin(np.pi * t / 1.6), .32)
    if n == 'mystery': t = ts(2.2); return norm(sum(np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * 4.5 * t) * (.3 + .1 * k)) * env(np.maximum(t - k * .22, 0), .03, .6) * (t > k * .22) for k, f in enumerate((330, 311, 466))), .26)
    if n in ('love', 'warm'): t = ts(2.4); q = .5 if n == 'warm' else 1.; return norm(sum(np.sin(2 * np.pi * f * q * t) * env(np.maximum(t - k * .11, 0), .02, .75) * (t > k * .11) for k, f in enumerate((523.3, 659.3, 784, 1046.5))), .26)
    if n == 'sad': t = ts(2.2); return norm(sum(np.sin(2 * np.pi * f * t) * env(np.maximum(t - k * .3, 0), .03, .7) * (t > k * .3) for k, f in enumerate((440, 392, 349))), .22)
    raise KeyError(n)
def add(b, x, t, g=1.):
    i = int(t * SR); 
    if i < 0: x = x[-i:]; i = 0
    if i >= len(b): return
    x = x[:len(b) - i]; b[i:i + len(x)] += x * g
fx = np.zeros(N); cache = {}
for k, (t, n, g) in enumerate(S.SFX):
    key = (n, k % 5 if n not in ('boom', 'strain', 'riser2', 'pebbles', 'engine') else 0)
    if key not in cache: cache[key] = mk(*key)
    add(fx, cache[key], t, g)

# ---------- instruments ----------
nf = lambda m: 440 * 2 ** ((m - 69) / 12)
_c = {}
def piano(m, d=2.6, v=1.):
    k = ('p', m, d)
    if k not in _c: t = ts(d); f = nf(m); x = sum(np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * a * np.exp(-t * (1.1 + .5 * h) * (f / 260) ** .35) for h, a in ((1, 1), (2, .5), (3, .26), (4, .13), (5, .07), (6, .04))); _c[k] = norm(x * np.minimum(t / .004, 1) * np.minimum(1, (d - t) * 6), 1)
    return _c[k] * v
def pluck(m, d=.9, v=1.):
    k = ('k', m, d)
    if k not in _c: t = ts(d); f = nf(m); _c[k] = norm(sum(np.sin(2 * np.pi * f * h * t) * a * np.exp(-t * (5 + 3 * h)) for h, a in ((1, 1), (2, .35), (3, .5), (4, .1), (5, .16))) * np.minimum(t / .002, 1), 1)
    return _c[k] * v
def pad(ms, d, v=1., br=1400):
    t = ts(d + .8); o = np.zeros(len(t))
    for m in ms:
        for dt in (-.06, .0, .07): f = nf(m + dt); ph = (f * t + rng.random()) % 1; o += 2 * ph - 1
    return norm(lp(o, br, 2) * np.minimum(t / .7, 1) * np.minimum(1, (d + .8 - t) / .8), v)
def bass(m, d, v=1.): t = ts(d); f = nf(m); return np.tanh(1.5 * (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t))) * np.minimum(t / .01, 1) * np.minimum(1, (d - t) * 14) * v
def kick(v=1.): t = ts(.4); return np.tanh(2 * swp(t, 170, 46, 28)) * np.exp(-t * 9) * v
def snare(v=1.): t = ts(.28); return (hp(nz(.28), 1400) * np.exp(-t * 20) * .28 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26) * .6) * v
def hat(v=1.): t = ts(.07); return hp(nz(.07), 7500) * np.exp(-t * 70) * .16 * v
def tom(v=1., f=90): t = ts(.8); return (swp(t, f * 1.8, f * .7, 12) * np.exp(-t * 5) + .2 * lp(nz(.8), 900) * np.exp(-t * 20)) * v
dry, wet = np.zeros(N), np.zeros(N)
def play(x, t, g=1., w=.35): add(dry, x, t, g); add(wet, x, t, g * w)
PRG = [(45, (57, 60, 64)), (41, (57, 60, 65)), (48, (55, 60, 64)), (43, (55, 59, 62))]     # Am F C G
WAR = [(48, (60, 64, 67)), (43, (59, 62, 67)), (45, (60, 64, 69)), (41, (60, 65, 69))]     # C G Am F
def section(a, b, bpm, prg, style):
    bt = 60 / bpm; bar = 4 * bt; n = 0; t = a
    while t < b - .05:
        root, ch = prg[n % 4]; L = min(bar, b - t); last = b - t <= bar + .05
        if style == 'mystery':
            [play(hat(.45), t + (i + .5) * bt, 1, .1) for i in range(int(L / bt + .01))]; [play(bass(root - 12, bt * .4, .10), t + i * bt / 2, 1, .05) for i in range(int(L / (bt / 2) + .01))]
            play(pad([root, *ch], L, .13, 700), t, 1, .6); [play(pluck(ch[i % 3] + 12, .8, .10), t + i * bt / 2, 1, .7) for i in range(int(L / (bt / 2)))]
            [play(kick(.42), t + i * bt * 2, 1, .1) for i in range(int(L / (bt * 2) + .01))]; play(bass(root - 12, L, .16), t, 1, .05)
        if style == 'warm':
            arp = [0, 1, 2, 1, 0, 2, 1, 2]; mel = [[76, None, 74, 72], [74, None, 71, None], [72, None, 76, 79], [77, 76, 74, None]][n % 4]
            [play(pluck(ch[arp[i % 8]] + (12 if i % 8 == 5 else 0), .9, .11), t + i * bt / 2 + (.02 if i % 2 else 0), 1, .5) for i in range(int(L / (bt / 2) + .01))]
            if n % 8 >= 2: [play(piano(m, 1.6, .10), t + i * bt, 1, .6) for i, m in enumerate(mel) if m and i * bt < L]
            play(bass(root - 12, min(L, bt * 1.8), .15), t, 1, .05); 
            if L > bt * 2.5: play(bass(root - 12, bt * 1.4, .13), t + 2 * bt, 1, .05)
            if n % 8 >= 4: [play(hat(.35), t + (i + .5) * bt / 2, 1, .1) for i in range(int(L / (bt / 2) + .01))]; [play(bass(root - (0 if i % 2 else 12), bt * .4, .12), t + i * bt / 2, 1, .05) for i in range(int(L / (bt / 2) + .01))]
            if n >= 1:
                for i in range(int(L / bt + .01)): play(kick(.42) if i % 2 == 0 else snare(.34), t + i * bt, 1, .15); play(hat(.5), t + i * bt + bt / 2, 1, .1)
        if style == 'sad':
            play(pad([root, *ch], L, .10, 800), t, 1, .8); seq = [root + 12, ch[1], ch[2], ch[0] + 12, ch[2], ch[1]]
            [play(piano(m, 3, .20 - .015 * i), t + i * bt * 2 / 3, 1, .8) for i, m in enumerate(seq) if i * bt * 2 / 3 < L]
        if style == 'build':
            play(pad([root, *ch], L, .13, 900 + 300 * n), t, 1, .6); [play(bass(root - 12, bt * .42, .17), t + i * bt / 2, 1, .05) for i in range(int(L / (bt / 2) + .01))]; [play(kick(.5), t + i * bt, 1, .1) for i in range(int(L / bt + .01))]
            [play(hat(.6), t + i * bt / 4, 1, .1) for i in range(int(L / (bt / 4) + .01))]
        if style == 'epic':
            play(pad([root, root + 12, *ch, ch[0] + 12], L, .24, 3200), t, 1, .7); mel = [[76, 74, 72, 76], [77, 76, 74, 72], [79, 76, 74, 72], [74, 71, 74, 79]][n % 4]
            [play(piano(m, 1.8, .19), t + i * bt, 1, .8) for i, m in enumerate(mel) if i * bt < L]; [play(bass(root - 12, bt * .45, .24), t + i * bt / 2, 1, .05) for i in range(int(L / (bt / 2) + .01))]
            for i, q in enumerate((0, .75, 1.5, 2, 2.75, 3.5)): play(kick(.75), t + q * bt, 1, .1) if q * bt < L else None
            for q in (1, 3): play(snare(.6), t + q * bt, 1, .35) if q * bt < L else None
            [play(tom(.35, 70 + 20 * (i % 3)), t + i * bt, 1, .4) for i in range(int(L / bt + .01))]; [play(hat(.7), t + i * bt / 2, 1, .1) for i in range(int(L / (bt / 2) + .01))]
        if style == 'love':
            play(pad([root, *ch, ch[1] + 12], L, .12, 1200), t, 1, .9); seq = [root + 12, ch[1], ch[2], ch[1] + 12, ch[2], ch[1], ch[2], ch[0] + 12]; mel = [[79, 76], [74, None], [72, 76], [77, 76]][n % 4]
            [play(piano(m, 2.6, .13), t + i * bt / 2, 1, .8) for i, m in enumerate(seq) if i * bt / 2 < L]; [play(piano(m, 3.4, .20), t + i * 2 * bt, 1, .9) for i, m in enumerate(mel) if m and i * 2 * bt < L]
        if style == 'up':
            play(pad([root + 12, *ch], L, .10, 1600), t, 1, .5); [play(pluck(ch[[0, 2, 1, 2][i % 4]] + 12, .7, .11), t + i * bt / 2, 1, .5) for i in range(int(L / (bt / 2) + .01))]; mel = [[76, 79], [74, 71], [72, 76], [77, 74]][n % 4]
            [play(piano(m, 2, .13), t + i * 2 * bt, 1, .7) for i, m in enumerate(mel) if i * 2 * bt < L]
            for i in range(int(L / bt + .01)): play(kick(.42), t + i * bt, 1, .1); play(hat(.6), t + (i + .5) * bt, 1, .1); play(snare(.3), t + i * bt, 1, .25) if i % 2 else None; play(bass(root - 12, bt * .8, .17), t + i * bt, 1, .05)
        t += bar; n += 1
if hasattr(S, 'MUSIC'):
    for q in S.MUSIC: section(q[0], q[1], q[2], dict(am=PRG, maj=WAR)[q[3]], q[4])
    for (t0, d, ms, g) in getattr(S, 'PADS', []): play(pad(ms, d, g, 1500), t0, 1, 1.)
    for m, g in ((72, .2), (64, .16), (48, .2)): play(piano(m, 4, g), S.DUR - 2.4, 1, 1.)
else:   # episode 18
    br = at(3, 'breaks'); lift = at(54, 'leave') - .1
    def fit(a, b, bars, lo=1): return bars * 4 * 60 / (b - a)
    section(0, br, 60 * 4 * 3 / br if 60 * 4 * 3 / br > 60 else 60 * 4 * 6 / br, PRG, 'mystery')
    section(br + 1.2, T(6), 116, PRG, 'mystery')
    section(T(6), T(35), 118, WAR, 'warm')
    section(T(35), T(37), 96, PRG, 'sad'); section(T(39), T(44), 78, PRG, 'sad')
    section(T(44), at(46, 'hits'), 126, PRG, 'build'); play(pad([57, 64, 69, 76], T(49) - T(47), .12, 2600), T(47), 1, 1.); section(T(49), T(52), 132, PRG, 'build')
    bp_ = 4 * 60 * 4 / (T(55) - lift) ; section(lift, T(55) + .1, 122, WAR, 'epic'); 
    play(pad([45, 57, 64], T(57) - T(55), .08, 700), T(55), 1, 1.); section(T(57), T(65) - .2, 82, WAR, 'love'); section(T(65), S.DUR - 2.4, 124, WAR, 'up'); play(piano(72, 4, .2), S.DUR - 2.4, 1, 1.); play(piano(64, 4, .16), S.DUR - 2.4, 1, 1.); play(piano(48, 4, .2), S.DUR - 2.4, 1, 1.)
t = ts(2.4); ir = nz(2.4) * np.exp(-t * 2.6); ir = lp(ir, 5200); ir /= np.sqrt((ir ** 2).sum()); rv = fftconvolve(wet, ir)[:N]; music = hp(dry + .8 * rv, 32)
# ---------- voice + duck ----------
def comp(x, th=.22, r=3.): e = np.sqrt(np.maximum(lp(x ** 2, 14, 1), 1e-9)); g = np.where(e > th, (th + (e - th) / r) / e, 1.); return x * g
def mixdown(vo, OUT):
    v, sr = sf.read(vo); v = np.interp(np.arange(int(len(v) * SR / sr)) * sr / SR, np.arange(len(v)), v); v = hp(v, 75); v = v + .22 * bp(v, 2600, 7000); V = np.zeros(N); V[:len(v)] = v[:N]
    V = comp(V / (np.sqrt(np.mean(V[np.abs(V) > .02] ** 2)) + 1e-9) * .2); V = V / np.sqrt(np.mean(V[np.abs(V) > .02] ** 2)) * .24; V = np.tanh(V / .85) * .85   # loudness by level, not by the highest peak
    e = np.repeat([np.sqrt(np.mean(V[i:i + 1024] ** 2)) for i in range(0, N, 1024)], 1024)[:N]; act = np.clip(e / .05, 0, 1); act = lp(np.maximum.reduce([act, np.roll(act, 4000), np.roll(act, -3000)]), 3, 1).clip(0, 1)
    mus = norm(music, .8) * (.62 - .34 * act); fxx = fx * (.62 - .16 * act); rv2 = fftconvolve(fx, ir)[:N] * .10
    mix = V * .88 + mus * 1.6 + fxx * .9 + rv2; w = .5 * 44100 / 1000
    L = mix + .18 * np.roll(rv, 380) * .3; Rr = mix + .18 * np.roll(rv, -380) * .3; st = np.stack([L, Rr], 1); st = np.tanh(st / np.abs(st).max() * 1.25)
    n = int(S.DUR * SR); st = st[:n]; f = int(.8 * SR); st[-f:] *= np.linspace(1, 0, f)[:, None]
    sf.write(OUT + '.raw.wav', st * .8, SR, subtype='PCM_16')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', '48000', OUT], check=True); os.remove(OUT + '.raw.wav')
    for nm, x in (('voice', V * .88), ('music', mus * 1.6), ('fx', fxx * .8)): print(nm, round(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9), 1), 'dB rms')
# VO_LIST='voice.wav>out.wav|voice2.wav>out2.wav' : dubs, the music and sounds are computed once
for a in (os.environ.get('VO_LIST') or f"{os.environ.get('VO_OVERRIDE') or VD + '/vo/vo.wav'}>{OUT}").split('|'): mixdown(*a.split('>'))
