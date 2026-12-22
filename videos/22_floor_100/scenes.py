# NeonFit 22 - What If You Lived on Floor 100 and the Elevator Broke for a Year?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(u22act='feet', rose22='mid', people22='feet', props22='mid')
K.REFH.update(u22climb=841, u22fast=808, u22act=830, u22tank=829, u22down=735, u22rose=820, rose22=755, people22=850, props22=600)
# ---------- endless staircase ----------
_wall = [None]
def wall():
    if _wall[0] is None:
        im = K.bgimg('sidestairwall')[:1150]; im = cv2.resize(im, None, fx=.9, fy=.9, interpolation=cv2.INTER_AREA); a = np.vstack([im, im[::-1]]); _wall[0] = np.hstack([a, a[:, ::-1]])
    return _wall[0]
def stairs(c, n, X=900, Y=880, sw=150, sh=97, up=1, tint=None, floor=None, dark=0.):
    """n = steps climbed (float); the hero stands at (X, Y); up=-1: the stairs go down to the right"""
    z = c.z; w = wall(); hh, ww = w.shape[:2]; ox, oy = n * sw * .55, -up * n * sh * .55; ys = ((np.arange(0, H, 1) - H / 2 - c.oy) / z + H / 2 + oy).astype(np.int64) % hh; xs = ((np.arange(0, W, 1) - W / 2 - c.ox) / z + W / 2 + ox).astype(np.int64) % ww
    c.cv[:] = w[ys][:, xs]
    if tint or dark:
        r, g, b = tint or (1, 1, 1); q = 1 - dark; lut = np.zeros((256, 1, 3), np.uint8); x = np.arange(256)
        for k, v in enumerate((b, g, r)): lut[:, 0, k] = np.clip(x * v * q, 0, 255)
        cv2.LUT(c.cv, lut, dst=c.cv)
    T3 = tint or (1, 1, 1); col = lambda v: tuple(int(min(255, v * k * (1 - dark))) for k in (T3[2], T3[1], T3[0])); f = n % 1
    if floor is not None:   # painted floor number, passes by once per floor
        c.text(str(floor), 0, 0, 1, 99999)
    P = lambda x, y: tuple(int(v) for v in c.P(x, y)); K0 = range(-9, 12)
    for k in K0:   # hand rail behind
        x, y = X + (k - f) * sw, Y - up * (k - f) * sh; cv2.line(c.cv, P(x, y), P(x, y - 330), col(92), max(1, int(10 * z)), cv2.LINE_AA)
    a, b = X + (-9 - f) * sw, X + (11 - f) * sw; cv2.line(c.cv, P(a, Y - up * (-9 - f) * sh - 330), P(b, Y - up * (11 - f) * sh - 330), col(60), max(1, int(26 * z)), cv2.LINE_AA); cv2.line(c.cv, P(a, Y - up * (-9 - f) * sh - 336), P(b, Y - up * (11 - f) * sh - 336), col(150), max(1, int(8 * z)), cv2.LINE_AA)
    for k in (K0 if up > 0 else reversed(K0)):
        x0, y0 = X - 70 + (k - f) * sw, Y - up * (k - f) * sh; x1 = x0 + sw + 2
        cv2.rectangle(c.cv, P(x0, y0), P(x1, y0 + 1500), col(128), -1); cv2.rectangle(c.cv, P(x0, y0), P(x1, y0 + 20), col(196), -1); cv2.line(c.cv, P(x0, y0), P(x1, y0), col(40), max(1, int(5 * z)), cv2.LINE_AA); xe = x0 if up > 0 else x1; cv2.line(c.cv, P(xe, y0), P(xe, y0 + (sh if up > 0 else sh)), col(40), max(1, int(5 * z)), cv2.LINE_AA); cv2.rectangle(c.cv, P(x0, y0 + 20), P(x1, y0 + 34), col(98), -1)
def climb(c, n, h=700, cyc=1.0, X=900, Y=880, t0=0., tint=None, seq=None, dark=0., st=None, **k):
    """n: sheet; steps by the clock: two steps per cycle"""
    q = (c.t - t0) / cyc if st is None else st / 2; fr = seq or range(8); s = h / 700; stairs(c, 2 * q, X, Y, 150 * s, 97 * s, tint=tint, dark=dark); c.spr(n, fr[int((q % 1) * len(fr))], X, Y, h, shadow=False, **k)
TANK = [4, 5, 6, 7]
def descend(c, h=700, cyc=.5, X=900, Y=860, t0=0., tint=None, dark=0.):
    q = (c.t - t0) / cyc; stairs(c, 2 * q, X, Y, 170, 97, up=-1, tint=tint, dark=dark); c.spr('u22down', int((q % 1) * 8), X, Y - 30 * abs(math.sin(q * 2 * math.pi)), h, shadow=False)
def stepsfx(t0, t1, cyc, g=.5, name='step'): every(t0, t1, cyc / 2, name, g)
# ---------- tower meter ----------
FK = [(T(7), 0), (at(7, 'ten'), 10), (at(7, 'twenty'), 20), (at(7, 'thirty'), 30), (T(8), 38), (at(8, 'forty'), 41), (T(9), 41)]
FD = [(T(35), 100), (T(36) - .2, 1), (T(36) + 1.2, 0), (T(37), 1), (at(37, 'ten'), 10), (at(37, 'twenty'), 20), (at(37, 'thirty'), 30), (at(37, 'fifty') - .2, 55), (T(38), 57), (T(39), 57)]
F3 = [(T(42), 57), (T(44) - .3, 0), (T(44), 0)]
def fl(t):
    for S_ in (FK, FD, F3):
        for (a, x), (b, y) in zip(S_, S_[1:]):
            if a <= t < b: return lerp(x, y, (t - a) / (b - a))
def meter(c, t):
    f = fl(t)
    if f is None: return
    x, y0, y1 = 1790, 130, 880; box(c, x - 60, y0 - 60, 160, y1 - y0 + 110, .62)
    cv2.rectangle(c.cv, (x - 4, y0), (x + 44, y1), (90, 80, 78), -1); Y = lambda v: int(lerp(y1, y0, v / 100))
    cv2.rectangle(c.cv, (x - 4, Y(f)), (x + 44, y1), (90, 235, 100) if t < T(35) or t > T(36) + 1 else (64, 52, 255), -1)
    for k in range(0, 101, 10): cv2.line(c.cv, (x - 4, Y(k)), (x + 44, Y(k)), (30, 22, 24), 3)
    if t > T(33): cv2.circle(c.cv, (x + 20, Y(57)), 15, (200, 90, 190), -1, cv2.LINE_AA)
    label(c, str(int(round(f))), x + 20, Y(f) - 34 if f < 96 else Y(f) + 34, 54, YEL)
kit.OVER.append(meter)
LB = lambda c, **k: c.bg('lobby22', **k)
def sign(c, x=955, y=655, h=230, rot=0): pic(c, 'props22', 0, x, y, h, rot=rot); c.text('OUT OF\nORDER', x, y - h * .27, h * .155, col=(190, 30, 40), stroke=0, world=True, rot=rot - 2)
def cup(c, x, y, h=150): c.glow(x, y - h / 2, h * 1.6, (160, 220, 255), .35); pic(c, 'props22', 1, x, y, h)
def d57(c, **k): c.bg('door22', **k); c.text('57', 700, 330, 120, col=(70, 60, 58), stroke=0, world=True)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    q = at(0, 'elevator') - .15
    if t < q: u = U(t, 0, q); c.move(u, (960, 800, 1.9), (960, 330, 1.25)); c.bg('tower22'); c.text('FLOOR 100', 960, 220, 170, at(0, 'hundredth') - .1, None, col=YEL, anim='slam')
    else: c.move(U(t, q, T(1)), (955, 560, 1.7), (955, 560, 2.1)); LB(c); b = at(0, 'broke') - .05; sign(c, rot=(-60 * (1 - U(t, b, b + .15)) + 14 * math.sin((t - b) * 14) * math.exp(-(t - b) * 4)) if t > b else 0) if t > b else None; c.shake(b + .1, 14, .3); c.text('1 YEAR', 480, 260, 150, at(0, 'year') - .2, None, col=RED, anim='slam')
sfx(at(0, 'hundredth'), 'slam', .9); sfx(at(0, 'broke'), 'clank', 1.2); sfx(at(0, 'year') - .1, 'slam', .8); sfx(.05, 'whoosh', .8)
@scene(1, 2, 'cut')
def h1(c, t): q = at(1, 'with') - .1; c.cam(960, 560, 1.0); climb(c, 'u22climb', 680, .8, 960, 900, T(1)); n = int(2000 * out3(U(t, T(1), at(1, 'steps') + .2))); c.text(f'{n:,} STEPS', 960, 130, 130, T(1), None, col=YEL); c.text('EVERY DAY', 400, 330, 100, at(1, 'every') - .1, q); c.text('+ GROCERIES', 400, 330, 90, q, None)
stepsfx(T(1), T(2), .8); every(T(1), at(1, 'steps'), .06, 'click', .4)
@scene(2, 3, 'cut')
def h2(c, t):
    c.move(U(t, T(2), T(3)), (960, 600, 1.1), (960, 660, 1.4)); stairs(c, 0, 800, 880, tint=(.6, .64, .9)); c.tint = (.75, .78, .95); c.spr('u22act', 3, 930, 885, 720, **c.breathe(.014, 2)); [c.text('Z', 1000 + 110 * ((t * .5 + i / 3) % 1), 450 - 240 * ((t * .5 + i / 3) % 1), 100, alpha=math.sin(((t * .5 + i / 3) % 1) * 3.14), world=True) for i in range(3)]; c.text('FLOOR 41', 430, 230, 130, at(2, 'floor') - .1, None, col=RED)
sfx(at(2, 'floor'), 'pop', .8)
@scene(3, 4, 'cut')
def h3(c, t):
    c.move(U(t, T(3), T(4)), (960, 600, 1.0), (960, 600, 1.12)); LB(c); c.tint = WARM; b = lambda k: 26 * abs(math.sin(t * 8 + k))
    for n, x, h in ((0, 260, 700), (4, 480, 640), (7, 1500, 700), (5, 1700, 660)): c.spr('people22', n, x, G - 60 - b(n) * .5, h)
    c.spr('people22', 2, 700, G - b(1), 480); c.spr('people22', 1, 1310, G - b(3), 640); c.spr('u22fast', int(t / .55 * 8) % 8, lerp(850, 1100, U(t, T(3), T(4))), G + 10, 760); c.text('DAY 300', 960, 150, 140, at(3, 'day'), None, col=YEL, anim='slam')
sfx(at(3, 'people'), 'crowd:2.6', 1.); sfx(at(3, 'day'), 'slam', .8)
@scene(4, 5, 'cut')
def h4(c, t): c.move(U(t, T(4), T(5)), (962, 560, 1.2), (962, 470, 2.4)); d57(c, tint=(.55, .5, .75), dark=.1); a = .5 + .4 * math.sin(t * 2.2); c.glow(962, 470, 70, (255, 230, 150), a + .3); c.text('WHO?', 400, 300, 170, at(4, 'watching') - .1, None, col=YEL)
sfx(T(4), 'low', 1.1)
# ================= DAY 1 =================
card(T(5), 'DAY 1', '100 FLOORS TO GO')
@scene(5, 6, 'whip')
def d5(c, t):
    q, q2 = at(5, 'sign') - .1, at(5, 'sorry') - .1; LB(c)
    if t < q: c.move(U(t, T(5), q), (800, 600, 1.1), (900, 600, 1.2)); LB(c); c.tint = WARM; c.spr('u22climb', 2, lerp(420, 700, U(t, T(5), q)), G, 740); sign(c)
    elif t < q2: c.move(U(t, q, q2), (955, 560, 1.6), (955, 560, 2.0)); LB(c); sign(c, rot=2 * math.sin(t * 2))
    else: c.move(U(t, q2, T(6)), (960, 560, 1.2), (960, 480, 1.5)); LB(c, blur=4); c.act('u22act', [(q2, 0)], 960, G, 780); c.text('SORRY :)', 1440, 300, 110, q2, None, col=RED)
sfx(at(5, 'out'), 'thud', .9); sfx(at(5, 'sorry'), 'low', .8)
@scene(6, 7, 'cut')
def d6(c, t): c.move(U(t, T(6), T(7)), (1000, 560, 1.15), (1060, 500, 1.35)); LB(c, blur=3); c.act('u22act', [(T(6), 1)], 1140, G, 780); c.text('HOW BAD\nCAN IT BE?', 500, 300, 120, at(6, 'how') - .1, None, col=YEL)
sfx(at(6, 'how'), 'pop', .8)
_f = [at(7, 'ten') - .3, at(7, 'twenty') - .3, at(7, 'thirty') - .3, at(7, 'you', 1) - .1]
@scene(7, 8, 'whip')
def d7(c, t):
    c.cam(960, 560, 1.0)
    if t < _f[1]: climb(c, 'u22climb', 660, .75, 860, 900, T(7)); c.text('EASY', 430, 250, 130, at(7, 'easy') - .1, None, col=GRN)
    elif t < _f[2]: c.cam(960, 580, 1.12); climb(c, 'u22climb', 660, 1.0, 860, 900, T(7)); sweat(c, 900, 330, 110); c.text('JACKET: OFF', 430, 230, 90, at(7, 'jacket') - .3, None, col=YEL)
    elif t < _f[3]: c.cam(960, 600, 1.2); climb(c, 'u22climb', 660, 1.5, 860, 900, T(7)); sweat(c, 900, 330, 120, 7)
    else: c.move(U(t, _f[3], T(8)), (930, 600, 1.2), (930, 520, 1.45)); stairs(c, 0, 800, 880); c.spr('u22act', 2, 930, 885, 700, **c.breathe(.01, 6)); c.text('LESS WEIGHT!', 430, 230, 90, at(7, 'weigh') - .4, None, col=GRN)
stepsfx(T(7), _f[1], .75); stepsfx(_f[1], _f[2], 1.); stepsfx(_f[2], _f[3], 1.5, .8); sfx(at(7, 'easy'), 'pop', .8); sfx(at(7, 'jacket'), 'whoosh', .5)
@scene(8, 9, 'cut')
def d8(c, t):
    q, q2 = at(8, 'you') - .1, at(8, 'you', 1) - .1; NT = (.55, .6, .92)
    if t < q: c.cam(960, 560, 1.1); climb(c, 'u22climb', 660, 1.9, 860, 900, T(7)); c.text('41', 430, 280, 230, T(8) + .2, None, col=RED, anim='slam')
    else: g = U(t, q2, q2 + .6); tn = (lerp(.8, 1.12, g), lerp(.82, 1.0, g), lerp(1, .82, g)) if t > q2 else NT; c.move(U(t, q, T(9)), (930, 640, 1.15), (930, 680, 1.4)); stairs(c, 0, 800, 880, tint=tn); c.spr('u22act', 3, 930, 885, 720, **c.breathe(.014, 2)); c.text('"1 MINUTE"', 430, 230, 100, q + .2, q2); c.text('6:00 AM', 430, 250, 150, q2, None, col=YEL, anim='slam')
sfx(T(8) + .2, 'thud', 1.); sfx(at(8, 'you', 1), 'bell', .8)
def phone(c, t, seq, txt, q, x=520):
    split(c, lambda c: (c.cam(960, 560, 1.15), LB(c, blur=4, tint=(.8, .8, .9)), c.act('people22', [(t - 9, 6)], 1450 - 100, G, 820)), lambda c: (c.cam(960, 560, 1.15), stairs(c, 0, 1150, 880), c.act('u22act', seq, 1300, 885, 740))) if False else split(c, lambda c: (c.cam(960, 560, 1.15), stairs(c, 0, 400, 880), c.act('u22act', seq, 560, 885, 740)), lambda c: (c.cam(960, 560, 1.15), LB(c, blur=4, tint=(.8, .8, .9)), c.spr('people22', 6, 1360, G, 820, **c.breathe(.01, 6)))); say(c, txt, 1330, 120, q, None, col=(60, 60, 80), size=64)
@scene(9, 10, 'cut')
def d9(c, t): phone(c, t, [(T(9), 7)], '1 WEEK. MAXIMUM.', at(9, 'one') - .1)
sfx(T(9) + .1, 'bell', .6); sfx(at(9, 'one'), 'pop', .8)
card(T(10), 'WEEK 3', '"1 WEEK. MAXIMUM."', 1.7)
@scene(10, 11, 'whip')
def d10(c, t): phone(c, t, [(T(10), 7), (T(10) + 1, 0)], '1 WEEK. MAXIMUM.', T(10) + 1.7)
sfx(T(10) + 1.7, 'pop', .8)
# ================= WEEK 2 =================
@scene(11, 12, 'cut')
def w11(c, t):
    q = at(11, 'you', 1) - .1; q0 = at(11, 'forget') - .1
    if t < q: c.move(U(t, T(11), q), (930, 560, 1.1), (930, 520, 1.3)); stairs(c, 0, 800, 880); c.act('u22act', [(T(11), 1), (q0, 0)], 930, 885, 740); c.text('NO MILK?', 420, 240, 120, q0, at(11, 'two') - .1, col=RED); c.text('+2,000 STEPS', 420, 240, 100, at(11, 'two') - .1, None, col=RED, anim='slam')
    else: c.move(U(t, q, T(12)), (960, 600, 1.0), (960, 640, 1.15)); c.bg('kitchen', blur=8, dark=.2); c.shadow(960, 900, 460); [pic(c, 'props22', 4, 560 + i * 200, 900, 380) for i in range(5) if t > q + i * .12]; c.text('NEVER AGAIN', 960, 190, 140, at(11, 'never') - .1, None, col=GRN)
sfx(at(11, 'forget'), 'alarm', .5); sfx(at(11, 'two'), 'slam', .9); every(at(11, 'you', 1), at(11, 'you', 1) + .55, .12, 'knock', .8)
@scene(12, 13, 'cut')
def w12(c, t):
    c.cam(960, 580, 1.1); q = (t - T(12)) / 1.4; stairs(c, -2 * q, 900, 880); f = int((q % 1) * 8); c.spr('u22climb', 7 - f, 900 + 8 * math.sin(t * 20), 880, 680, shadow=False); c.text('BACKWARDS', 440, 230, 120, at(12, 'backwards') - .2, None, col=YEL); c.text('AU. AU. AU.', 1330, 330, 80, T(12) + .5, None, rot=6 * math.sin(t * 5))
stepsfx(T(12), T(13), 1.4, .7)
@scene(13, 14, 'whip')
def w13(c, t):
    q = at(13, "there's") - .1; d57(c)
    if t < q: c.move(U(t, T(13), q), (900, 600, 1.05), (960, 600, 1.15)); d57(c); c.spr('u22act', 6, 620, G - 10, 720, **c.breathe(.02, 8)); cup(c, 1180, 905, 120)
    else: c.move(U(t, q, T(14)), (1180, 760, 1.7), (1180, 800, 2.5)); d57(c, blur=2); cup(c, 1180, 905, 170); c.text('COLD', 460, 280, 130, at(13, 'cold') - .1, None, col=(150, 220, 255)); c.text('+ LEMON', 460, 420, 130, at(13, 'slice') - .1, None, col=YEL)
sfx(at(13, "there's"), 'ding', .8); sfx(at(13, 'cold'), 'coin', .7)
@scene(14, 15, 'cut')
def w14(c, t):
    a, b = at(14, 'you', 1) - .1, at(14, 'and') - .1; c.bg('door22')
    c.move(U(t, T(14), T(15)), (960, 600, 1.05), (900, 520, 1.45)); d57(c); c.act('u22act', [(T(14), 6), (T(14) + .5, 1), (a, 4)], 720, G - 10, 740, flip=T(14) + 1.1 < t < a); c.text('?', 1080, 360, 170, T(14) + .6, a, col=YEL, world=True)
    if t > b: c.glow(720, 560, 560, (255, 230, 150), .45); c.text('BEST WATER\nEVER', 1400, 290, 120, at(14, 'best') - .1, None, col=(150, 220, 255))
sfx(at(14, 'best'), 'magic', .9)
@scene(15, 16, 'cut')
def w15(c, t): c.move(U(t, T(15), T(16)), (1180, 740, 1.5), (1180, 800, 2.1)); d57(c, blur=2); cup(c, 1180, 905, 170 * back(U(t, T(15) + .3, T(15) + .6))) if t > T(15) + .3 else None; c.text('AGAIN.', 460, 300, 150, at(15, 'again') - .1, None, col=YEL)
sfx(T(15) + .35, 'ding', .9)
# ================= MONTH 2 =================
TIMES = ['1:31', '1:14', '1:02', '58', '52', '47', '40']
def wallw(c, t, seq, n, tw): c.bg('sidestairwall', tint=(1.04, 1, .95)); [c.text(TIMES[i] + (' min' if ':' not in TIMES[i] else ' h'), 1210 + (i % 2) * 260, 260 + (i // 2) * 120, 84, tw - 9 if i < n - 1 else tw, None, col=(200, 30, 45), stroke=0, f=F_HAND, world=True, rot=-3 + i % 3, anim='fade') for i in range(n)]; c.act('u22act', seq, 960, 885, 740)
@scene(16, 17, 'whip')
def m16(c, t):
    q = at(16, 'you') - .1
    if t < q: c.cam(960, 560, 1.05); climb(c, 'u22climb', 660, .7, 1000, 900, T(16)); c.text('DAY 40', 430, 200, 120, T(16) + .1, None); c.text('52 MIN', 430, 350, 150, at(16, 'fifty') - .1, None, col=YEL, anim='slam')
    else: c.move(U(t, q, T(17)), (1100, 520, 1.15), (1180, 460, 1.4)); wallw(c, t, [(q, 5)], 5, at(16, 'write') + .1)
stepsfx(T(16), at(16, 'you'), .7); sfx(at(16, 'fifty'), 'slam', .8); sfx(at(16, 'write'), 'scribble', 1.); sfx(at(16, 'times'), 'scribble', .8)
@scene(17, 18, 'cut')
def m17(c, t): c.cam(960, 560, 1.05); climb(c, 'u22climb', 660, .6, 1000, 900, T(17)); c.text('DAY 60', 430, 200, 120, T(17) + .1, None); c.text('40 MIN', 430, 350, 150, at(17, 'forty') - .1, None, col=GRN, anim='slam'); c.text('NO HANDS!', 1420, 260, 90, at(17, 'stop') - .1, None, col=YEL)
stepsfx(T(17), T(18), .6); sfx(at(17, 'forty'), 'slam', .8)
@scene(18, 19, 'cut')
def m18(c, t):
    q = at(18, 'two') - .1; q2 = at(18, "there's") - .1; c.cam(960, 600, 1.15); climb(c, 'u22fast', 740, .62, 960, 920, T(18), dark=.35, tint=(.8, .85, 1)); a = .8 + .2 * math.sin(t * 7)
    for dx, dy, r in ((.10, .38, .13), (-.02, .42, .13), (.02, .2, .10)): c.glow(960 + dx * 740, 920 - dy * 740, r * 1000, (40, 255, 110), a * .8)
    c.text('= YOUR WHOLE BODY', 520, 200, 78, at(18, 'lifting') - .1, q, col=GRN); c.text('x 2,000', 430, 250, 180, q, q2, col=YEL, anim='slam'); c.text('HONEST\nMACHINE', 420, 270, 120, q2, None, col=GRN)
stepsfx(T(18), T(19), .62); sfx(at(18, 'two'), 'slam', .9); sfx(at(18, 'lifting'), 'pop', .8)
@scene(19, 20, 'cut')
def m19(c, t):
    q, q2 = at(19, 'you') - .1, at(19, 'who') - .1; c.move(U(t, T(19), T(20)), (1050, 640, 1.15), (1180, 800, 2.1)); d57(c); 
    if t > q: pic(c, 'props22', 2, 1290, 915, 190 * back(U(t, q, q + .3)), rot=12)
    cup(c, 1180, 905, 150); c.act('u22act', [(T(19), 4)], 640, G - 10, 740) if t < q else None; c.text('THANK YOU!', 480, 260, 110, at(19, 'thank') - .1, None, f=F_HAND, col=YEL); c.text('WHO ARE YOU?', 480, 420, 110, q2, None, f=F_HAND)
sfx(at(19, 'you'), 'paper', 1.); sfx(at(19, 'thank'), 'scribble', .9); sfx(at(19, 'who'), 'scribble', .9)
@scene(20, 21, 'cut')
def m20(c, t):
    q = at(20, 'slow') - .1; c.move(U(t, T(20), T(21)), (960, 560, 1.0), (960, 540, 1.15)); d57(c, blur=14, dark=.25); w = 1.5 * math.sin(t * 9) if t < q + 1 else 0; pic(c, 'props22', 2, 960, 930, 800, rot=-2, sx=1.5)
    c.text('SLOW DOWN\nON 56.', 960, 430, 120, q, None, f=F_HAND, col=(60, 40, 110), stroke=0, world=True, rot=-3 + w); c.text('You always\ntrip there.', 960, 710, 100, at(20, 'you') - .1, None, f=F_HAND, col=(60, 40, 110), stroke=0, world=True, rot=-3)
sfx(T(20) + .1, 'paper', 1.); sfx(at(20, 'slow'), 'scribble', .9); sfx(at(20, 'you'), 'scribble', .9)
# ================= MONTH 5 =================
@scene(21, 22, 'cut')
def r21(c, t):
    q = at(21, 'one') - .1; sp = lambda c: (c.cam(960, 560, 1.2), stairs(c, 0, 500, 880), c.act('u22act', [(T(21), 5), (at(21, 'paper') - .1, 1)], 560, 885, 740)); r = lambda c: (c.cam(960, 560, 1.2), c.bg('rose22bg', tint=(1.5, 1.35, 1.2)), c.act('rose22', [(T(21), 2)], 1340, G - 40, 660)); split(c, sp, r)
    for i in range(5):
        k = ((t - T(21)) * .8 + i / 5) % 1; X = lerp(640, 1280, k if i % 2 else 1 - k); pic(c, 'props22', 2, X, 520 - 170 * math.sin(k * 3.14) + 60, 110, rot=360 * k, world=False)
every(T(21) + .3, T(22), .5, 'paper', .9)
@scene(22, 23, 'cut')
def r22(c, t):
    a = [at(22, 'rose') - .1, at(22, "she's") - .1, at(22, 'knees') - .2, at(22, 'she') - .1 if False else at(22, "can't") - .2]; c.move(U(t, T(22), T(23)), (960, 580, 1.1), (1000, 520, 1.4)); c.bg('rose22bg', tint=(1.5, 1.35, 1.2), blur=3); c.tint = WARM; c.act('rose22', [(T(22), 0), (a[1], 1), (a[2], 3)], 1140, G - 20, 720)
    c.text('ROSE', 430, 230, 170, a[0], None, col=(240, 150, 230)); c.text('81', 430, 400, 150, a[1], None); c.text('BAD KNEES', 430, 540, 84, a[2], None, col=YEL); c.text('NO STAIRS', 430, 650, 84, a[3], None, col=RED)
for _w in ('rose', "she's", 'knees', "can't"): sfx(at(22, _w), 'pop', .8)
@scene(23, 24, 'cut')
def r23(c, t):
    q = at(23, 'the') - .1
    if t < q: c.move(U(t, T(23), q), (930, 520, 1.3), (930, 430, 1.7)); stairs(c, 0, 800, 880, tint=(.85, .86, .95)); c.act('u22act', [(T(23), 1), (T(23) + 1, 0)], 930, 885, 740)
    else: c.move(U(t, q, T(24)), (955, 560, 1.3), (955, 560, 1.8)); LB(c, tint=(.75, .75, .9)); sign(c); c.text('FOR EVERYBODY', 960, 190, 120, at(23, 'everybody') - .1, None, col=RED)
sfx(at(23, 'everybody') - .1, 'low', 1.2)
@scene(24, 25, 'cut')
def r24(c, t): c.move(U(t, T(24), T(25)), (1100, 560, 1.15), (1000, 540, 1.4)); c.bg('rose22bg', tint=(.9, .95, 1.3)); c.tint = (.8, .82, .98); c.spr('rose22', 3, 1000, G - 30, 640, **c.breathe(.006, 2)); c.text('5 MONTHS\nINSIDE', 420, 280, 120, at(24, 'outside') - .2, None, col=RED)
@scene(25, 26, 'whip')
def r25(c, t):
    a, b, d = T(25), at(25, 'then') - .1, at(25, 'then', 1) - .1; c.move(U(t, a, T(26)), (960, 560, 1.0), (960, 560, 1.12)); c.bg('door22', blur=12, dark=.25); n = 1 if t < b else 2 if t < d else 9
    for i in range(n): q = a + .2 if i == 0 else b if i == 1 else d + (i - 2) * .09; k = back(U(t, q, q + .25)); X, Y, R = [(620, 860, -6), (1300, 870, 5), (300, 940, -12), (960, 960, 3), (1620, 930, 11), (460, 620, 8), (1480, 600, -9), (820, 640, -4), (1140, 660, 9)][i]; pic(c, 'props22', 6, X, Y, (560 if i < 2 else 420) * k, rot=R)
    c.text('ROSE', 620, 250, 84, a + .3, d, col=YEL); c.text('FLOOR 32', 1300, 250, 84, b, d, col=YEL); c.text("EVERYBODY'S LIST", 960, 160, 120, d, None, col=GRN)
sfx(T(25) + .2, 'paper', 1.); sfx(at(25, 'then'), 'paper', 1.); every(at(25, 'then', 1), at(25, 'then', 1) + .7, .09, 'paper', .8)
@scene(26, 27, 'cut')
def r26(c, t):
    q, q2 = at(26, "you're") - .1, at(26, "you're", 1) - .1; c.cam(960, 570, 1.06); climb(c, 'u22fast', 720, .62, 1080, 910, T(26)); b = at(26, 'fifty') - .15
    c.text('40 LB', 430, 260, 170, T(26) + .1, b, col=YEL); c.text('50 LB', 430, 260, 190, b, q, col=YEL, anim='slam'); c.text('NOT GOING\nHOME', 430, 270, 104, q, q2); c.text('DELIVERY', 430, 230, 130, q2, None, col=GRN)
    if t > at(26, 'calves') - .1: c.text('CALVES\nOF STEEL', 430, 440, 110, at(26, 'calves') - .1, None, col=YEL); c.glow(1100, 790, 130, (180, 220, 255), .7 + .25 * math.sin(t * 8))
stepsfx(T(26), T(27), .62); sfx(at(26, 'fifty'), 'slam', .9); sfx(at(26, 'calves'), 'clank', .9)
# ================= DAY 200 =================
card(T(27), 'DAY 200', '26 MINUTES')
@scene(27, 28, 'whip')
def y27(c, t):
    q = at(27, 'the') - .1
    if t < q: c.cam(960, 570, 1.05); climb(c, 'u22fast', 700, .5, 960, 910, T(27)); c.speed(.2, 14)
    else: c.move(U(t, q, T(28)), (960, 620, 1.05), (960, 640, 1.2)); c.bg('door22'); c.text('12', 700, 330, 120, col=(70, 60, 58), stroke=0, world=True); c.spr('people22', 2, 420, G - 10 - 40 * abs(math.sin(t * 8)), 500); c.spr('people22', 3, 1540, G - 10 - 30 * abs(math.sin(t * 7)), 490); X = lerp(-250, 2300, U(t, q + .5, T(28) + .3)); c.spr('u22fast', int(t / .5 * 8) % 8, X, G + 20, 760); c.text('BETS: 5 CANDIES', 960, 170, 104, at(27, 'bet') - .1, None, col=YEL)
stepsfx(T(27), at(27, 'the'), .5); sfx(at(27, 'kids'), 'crowd:2', .8); sfx(at(27, 'candy'), 'coin', .8)
@scene(28, 29, 'cut')
def y28(c, t):
    q = at(28, 'you') - .1; c.cam(960, 570, 1.05); climb(c, 'u22fast', 700, .5 if t < q else .34, 1040, 910, T(28)); c.speed(.15 if t < q else .35, 16 if t < q else 30); c.text('DAY 250', 430, 200, 110, T(28) + .1, None); c.text('21 MIN', 430, 350, 160, at(28, 'twenty') - .1, q, col=GRN, anim='slam'); c.text('RUN!', 430, 350, 190, q, None, col=YEL, anim='slam')
stepsfx(T(28), at(28, 'you'), .5); stepsfx(at(28, 'you'), T(29), .34, .7); sfx(at(28, 'twenty'), 'slam', .8)
@scene(29, 30, 'cut')
def y29(c, t): phone(c, t, [(T(29), 7)], 'THE PART COMES\nIN ONE WEEK.', at(29, 'the', 1) - .1)
sfx(T(29) + .1, 'bell', .6)
@scene(30, 31, 'cut')
def y30(c, t): c.move(U(t, T(30), T(31)), (930, 560, 1.2), (930, 600, 1.45)); stairs(c, 0, 800, 880); c.act('u22act', [(T(30), 7)], 930 + 5 * math.sin(t * 34), 885, 740, amp=.03, sp=18); c.text('HA HA\nHA HA', 430, 300, 140, T(30) + .1, None, col=YEL, rot=3 * math.sin(t * 20))
# ================= THE NIGHT =================
_lo = at(31, 'lights') + .35
card(T(31), 'DAY 304', '2:00 AM')
@scene(31, 32, 'whip')
def n31(c, t):
    q = at(31, 'whole') - .1; c.move(U(t, T(31), T(32)), (960, 480, 1.15), (960, 560, 1.0)); d = U(t, _lo, _lo + .1); fk = .5 if _lo - .35 < t < _lo and int(t * 24) % 2 else 0; c.bg('tower22', tint=(lerp(.7, .28, d), lerp(.74, .3, d), lerp(1, .5, d)), dark=fk); c.text('BLACKOUT', 960, 250, 170, _lo + .2, None, col=RED)
sfx(_lo - .3, 'alarm', .3); sfx(_lo, 'boom', 1.1)
NT = (.42, .46, .78)
@scene(32, 33, 'cut')
def n32(c, t):
    q = at(32, 'i') - .1
    if t < q: c.move(U(t, T(32), q), (960, 560, 1.2), (960, 480, 1.4)); c.bg('bed23', tint=(.4, .42, .7)); c.spr('u22act', 7, 960, G, 780, tint=(.6, .64, .92)); c.glow(890, 330, 160, (190, 220, 255), .6 + .2 * math.sin(t * 9)); c.text('*RING*', 1330, 330, 100, T(32) + .1, None, rot=8 * math.sin(t * 25))
    else: c.move(U(t, q, T(33)), (1000, 600, 1.2), (1000, 520, 1.7)); c.bg('rose22bg', tint=(.95, .9, 1.1)); c.spr('rose22', 3, 1000, G - 30, 660, tint=(.72, .7, .85), **c.breathe(.012, 5)); c.text('OXYGEN: OFF', 1000, 150, 130, at(32, 'oxygen') - .1, None, col=RED, anim='slam')
sfx(T(32) + .05, 'bell', 1.); sfx(at(32, 'oxygen'), 'boom', .9)
@scene(33, 34, 'cut')
def n33(c, t):
    a, b, d = at(33, 'forty') - .1, at(33, 'you') - .1, at(33, 'and') - .1; c.cam(960, 540, 1)
    if t < a: c.move(U(t, T(33), a), (960, 640, 1.3), (960, 680, 1.6)); LB(c, tint=(.35, .38, .62)); pic(c, 'props22', 3, 960, 940, 420); c.glow(960, 740, 420, (120, 190, 255), .45); c.text('SPARE TANK', 960, 180, 120, at(33, 'spare') - .1, None, col=YEL)
    else:
        c.bg('tower22', blur=14, dark=.55); x0, x1, y0, y1 = 780, 1140, 130, 900; cv2.rectangle(c.cv, (x0, y0), (x1, y1), (60, 48, 46), -1); cv2.rectangle(c.cv, (x0, y0), (x1, y1), (255, 255, 255), 5); Y = lambda v: int(lerp(y1, y0, v / 100))
        for k in range(5, 100, 5): cv2.line(c.cv, (x0, Y(k)), (x1, Y(k)), (92, 78, 74), 3)
        cv2.circle(c.cv, (960, Y(57)), 26, (200, 90, 190), -1, cv2.LINE_AA); c.text('ROSE: 57', 1400, Y(57), 80, a, None, col=(240, 150, 230)); c.text('YOU: 100', 1400, Y(97), 80, b, None, col=GRN)
        if t > b: k = ease(U(t, b + .1, d)); cv2.arrowedLine(c.cv, (880, Y(100)), (880, Y(100 - 98 * k)), (64, 52, 255), 22, cv2.LINE_AA, 0, .05); c.text('100 DOWN', 480, 420, 110, b + .3, None, col=RED)
        if t > d: k = ease(U(t, d + .1, d + .9)); cv2.arrowedLine(c.cv, (1040, Y(2)), (1040, Y(2 + 53 * k)), (90, 235, 100), 22, cv2.LINE_AA, 0, .08); c.text('57 UP', 480, 640, 110, d + .3, None, col=GRN)
        c.text('FIREFIGHTERS: 40\nIN FULL GEAR', 480, 230, 66, a + .2, b, col=YEL)
sfx(at(33, 'you') + .1, 'whoosh', 1.); sfx(at(33, 'and') + .1, 'riser', .6); sfx(at(33, 'spare'), 'pop', .7)
@scene(34, 35, 'whip')
def n34(c, t): c.cam(960, 570, 1.1); descend(c, 740, .4, 860, 860, T(34), NT); c.speed(.3, 26)
@scene(35, 36, 'cut')
def n35(c, t):
    q = at(35, 'your') - .1; q2 = at(35, "they've") - .1; c.cam(960, 570, 1.05 if t < q else 1.0); (descend(c, 720, .38, 860, 860, T(34), NT, .15) if not q <= t < q2 else None)
    if q <= t < q2: c.cam(980, 740, 2.0); descend(c, 720, .38, 860, 860, T(34), NT)
    c.speed(.3, 26); c.text('600 TIMES', 960, 170, 140, at(35, 'six') - .1, None, col=YEL)
every(T(34), T(36), .19, 'step', .9)
@scene(36, 37, 'whip')
def n36(c, t):
    a, b = at(36, 'you') - .1, at(36, 'you', 1) - .1; LT = (.38, .42, .68)
    if t < a: c.move(U(t, T(36), a), (960, 660, 1.3), (960, 720, 1.7)); LB(c, tint=LT); pic(c, 'props22', 3, 960, 940, 420); c.glow(960, 740, 420, (120, 190, 255), .45); c.text('30 POUNDS', 960, 170, 140, at(36, 'thirty') - .1, None, col=YEL)
    else: u = U(t, a, T(37)); c.cam(960, 600, 1.1); LB(c, tint=LT); c.tint = (.7, .72, .9); c.spr('u22tank', TANK[int(t / .5 * 4) % 4], lerp(500, 1500, u), G, 760); c.speed(.22, 18); c.text("DON'T STOP", 960, 170, 130, b, None, col=GRN)
sfx(at(36, 'tank'), 'clank', 1.); every(at(36, 'you'), T(37), .25, 'step', .9)
@scene(37, 38, 'whip')
def n37(c, t):
    q = at(37, 'your') - .1; q2 = at(37, 'you') - .1; c.shake(at(37, 'ten'), 10, .3); c.cam(960, 570, 1.08 if t < q else 1.25 if t < q2 else 1.4); cy = .56 if t < q2 else .8; climb(c, 'u22tank', 720, .56, 900, 900, T(37), NT, TANK)
    if t > q: [c.glow(900 + dx, 900 - dy, 130, (255, 110, 40), .75 + .2 * math.sin(t * 9 + dx)) for dx, dy in ((40, 330), (90, 200), (-10, 150))]; sweat(c, 950, 300, 130, 7)
    for i, w in enumerate(('ten', 'twenty', 'thirty')): z = at(37, w) - .08; c.text(('10', '20', '30')[i], 420, 300, 250, z, z + .75, col=YEL, anim='slam')
    c.text('56', 420, 280, 250, q2, None, col=RED); c.text('NO TRIP!', 420, 470, 110, at(37, 'trip') - .1, None, col=GRN)
every(T(37), T(38), .28, 'march', .9); [sfx(at(37, _w), 'knock', 1.2) for _w in ('ten', 'twenty', 'thirty')]; every(at(37, 'your'), T(38), .5, 'heart', 1.1)
@scene(38, 39, 'cut')
def n38(c, t):
    q, q2 = at(38, 'eleven') - .1, at(38, 'nobody') - .1; d57(c, tint=(.7, .66, .85)); 
    if t < q: c.move(U(t, T(38), q), (960, 600, 1.0), (980, 560, 1.3)); d57(c, tint=(.6, .58, .8)); c.glow(962, 500, 620, (255, 220, 150), .8); cv2.rectangle(c.cv, tuple(map(int, c.P(890, 235))), tuple(map(int, c.P(1035, 768))), (170, 225, 255), -1); c.spr('u22tank', TANK[int(t / .5 * 4) % 4], lerp(300, 800, U(t, T(38), q)), G - 10, 740); c.text('57', 480, 260, 230, T(38) + .05, None, col=GRN, anim='slam')
    else: c.cam(960, 540, 1); c.bg('door22', blur=18, dark=.4); c.text('11:09', 960, 440, 380, q, None, col=YEL, anim='slam'); c.text('NOBODY WILL BELIEVE IT', 960, 740, 90, q2, None)
sfx(T(38) + .05, 'boom', 1.1); sfx(at(38, 'eleven'), 'slam', 1.)
@scene(39, 40, 'cut')
def n39(c, t):
    q, q2 = at(39, 'you') - .1, at(39, 'and') - .1; c.move(U(t, T(39), T(40)), (1000, 580, 1.1), (980, 620, 1.4)); c.bg('rose22bg', tint=(1.25, 1.1, .95)); c.tint = (.98, .9, .84); c.spr('rose22', 4, 1250, G - 40, 640, **c.breathe(.016, 2.2)); c.act('u22act', [(T(39), 6), (q, 6)], 640, G, 700) if t < q2 else c.spr('u22act', 4, 640, G, 720); pic(c, 'props22', 3, 950, G - 30, 330); c.text('SHE BREATHES', 960, 150, 120, T(39) + .1, q, col=GRN); (cup(c, 960, 500, 170) if q2 < t < q2 + 1.2 else None)
sfx(at(39, 'and'), 'ding', .7); sfx(T(39) + .1, 'reveal', .7)
# ================= SNOW =================
@scene(40, 41, 'whip')
def s40(c, t): q = at(40, 'i') - .1; c.move(U(t, T(40), T(41)), (960, 520, 1.1), (900, 480, 1.5)); c.bg('rose22bg', tint=(1.9, 1.95, 2.1)); c.tint = (1, 1, 1.04); c.act('rose22', [(T(40), 0), (q, 5)], 860, G - 20, 700); c.fall('snow', 40, .7)
sfx(T(40), 'reveal', .6)
@scene(41, 42, 'cut')
def s41(c, t): q = at(41, 'get') - .1; c.move(U(t, T(41), T(42)), (960, 580, 1.15), (960, 560, 1.35)); d57(c); c.spr('rose22', 0, 1230, G - 20, 640); c.act('u22act', [(T(41), 6)], 760, G, 740); say(c, 'GET ON.', 480, 240, q, None, size=110)
sfx(at(41, 'get'), 'pop', .9)
@scene(42, 43, 'cut')
def s42(c, t):
    c.cam(960, 570, 1.08); q = (t - T(42)) / .9; stairs(c, 2 * q, 900, 880, 150, 88, up=-1); c.spr('u22rose', int((q % 1) * 8), 900, 895, 760, shadow=False); n = int(round(fl(t) or 40)); say(c, f'{n}!', 1300, 210, T(42) + .5, None, col=(150, 70, 150), size=110)
every(T(42), T(43), .45, 'step', .7); every(T(42) + .5, T(43), .45, 'pop', .4)
_dr = [T(43), at(43, 'somebody') - .1, at(43, 'somebody', 1) - .1, at(43, 'by') - .1]
@scene(43, 44, 'cut', walk=(.9, 320))
def s43(c, t):
    c.cam(960, 600, 1.05); 
    if t < _dr[3]:
        c.bg('sidestairwall', tint=(1.05, 1, .95)); off = (t - T(43)) * 320
        for i, (n, col) in enumerate(((0, (150, 110, 60)), (1, (90, 150, 90)), (5, (160, 80, 110)), (7, (80, 120, 170)), (4, (120, 90, 150)))):
            X = 560 + i * 560 - off
            if -400 < X < 2300: a, b = c.P(X - 130, 250), c.P(X + 130, 890); cv2.rectangle(c.cv, tuple(map(int, a)), tuple(map(int, b)), (40, 34, 34), -1); cv2.rectangle(c.cv, (int(a[0]) + 12, int(a[1]) + 12), (int(b[0]) - 12, int(b[1])), (160, 215, 250), -1); a2 = c.P(X + 118, 262); b2 = c.P(X + 190, 905); cv2.fillPoly(c.cv, [np.array([a2, c.P(X + 200, 235), c.P(X + 200, 930), c.P(X + 118, 890)], np.int32)], col[::-1], cv2.LINE_AA); c.spr('people22', n, X, 895, 560)
        c.spr('u22rose', int(t / .9 * 8) % 8, 960, G, 800)
    else:
        c.pan = 0; c.move(U(t, _dr[3], T(44)), (960, 600, 1.15), (960, 600, 1.0)); LB(c); c.tint = WARM
        for j, (n, x, y, h) in enumerate(((0, 130, 880, 560), (7, 300, 870, 560), (4, 470, 880, 540), (1, 640, 870, 540), (5, 200, 950, 640), (6, 420, 960, 640), (3, 620, 970, 450), (2, 60, 980, 470))): c.spr('people22', n, x + 60 * U(t, _dr[3], T(44)), y - 18 * abs(math.sin(t * 7 + j)), h)
        c.spr('u22rose', int(t / .9 * 8) % 8, lerp(1050, 1330, U(t, _dr[3], T(44))), G, 800); c.text('60 PEOPLE', 960, 150, 130, at(43, 'sixty') - .1, None, col=YEL)
steps(T(43), T(44), .45, .6); [sfx(at(43, _w, _n), 'knock', .9) for _w, _n in (('somebody', 0), ('somebody', 1))]; sfx(_dr[3], 'crowd:2.6', .8)
@scene(44, 45, 'cut')
def s44(c, t):
    q, q2 = at(44, 'the', 1) - .1, at(44, 'and') - .1
    if t < q: c.move(U(t, T(44), q), (960, 560, 1.0), (960, 560, 1.12)); c.bg('snowstreet22'); c.fade(0); c.flash(T(44), .6)
    elif t < q2: c.move(U(t, q, q2), (960, 480, 1.4), (960, 380, 1.9)); c.bg('snowstreet22', blur=4); c.act('rose22', [(q, 0), (q + .5, 5)], 960, G, 760)
    else: c.move(U(t, q2, T(45)), (960, 580, 1.3), (960, 600, 1.0)); c.bg('snowstreet22'); c.spr('rose22', 5, 1010, G, 560, **c.breathe(.006, 1.5)); c.spr('u22act', 6 if False else 1, 700, G, 700) if False else c.spr('u22down', 0, -900, G, 10); c.spr('u22act', 4, -900, G, 10)
    c.fall('snow', 130, .8)
sfx(T(44) + .1, 'magic', 1.)
_dg = at(45, 'goes') + .35
@scene(45, 46, 'cut')
def s45(c, t):
    c.move(U(t, T(45), _dg), (955, 580, 1.15), (955, 540, 1.7)); LB(c); 
    if t < _dg: sign(c)
    else: k = ease(U(t, _dg, _dg + .7)); (x0, y0), (x1, y1) = c.P(862, 382), c.P(1046, 712); xm = (x0 + x1) / 2; w = (x1 - x0) / 2 * k; cv2.rectangle(c.cv, (int(xm - w), int(y0)), (int(xm + w), int(y1)), (190, 240, 255), -1); c.glow(955, 550, 420, (255, 240, 190), .6 * k); c.text('DING!', 960, 180, 190, _dg, None, col=YEL, anim='slam')
sfx(_dg, 'ding', 1.8); sfx(_dg + 1.4, 'ding', .001)
@scene(46, 47, 'cut')
def s46(c, t):
    a, b = at(46, 'everybody', 1) - .1, at(46, 'and') - .1; q = at(46, 'well') - .1; LB(c)
    if t < b:
        c.move(U(t, T(46), b), (960, 620, 1.05), (960, 600, 1.15)); LB(c); c.tint = WARM; fp = t > a
        for j, (n, x, h) in enumerate(((0, 300, 680), (1, 520, 640), (4, 720, 640), (7, 1250, 690), (5, 1450, 660), (3, 1640, 480))): c.spr('people22', n, x, G - 30, h, flip=fp)
        c.text('?' if t < a else '...', 960, 220, 200, T(46) + .2, None, col=YEL)
    else: c.move(U(t, b, T(47)), (960, 560, 1.2), (960, 460, 1.6)); LB(c, blur=4); c.act('rose22', [(b, 7), (q, 6)], 960, G, 740); say(c, "WELL, I'M NOT\nWALKING UP.", 1440, 250, q, None, col=(150, 70, 150))
sfx(at(46, 'well') + 1.4, 'crowd:1.6', .9)
@scene(47, 48, 'cut')
def s47(c, t): c.cam(960, 570, 1.08); climb(c, 'u22fast', 700, .5, 960, 910, T(47), tint=(1.08, 1, .9)); c.text('OF COURSE.', 420, 260, 110, at(47, 'of') - .1, None, col=GRN)
stepsfx(T(47), T(48), .5)
# ================= HONEST =================
@scene(48, 49, 'whip')
def e48(c, t):
    q, q2 = at(48, 'you') - .1, at(48, 'you', 1) - .1; c.move(U(t, T(48), T(49)), (1000, 560, 1.1), (1060, 520, 1.3)); LB(c, blur=3); c.act('u22act', [(T(48), 1), (q, 7), (q2, 1)], 1140, G, 780); c.text('HONEST\nPART', 460, 300, 150, at(48, 'honest') - .05, q, col=YEL); c.text('100', 460, 300, 260, q, q2); (cv2.line(c.cv, (230, 310), (230 + int(470 * out3(U(t, q + .7, q + .95))), 290), (64, 52, 255), 20, cv2.LINE_AA) if q + .7 < t < q2 else None); c.text('5', 460, 320, 380, at(48, 'about') - .05, None, col=GRN, anim='slam')
sfx(at(48, 'honest'), 'pop', .9); sfx(at(48, 'about'), 'slam', 1.)
@scene(49, 50, 'cut')
def e49(c, t):
    a, b, d = at(49, 'four') - .1, at(49, 'people') - .1, at(49, 'twenty') - .1; c.cam(960, 540, 1); LB(c, blur=26, dark=.55)
    c.text('400,000+ ADULTS', 960, 190, 130, a, b, col=YEL); c.text('5+ FLIGHTS A DAY', 960, 170, 104, b, None)
    if t > b: k = ease(U(t, d, d + .7)); [(cv2.rectangle(c.cv, (x, 860 - int(h * U(t, b, b + .5))), (x + 300, 860), col, -1), c.text(s, x + 150, 905, 54)) for x, h, col, s in ((480, 480, (110, 110, 120), '0'), (1130, 480 - 96 * k, (90, 235, 100), '5+'))]; c.text('HEART DISEASE', 960, 300, 70, b + .3, None); c.text('-20%', 1280, 560, 160, d, None, col=GRN, anim='slam')
sfx(at(49, 'four'), 'pop', .8); sfx(at(49, 'twenty'), 'slam', .9)
@scene(50, 51, 'cut')
def e50(c, t):
    q = at(50, "that's") - .1; c.cam(960, 570, 1.05); climb(c, 'u22fast', 700, .7, 1080, 910, T(50)); n = int(50 * U(t, at(50, 'fifty') - .7, at(50, 'fifty') + .2)); c.text(f'{n} STEPS', 420, 250, 120, T(50) + .1, None, col=GRN); c.text('1 COFFEE\nBREAK', 420, 440, 100, q, None, col=YEL)
stepsfx(T(50), T(51), .7); sfx(at(50, "that's"), 'pop', .9)
@scene(51, 52, 'cut')
def e51(c, t):
    q = at(51, 'if') - .1; c.cam(960, 570, 1.05); climb(c, 'u22climb', 680, 1.3, 1080, 900, T(51))
    if t < q: [c.text(s, 420, 230 + i * 140, 96, at(51, w) - .1, q, col=(YEL, WHT, GRN)[i]) for i, (w, s) in enumerate((('two', '2-3 FLIGHTS'), ('go', 'GO SLOW'), ('hold', 'HOLD THE RAIL')))]
    else: c.fade(.35); c.glow(1110, 520, 150, (255, 50, 60), .7 + .3 * math.sin(t * 8)); c.text('CHEST PAIN?', 430, 230, 100, q, None, col=RED); c.text('STOP', 430, 390, 160, at(51, 'stop') - .1, None, col=RED, anim='slam'); c.text('SEE A DOCTOR', 430, 550, 88, at(51, 'see') - .1, None)
words_sfx(51, ['two', 'go', 'hold', 'see']); sfx(at(51, 'stop'), 'slam', .9); stepsfx(T(51), T(52), 1.3, .4)
@scene(52, 53, 'cut')
def e52(c, t): q = at(52, 'but') - .1; q2 = at(52, 'so') - .1; c.cam(960, 570, 1.05); descend(c, 680, .9, 1060, 860, T(52)); c.text('DOWN = OK', 430, 250, 110, at(52, 'fine') - .2, q, col=GRN); c.text('MORE SORE', 430, 250, 120, q, q2, col=RED); c.text('BUILD\nSLOWLY', 430, 280, 140, q2, None, col=YEL)
stepsfx(T(52), T(53), .9, .4); words_sfx(52, ['but', 'so'])
@scene(53, 54, 'cut')
def e53(c, t):
    q = at(53, 'and') - .1
    if t < q: c.move(U(t, T(53), q), (960, 620, 1.05), (960, 600, 1.15)); LB(c); c.tint = WARM; [c.spr('people22', n, x, G - 30, h) for n, x, h in ((0, 520, 680), (1, 740, 640), (6, 1180, 690), (5, 1400, 660))]
    else: c.cam(960, 570, 1.05); climb(c, 'u22fast', 700, .55, 1080, 910, T(53)); c.text('NEVER OUT\nOF ORDER', 430, 280, 116, at(53, 'never') - .1, None, col=GRN)
stepsfx(at(53, 'and'), T(54), .55); sfx(at(53, 'never'), 'pop', .9)
_sb = at(54, 'subscribe') - .1
@scene(54, 55, 'whip')
def e54(c, t):
    c.move(U(t, T(54), DUR), (960, 600, 1.05), (960, 580, 1.12)); LB(c); c.tint = WARM; z = at(54, "we're") - .1; c.act('u22act', [(T(54), 1), (_sb, 4), (z, 7), (E_(54), 1), (E_(54) + 1.2, 4)], 420, G, 780); c.act('rose22', [(T(54), 0), (at(54, 'which') - .1, 1), (_sb, 7), (E_(54) + .3, 6), (E_(54) + 1.6, 7)], 790, G - 10, 640)
    c.text('WHICH FLOOR\nARE YOU ON?', 1400, 240, 104, at(54, 'which') - .1, _sb, col=YEL); c.text('SUBSCRIBE', 1400, 280, 120, _sb, None, box=(225, 30, 40)); c.text('FLOOR 3 / 100', 1400, 450, 92, z, None, col=GRN)
sfx(at(54, 'which'), 'pop', .9); sfx(_sb, 'pop', 1.); sfx(at(54, "we're"), 'ding', .8)
MUSIC = [(0, T(4), 126, 'maj', 'up'), (T(4), T(5), 100, 'am', 'mystery'), (T(5), T(13), 118, 'maj', 'warm'), (T(13), T(16), 84, 'maj', 'love'), (T(16), T(21), 126, 'maj', 'up'), (T(21), T(23), 118, 'maj', 'warm'), (T(23), T(25), 78, 'am', 'sad'), (T(25), T(31), 130, 'maj', 'up'),
         (T(31), T(34), 104, 'am', 'mystery'), (T(34), T(38), 142, 'am', 'build'), (T(38), T(39), 124, 'maj', 'epic'), (T(39), T(42), 82, 'maj', 'love'), (T(42), T(44), 112, 'maj', 'warm'), (T(44), _dg - .2, 80, 'maj', 'love'), (T(46), T(48), 118, 'maj', 'warm'), (T(48), DUR - 2.4, 122, 'maj', 'up')]
if __name__ == '__main__': main()
