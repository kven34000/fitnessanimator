# Everything an episode needs around its scenes: phrase clock, scene list, cards, split screen, weather, frame and command line.
# scenes.py of an episode:  os.environ['VDIR'] = its folder; from kit import *; @scene(...) functions; MUSIC = [...]; main(globals())
import sys, os, math, random, re
sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story'); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_batch5')
import story as K
from story import *
import vo_align5 as VA
F_HAND = f'{K.ROOT}/engine/fonts/PatrickHand.ttf'
SG = VA.SG; WORDS = VA.WORDS; NP = len(SG); TAIL = 5.5; DUR = SG[-1][1] + TAIL
T = lambda i: 0.0 if i == 0 else (SG[i][0] - 0.12 if i < NP else DUR)
E_ = lambda i: SG[i][1]
_nm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
PW = [[] for _ in range(NP)]; _k = 0
for _i, (_, _s) in enumerate(VA.SEG):
    for _w in _s.split(): PW[_i].append(WORDS[_k]); _k += 1
def at(i, w, n=0):
    m = [x for x in PW[i] if _nm(x[0]).startswith(w)]
    if not m: raise KeyError((i, w, [x[0] for x in PW[i]]))
    return m[min(n, len(m) - 1)][1]
SFX = []; SC = []; WALKS = {}; CARDS = []; OVER = []
def sfx(t, name, g=1.0): SFX.append((t, name, g))
def scene(a, b, wipe=None, walk=None):
    """scene from phrase a to the start of phrase b (floats = seconds); walk=(seconds per two steps, background px/s[, stop time[, 0..1]])"""
    def deco(fn):
        t0 = T(a) if isinstance(a, int) else a; t1 = T(b) if isinstance(b, int) else b; SC.append((t0, t1, fn, wipe))
        if wipe == 'whip': sfx(t0 - 0.12, 'whoosh', 0.7)
        elif wipe == 'cut': sfx(t0, 'tick', 0.5)
        if walk: WALKS[fn] = (tuple(walk) + (None, .5))[:4] if len(walk) == 2 else (tuple(walk) + (.5,))[:4]
        return fn
    return deco
U = lambda t, a, b: clamp((t - a) / max(1e-6, b - a))
WARM, SUNSET, NIGHT, COLD, NOON = (1.04, .97, .88), (1.08, .9, .76), (.62, .66, .9), (.74, .82, 1.06), (1.02, 1.0, .97)
G = 1010   # ground line
def loop(t0, t1, frames, dt): return [(t0 + j * dt, frames[j % len(frames)]) for j in range(int((t1 - t0) / dt) + 1)]
def every(t0, t1, dt, name, g=.5):
    t = t0
    while t < t1: sfx(t, name, g); t += dt
def steps(t0, t1, dt=.42, g=.45, name='step'): every(t0, t1, dt, name, g)
def words_sfx(i, ws, name='pop', g=.8):
    for w in ws: sfx(at(i, w), name, g)
def box(c, x, y, w, h, a=.72, bar=(64, 52, 255)):
    lay = c.cv[y:y + h, x:x + w].copy(); cv2.rectangle(lay, (0, 0), (w, h), (22, 14, 16), -1); cv2.addWeighted(lay, a, c.cv[y:y + h, x:x + w], 1 - a, 0, dst=c.cv[y:y + h, x:x + w]); cv2.rectangle(c.cv, (x, y), (x + 8, y + h), bar, -1)
def label(c, txt, x, y, size=58, col=WHT, a=1.): c.fr(text_fr(txt, size, col, 5, F_TITLE, None), x, y, 1, alpha=a, world=False)
def card(t0, big, sub, d=1.9): CARDS.append((t0, big, sub, d)); sfx(t0 + .18, 'slam', 1.0)
def _card(c, t):
    for t0, yr, sub, d in CARDS:
        if not t0 <= t < t0 + d: continue
        k = U(t, t0, t0 + .22); q = U(t, t0 + d - .3, t0 + d); band = int(300 * out3(k) * (1 - in2(q)))
        if band > 4:
            y = 400; r = c.cv[y - band // 2:y + band // 2]; cv2.convertScaleAbs(r, dst=r, alpha=.28)
            for yy in (y - band // 2, y + band // 2): cv2.line(c.cv, (0, yy), (W, yy), (64, 52, 255), 6)
        w = font(F_TITLE, 190).getlength(yr); s = min(190, int(190 * 860 / max(w, 1))); s2 = min(104, int(104 * 820 / max(font(F_TITLE, 104).getlength(sub), 1)))
        c.text(yr, lerp(520, 550, U(t, t0, t0 + d)), 400, s, t0 + .05, t0 + d - .15, anim='slam'); c.text(sub, lerp(1410, 1380, U(t, t0, t0 + d)), 405, s2, t0 + .3, t0 + d - .15, col=YEL)
_mk = {}
def split(c, fa, fb, x=960, slant=70, line=True):
    """two pictures side by side with a slanted border at x"""
    keep = (c.cx, c.cy, c.z, c.ox, c.oy, c.tint, c.pan, c.cyc)
    fa(c); L = c.cv.copy(); c.cx, c.cy, c.z, c.ox, c.oy, c.tint, c.pan, c.cyc = keep; fb(c); x = int(x)
    if (x, slant) not in _mk:
        if len(_mk) > 40: _mk.clear()
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([[0, 0], [x + slant, 0], [x - slant, H], [0, H]], np.int32)], 255); _mk[(x, slant)] = m
    cv2.copyTo(L, _mk[(x, slant)], c.cv); c.cx, c.cy, c.z, c.ox, c.oy = 960, 540, 1, 0, 0; c.tint = (1., 1., 1.)
    if line and -100 < x < W + 100: cv2.line(c.cv, (x + slant, 0), (x - slant, H), (20, 14, 16), 22, cv2.LINE_AA); cv2.line(c.cv, (x + slant, 0), (x - slant, H), (255, 255, 255), 10, cv2.LINE_AA)
def rain(c, n=170, a=.32, L=46, dx=-9, sp=1900, col=(235, 215, 200)):
    r = random.Random(4); lay = c.cv.copy()
    for i in range(n):
        z = r.uniform(.6, 1.5); y = (r.uniform(0, H + 200) + sp * z * c.t) % (H + 200) - 100; x = (r.uniform(0, W + 300) + dx * 20 * z * c.t) % (W + 300) - 100
        cv2.line(lay, (int(x), int(y)), (int(x + dx * z), int(y + L * z)), col, 1 + int(z * 1.4), cv2.LINE_AA)
    cv2.addWeighted(lay, a + .25, c.cv, .75 - a, 0, dst=c.cv)
def lightning(c, t0, d=.5):
    k = (c.t - t0) / d
    if 0 <= k < 1 and (k < .22 or .36 < k < .62): c.flash(t0, d, col=(210, 220, 255), a=.75)
def confetti(c, t0, n=120, seed=2):
    if c.t < t0: return
    r = random.Random(seed); k = c.t - t0
    for i in range(n):
        x = r.uniform(0, W) + 50 * math.sin(k * 2 + i); y = -40 - r.uniform(0, 700) + (260 + r.uniform(0, 200)) * k
        if y > H + 20: continue
        an = k * 200 + i * 50; cv2.ellipse(c.cv, (int(x), int(y)), (13, max(1, int(8 * abs(math.sin(k * 5 + i))))), an, 0, 360, [(60, 60, 255), (60, 220, 255), (120, 255, 90), (255, 160, 60), (255, 90, 220)][i % 5], -1, cv2.LINE_AA)
def firework(c, t0, x, y, col=(120, 200, 255), n=26, R=230, d=1.3, seed=1):
    k = (c.t - t0) / d
    if not 0 <= k < 1: return
    r = random.Random(seed); lay = c.cv.copy()
    for i in range(n):
        an = 6.283 * i / n + r.uniform(-.1, .1); q = R * r.uniform(.75, 1.1); p0, p1 = q * out3(max(0, k - .12)), q * out3(k)
        cv2.line(lay, (int(x + p0 * math.cos(an)), int(y + p0 * math.sin(an) + 90 * k * k)), (int(x + p1 * math.cos(an)), int(y + p1 * math.sin(an) + 90 * k * k)), col, 5, cv2.LINE_AA)
    a = (1 - k) ** .8; cv2.addWeighted(lay, a, c.cv, 1 - a, 0, dst=c.cv); c.glow(x, y, R * 1.3, col[::-1], .5 * (1 - k), world=False)
def sweat(c, x, y, r=90, n=5, seed=1):
    for i in range(n):
        q = (c.t * 1.3 + i / n) % 1; an = -2.6 + i * .52; X, Y = c.P(x + math.cos(an) * r * (1 + q), y + math.sin(an) * r * (1 + .6 * q) + 60 * q * q); cv2.ellipse(c.cv, (int(X), int(Y)), (int(6 * c.z), int(10 * c.z)), 0, 0, 360, (255, 215, 150), -1, cv2.LINE_AA)
def rep(t, t0, d, lo=0.):
    """0..1..0 push-up / squat depth for repetitions of d seconds"""
    return (1 - math.cos(2 * math.pi * (t - t0) / d)) / 2
def cyc8(t, t0, d, fr=(0, 1, 2, 3, 4, 5, 6, 7)): return fr[int(((t - t0) / d % 1) * len(fr)) % len(fr)]
def pic(c, name, i, x, y, h=None, sc=None, **k): f = sheet(name).fr[i]; c.fr(f, x, y, sc or h / f.h, **k)
def tag(c, txt, x, y, t0, t1=None, col=(200, 30, 45), size=52): c.text(txt, x, y, size, t0, t1, box=col, world=True)
def say(c, txt, x, y, t0, t1=None, col=(35, 90, 200), size=60): c.text(txt, x, y, size, t0, t1, box=col)
def _push(a, b):
    """long shots get one quick push-in on the start of a sentence near their middle, then hold it"""
    if b - a < 2.6: return 1e9
    c = [WORDS[k + 1][1] - .05 for k in range(len(WORDS) - 1) if WORDS[k][0][-1] in '.,?!:' and a + .9 < WORDS[k + 1][1] < b - .8]
    return min(c, key=lambda q: abs(q - (a + b) / 2)) if c else 1e9
_S = {}
def ready():
    if 'CH' in _S: return
    SC.sort(key=lambda s: s[0]); _S['CH'] = chunk(WORDS); _S['PUSH'] = [_push(s[0], SC[k + 1][0] if k + 1 < len(SC) else DUR) for k, s in enumerate(SC)]
def draw(c, t):
    ready(); PUSH = _S['PUSH']; i = max(k for k, s in enumerate(SC) if t >= s[0] - 1e-6); a, b, fn, w = SC[i]; b = SC[i + 1][0] if i + 1 < len(SC) else DUR
    if fn in WALKS: cy, v, st, f = WALKS[fn]; c.cyc = cy; c.pan = v * (min(t, st or b) - lerp(a, st or b, f))
    c.zk = 1 + .075 * math.exp(-(t - a) * 7) + (.065 * out3((t - PUSH[i]) / .22) if t >= PUSH[i] else 0)
    fn(c, t); c.pan = 0.; c.zk = 1.; c.z = 1; c.ox = c.oy = 0; c.tint = (1., 1., 1.)
    if w == 'whip' and t < a + .2: k = 1 - (t - a) / .2; n = int(180 * k) | 1; c.cv[:] = cv2.blur(c.cv, (n, 1)); c.flash(a, .12, a=.25)
    if i + 1 < len(SC) and SC[i + 1][3] == 'whip' and t > b - .12: n = int(180 * (t - b + .12) / .12) | 1; c.cv[:] = cv2.blur(c.cv, (n, 1))
    for f in OVER: f(c, t)
    _card(c, t); cv2.multiply(c.cv, vignette(), dst=c.cv, scale=1 / 255.0); captions(c, _S['CH']); c.fade(U(t, DUR - .6, DUR))
def main():
    a = sys.argv
    if a[1] == 'full': K.render(draw, DUR, a[2])
    elif a[1] == 'part': K.render(draw, float(a[4]), a[2], float(a[3]))
    elif a[1] == 'sheet':   # sheet out.jpg per_sheet t t t ...  |  sheet out.jpg n @a-b  (phrases a..b, two frames each)
        ts = a[4:]; r = re.match(r'@(\d+)-(\d+)$', ts[0]) if ts else None
        if r or not ts: p, q = (int(r[1]), int(r[2])) if r else (0, NP - 1); ts = [T(i) + k * (T(i + 1) - T(i)) for i in range(p, q + 1) for k in (.12, .5, .88)]
        ts = [float(x) for x in ts]; n = int(a[3]); c = Ctx()
        for p in range(0, len(ts), n):
            q = ts[p:p + n]; cols = 6; w, h = 320, 180; S = np.zeros((-(-len(q) // cols) * h, cols * w, 3), np.uint8)
            for j, t in enumerate(q):
                c.begin(t); draw(c, t); im = cv2.resize(c.cv, (w, h), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (6, 16), 0, .45, (0, 0, 0), 3); cv2.putText(im, f'{t:.1f}', (6, 16), 0, .45, (255, 255, 255), 1); S[(j // cols) * h:(j // cols + 1) * h, (j % cols) * w:(j % cols + 1) * w] = im
            cv2.imwrite(a[2].replace('.jpg', f'_{p // n}.jpg'), S, [1, 85])
