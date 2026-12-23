# NeonFit 25 - What If Your Dad Left You a Workout for Every Birthday?
import os, sys, functools
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update({k: 'mid' for k in 'k25act k25rope sam25 t15act t25act t25pull a25act props25 props25b d25act t25bag'.split()}); K.ANCH.update(k25push='right', mom21='feet')
K.REFH.update(k25act=810, k25rope=748, k25climbT=896, d25climbT=835, sam25=765, t15act=820, t25act=820, t25bag=835, t25climbT=809, t25pull=790, t25run=750, a25act=790, d25act=835, props25=560, k25push=451, mom21=840)
NC = (.74, .78, .98); AMB = (1.02, .9, .74); BLU = (.84, .9, 1.02); GOLD = (1.06, .92, .74); LAWN = (1.0, 1.0, .92)
ROPE = (2, 3, 1, 4, 1, 3); PK = (0, 5, 3, 1, 4, 2, 4, 1, 3, 5); RT = (0, 2, 3, 4, 6, 7); PU = (7, 6, 1, 2, 3, 4, 5, 3, 1, 6)
INK = (46, 58, 120)
@functools.lru_cache(16)
def letterfr(lines, big, w, h):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, w - 8, h - 8), 18, fill=(251, 243, 220, 255), outline=(44, 34, 34, 255), width=8)
    [d.line((40, y, w - 40, y), fill=(226, 212, 180, 255), width=3) for y in range(150, h - 40, int(big * 1.2))]
    d.line((w // 2, 14, w // 2, h - 14), fill=(236, 224, 196, 255), width=6); d.line((14, h // 2, w - 14, h // 2), fill=(236, 224, 196, 255), width=6)
    [d.text((70, 142 + i * int(big * 1.2)), l, font=font(F_HAND, big), fill=INK + (255,), anchor='ls') for i, l in enumerate(lines)]
    return make_fr(np.array(im), w / 2, h / 2)
def letter(c, lines, t0, x=500, y=480, h=760, big=104, w=820, rot=-3.):
    """lines: [(phrase, word, n, text)] - every line is written when it is spoken"""
    L_ = [(at(p, w_, n) - .15, s) for p, w_, n, s in lines]; n = max(1, sum(c.t >= a for a, _ in L_)); k = back(U(c.t, t0, t0 + .3)); hh = 142 + len(L_) * int(big * 1.2) + 20; f = letterfr(tuple(s for _, s in L_[:n]), big, w, hh); c.fr(f, x, y, min(1., h / hh) * k, rot=rot + 6 * (1 - k), tint=(1., 1., 1.), world=False)
def lsfx(lines): [sfx(at(p, w, n) - .1, 'scribble', .7) for p, w, n, s in lines]
def gift(c, x, y, h, num=None, i=0, **k):
    pic(c, 'props25', i, x, y, h, **k)
    if num: X, Y = c.P(x, y - h * .3); q = int(h * .23 * c.z); cv2.circle(c.cv, (int(X), int(Y)), q + 5, (30, 20, 22), -1, cv2.LINE_AA); cv2.circle(c.cv, (int(X), int(Y)), q, (255, 255, 255), -1, cv2.LINE_AA); c.text(str(num), X, Y - 2, int(q * 1.3), col=(40, 80, 180), stroke=0)
def key(c, x, y, h, rot=0.): pic(c, 'props25b', 1, x, y, h, rot=rot)
_tk = {}
def trunk(c, n, x, off, h=900):
    """long tree trunk behind a climber; the frames are lined up by their own piece of trunk; off = metres climbed in px"""
    if n not in _tk:
        S = []
        O = {'k25climbT': ('k25climb', range(8)), 't25climbT': ('t25climb', range(8)), 'd25climbT': ('d25act', (3, 4))}[n]   # the trunk itself is wiped from the climbing sheets; its place is measured on the originals
        for f in [sheet(O[0]).fr[i] for i in O[1]]:
            a = f.mips[0][1]; best = None
            for y in (f.h - 6, 6, f.h - 14, 14):
                xs = np.nonzero(a[y, :, 3] > 200)[0]
                if len(xs) > 40: best = (xs.min(), xs.max(), a[y - 4:y + 4, xs.min() + 12:xs.max() - 12, :3].reshape(-1, 3).mean(0)); break
            S.append(best)
        ok = [s for s in S if s]; w = float(np.median([s[1] - s[0] for s in ok])); col = np.array({'k': (71, 98, 132), 't': (62, 90, 118), 'd': (68, 93, 127)}[n[0]], float)
        for f, s in zip(sheet(n).fr, S):
            if s: f.ax = (s[0] + s[1]) / 2
        _tk[n] = (w, tuple(float(v) for v in col))
    w, col = _tk[n]; s = h / sheet(n).ref; T_ = c.tint; cc = lambda k: tuple(int(min(255, v * k * q)) for v, q in zip(col, (T_[2], T_[1], T_[0]))); x0, _ = c.P(x - w * s / 2, 0); x1, _ = c.P(x + w * s / 2, 0); cv2.rectangle(c.cv, (int(x0), 0), (int(x1), H), cc(1), -1); r = random.Random(5)
    for i in range(16):
        bx = r.uniform(x0 + 14, x1 - 14); L = r.uniform(80, 220) * c.z; y = (r.uniform(0, 1500) + off * c.z) % 1500 - 240; cv2.line(c.cv, (int(bx), int(y)), (int(bx + r.uniform(-8, 8)), int(y + L)), cc(.72), max(2, int(6 * c.z)), cv2.LINE_AA)
    [cv2.line(c.cv, (int(q), 0), (int(q), H), (20, 16, 20), max(3, int(7 * c.z)), cv2.LINE_AA) for q in (x0, x1)]
def branches(c, off, x=960, sp=430):
    S = sheet('branch25').fr; n0 = math.floor(off / sp)
    for i in range(n0 - 3, n0 + 4):
        y = off - i * sp + 120; f = S[(i * 5 + 1) % len(S)]; right = i % 2 == 0
        c.fr(make_side(f), x + (30 if right else -30), y, 860 / f.w, rot=-6 if right else 6, flip=not right)
def make_side(f): f.ax = 6; f.ay = f.h * .8; return f
def climb(c, n, t0, x=960, y=1000, h=900, cyc=1.1, v=260, bg='tree25', tint=None, leaves=True, blur=12, seq=None):
    off = v * (c.t - t0); c.bg(bg, blur=blur, tint=tint); (branches(c, off) if leaves else None); trunk(c, n, x, off, h); fr = seq or range(len(sheet(n).fr)); c.spr(n, fr[int(((c.t - t0) / cyc % 1) * len(fr))], x, y, h, shadow=False)
def csfx(t0, t1, cyc=1.1): every(t0 + .2, t1, cyc / 2, 'knock', .35)
def wk(c, n, x, y, h, seq=None): c.walk(n, x, y, h, seq=seq, sh_w=h * .5)
def rst(t0, t1, cy, g=.45): every(t0 + cy / 4, t1, cy / 2, 'step', g)
# ---------- AGE / BOX ----------
AK = [(T(5), 8, 1), (T(11), 9, 2), (T(12), 10, 3), (T(14), 11, 4), (T(15), 13, 6), (T(21), 14, 7), (T(22), 15, 8), (T(24), 16, 9), (T(27), 17, 10)]
HON = [(T(5) + 1.9, T(6)), (T(8), T(10)), (T(12) + .1, T(12) + 1.6), (T(13), T(14)), (T(15) + 1.8, T(17)), (T(20), T(21)), (T(21) + 1.6, T(22)), (T(23), at(23, 'real') - .15), (T(25), at(25, "you're") - .1), (T(27) + 1.8, T(30))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    a, b = [(a, b) for q, a, b in AK if t >= q][-1]; x = 1920 - 540; box(c, x, 36, 500, 150); label(c, f'AGE {a}', x + 255, 84, 62, YEL); label(c, f'BOX {b} OF 10', x + 255, 146, 48, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t): c.move(U(t, 0, T(1)), (960, 600, 1.1), (900, 560, 1.4)); c.bg('kitchenday'); c.tint = AMB; c.spr('k25act', 6, 860, G, 720, **c.breathe(.01, 4)); c.glow(900, 560, 260, (255, 220, 140), .35); c.text('1 WORKOUT', 1400, 200, 130, at(0, 'one') - .05, None, col=YEL, anim='slam'); c.text('PER BIRTHDAY', 1400, 340, 88, at(0, 'every') - .05, None)
sfx(at(0, 'one'), 'slam', .8); sfx(at(0, 'every'), 'pop', .8)
@scene(1, 2, 'cut')
def h1(c, t):
    c.cam(960, 540, lerp(1., 1.06, U(t, T(1), T(2)))); c.bg('kitchenday', blur=8, dark=.25); q = at(1, 'one') - .1
    for i in range(10):
        a = T(1) + .1 + i * .09; k = back(U(t, a, a + .25)); x = 290 + (i % 5) * 335; y = 470 + (i // 5) * 390
        if k > .02: gift(c, x, y, 290 * k * (1 + (.08 * math.exp(-8 * max(0, t - q - i * .18)) if t > q + i * .18 else 0)), 8 + i if t > q + i * .18 else None)
    c.text('10 BOXES', 960, 100, 90, T(1) + .1, q, col=YEL); c.text('AGE 8 TO 17', 960, 100, 90, q, None, col=YEL)
every(T(1) + .1, T(1) + 1., .09, 'pop', .6); every(at(1, 'one'), at(1, 'one') + 1.8, .18, 'click', .6)
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, 'but') - .1; c.move(U(t, T(2), T(3)), (960, 560, 1.1), (960, 560, 1.35)); c.bg('kitchenday', tint=None if t > q else (.8, .78, .86)); c.tint = AMB
    if t < q: c.spr('d25act', 7, 960, G, 780, alpha=1 - ease(U(t, T(2) + .3, q))); c.glow(960, 560, 420, (255, 230, 170), .4 * (1 - U(t, T(2) + .3, q)))
    else: c.spr('k25act', 2, 760, G, 700, **c.breathe()); c.shadow(1180, 900, 260); gift(c, 1180, 900, 220); c.text('STILL YOUR\nCOACH', 1400, 230, 110, at(2, 'coach') - .4, None, col=YEL)
sfx(T(2) + .3, 'low', .7); sfx(at(2, 'but'), 'paper', .8); sfx(at(2, 'coach') - .3, 'reveal', .7)
@scene(3, 4, 'cut')
def h3(c, t): q = at(3, "there's") - .1; c.move(U(t, T(3), T(4)), (960, 560, 1.05), (960, 600, 1.4)); c.bg('kitchennight', blur=8); c.shadow(960, 900, 700); pic(c, 'props25', 1, 960, 900, 460); k = back(U(t, q, q + .35)); (key(c, 960 + 0, 560 + 10 * math.sin(t * 3), 260 * k, 8 * math.sin(t * 2)), c.glow(960, 440, 260, (255, 215, 110), .5)) if k > .02 else None; c.text('EMPTY?', 960, 150, 140, at(3, 'empty') - .1, q); c.text('A KEY', 960, 130, 150, q, None, col=YEL)
sfx(at(3, 'empty'), 'low', .8); sfx(at(3, "there's"), 'magic', .9)
@scene(4, 5, 'cut')
def h4(c, t): c.move(U(t, T(4), T(5)), (960, 540, 1.0), (960, 540, 1.15)); c.bg('hall24', tint=(1.5, 1.4, 1.4)); c.fr(sheet('props25b').fr[1], 960, 860, 1.1 * (1 + .03 * math.sin(t * 3)), rot=10 * math.sin(t * 1.7)); c.text('1 YEAR TO FIND THE DOOR', 960, 130, 100, at(4, 'one') - .1, None, col=YEL)
sfx(at(4, 'one'), 'clock', .8); sfx(at(4, 'door'), 'knock', .9)
# ================= AGE 8 =================
card(T(5), 'AGE 8', 'BOX 1', 1.7)
TB = (1480, 560)   # table top of kitchenday
@scene(5, 6, 'whip')
def a5(c, t):
    q = at(5, "there's") - .1; b = at(5, 'your', 1) - .1; c.move(U(t, T(5), T(6)), (1000, 580, 1.05), (1330, 520, 1.7)); c.bg('kitchenday'); c.tint = AMB; gift(c, TB[0], TB[1], 200, i=0); c.spr('k25act', 0 if t < q else 7, 1080, G, 640, **c.breathe()); X, Y = c.P(TB[0], TB[1] - 70)
    if t > b: c.text('FOR YOU', X, Y + 40, 44 * c.z / 1.5, b, None, col=INK, stroke=0, f=F_HAND, box=(251, 243, 220))
sfx(at(5, "there's"), 'reveal', .8); sfx(at(5, 'handwriting') - .2, 'scribble', .8)
@scene(6, 7, 'cut')
def a6(c, t):
    a, b = at(6, 'all') - .1, at(6, 'he', 1) - .1; c.move(U(t, T(6), T(7)), (960, 580, 1.05), (900, 600, 1.35)); c.bg('hospital25'); c.tint = BLU; c.act('d25act', [(T(6), 0), (at(6, 'packed'), 1), (b, 2)], 820, G, 800); n = int(10 * U(t, a, a + .9)) if t > a else 3
    for i in range(n): gift(c, 1240 + (i % 4) * 130 + (i // 4) * 60, G + 10 - (i // 4) * 118, 128)
    c.text('ONE A YEAR', 1400, 200, 110, at(6, 'one') - .1, None, col=YEL)
sfx(at(6, 'packed'), 'paper', .8); every(at(6, 'all'), at(6, 'all') + .9, .12, 'pop', .5); sfx(at(6, 'one'), 'reveal', .6)
L7 = [(7, 'hey', 0, 'Hey, champ!'), (7, 'happy', 0, 'Happy birthday.'), (7, "here's", 0, 'Your job this year:'), (7, 'learn', 0, 'jump 100 times.'), (7, "you'll", 0, "(You'll want to"), (7, 'throw', 0, 'throw it out.'), (7, 'normal', 0, 'I did.)')]
@scene(7, 8, 'cut')
def a7(c, t):
    a, b, d = at(7, 'hey') - .15, at(7, "you'll") - .1, at(7, 'i') - .1
    if t < a: c.move(U(t, T(7), a), (960, 560, 1.1), (960, 580, 1.3)); c.bg('kitchenday', blur=6); c.tint = AMB; c.spr('k25act', 1, 760, G, 700); pic(c, 'props25', 2, 1300, 760, 380 * back(U(t, T(7) + .7, T(7) + 1.)), rot=4 * math.sin(t * 3)) if t > T(7) + .7 else None
    else: c.move(U(t, a, T(8)), (960, 580, 1.0), (1000, 560, 1.12)); c.bg('hospital25' if t < b or t > d else 'kitchenday', blur=0 if t < b or t > d else 3); c.tint = BLU if t < b or t > d else AMB; c.spr('d25act', 0 if t < b else 2, 1420, G, 780, **c.breathe()) if t < b or t > d else c.spr('k25act', 4, 1440, G, 680, **c.breathe()); letter(c, L7, a, big=92)
lsfx(L7); sfx(T(7) + .7, 'pop', .8)
@scene(8, 9, 'cut')
def a8(c, t):
    q = at(8, 'then') - .1; c.bg('garden25'); c.tint = LAWN; u = U(t, at(8, 'throw') - .1, at(8, 'window'))
    if t < q: c.move(U(t, T(8), q), (1050, 560, 1.05), (900, 600, 1.15)); c.bg('garden25'); pic(c, 'props25', 2, lerp(1640, 760, u), lerp(430, G - 20, u) - 420 * math.sin(math.pi * u), 170, rot=-720 * u); c.text('NOPE!', 480, 200, 140, at(8, 'throw') - .1, None, col=YEL)
    else: c.move(U(t, q, T(9)), (960, 600, 1.15), (860, 640, 1.35)); c.bg('garden25'); c.act('k25act', [(q, 0), (at(8, 'pick') - .1, 4)], 800, G, 640); (pic(c, 'props25', 2, 1020, G, 150) if t < at(8, 'pick') - .1 else None); c.text('OKAY...', 1400, 330, 120, at(8, 'pick') - .1, None)
sfx(at(8, 'throw') - .1, 'whoosh', 1.); sfx(at(8, 'window') + .05, 'thud', .8); sfx(at(8, 'pick'), 'pop', .7)
@scene(9, 11, 'cut')
def a9(c, t):
    q = at(9, 'you', 1) - .1; w = [at(9, 'ninety') - .1, at(9, 'ninety', 1) - .1, at(9, 'one') - .1]; b = T(10); c.move(U(t, T(9), T(11)), (960, 580, 1.05), (900, 560, 1.35)); c.bg('garden25'); c.tint = LAWN
    if t < q: c.spr('k25rope', ROPE[int((t / .62 % 1) * 6)], 860, G - (34 if ROPE[int((t / .62 % 1) * 6)] == 4 else 0), 640); n = int(97 * U(t, T(9), w[0])) if t < w[0] else 98 if t < w[1] else 99 if t < w[2] else 100; c.text(str(n), 1420, 360, 230, None, None, col=YEL if n < 100 else GRN)
    elif t < b: c.spr('k25act', 7, 860, G, 640, **c.breathe()); c.text('100!  DAD?', 1420, 340, 100, q, None)
    else: c.spr('k25act', 6, 860, G, 640, **c.breathe(.01, 3)); c.glow(890, 700, 220, (255, 220, 140), .4)
every(T(9) + .2, at(9, 'you', 1), .62, 'step', .4); [sfx(x, 'pop', .8) for x in (at(9, 'ninety'), at(9, 'ninety', 1))]; sfx(at(9, 'one'), 'reveal', 1.); sfx(T(10), 'low', .5)
# ================= AGE 9 =================
card(T(11), 'AGE 9', 'BOX 2: GLOVES', 1.6)
L11 = [(11, 'climb', 0, 'Climb the big tree.'), (11, "don't", 0, "Don't look down."), (11, 'okay', 0, 'Okay, once.'), (11, "it's", 0, "It's nice.")]
@scene(11, 12, 'whip')
def b11(c, t):
    a = at(11, 'climb') - .15; b = at(11, "don't") - .1; q = at(11, 'okay') - .1
    if t < a: c.move(U(t, T(11), a), (960, 560, 1.1), (960, 560, 1.25)); c.bg('kitchenday', blur=6); c.tint = AMB; c.spr('k25act', 1, 700, G, 700); pic(c, 'props25', 3, 1270, 800, 420 * back(U(t, T(11) + 1.5, T(11) + 1.8)), rot=4 * math.sin(t * 3)) if t > T(11) + 1.5 else None
    elif t < b: c.move(U(t, a, b), (960, 540, 1.0), (1100, 520, 1.15)); c.bg('tree25'); c.tint = WARM; c.spr('k25act', 5, 1330, G, 480)
    elif t < q: c.cam(760, 560, 1.05); climb(c, 'k25climbT', b, 1230, 1050, 980)
    else: c.move(U(t, q, T(12)), (760, 560, 1.0), (760, 600, 1.12)); climb(c, 'k25climbT', b, 1230, 1050, 980, v=260 * 0 + 40, seq=(5,)); c.glow(1300, 900, 500, (255, 235, 170), .3)
    if t > a: letter(c, L11, a, big=100, h=620)
lsfx(L11); sfx(T(11) + 1.5, 'pop', .8); csfx(at(11, "don't"), at(11, 'okay'))
# ================= AGE 10 =================
L12 = [(12, 'run', 0, 'Run to the lake'), (12, 'back', 0, 'and back.'), (12, "don't", 0, "Don't go alone."), (12, 'find', 0, 'Find a slower friend.'), (12, 'wait', 0, 'WAIT for him.')]
@scene(12, 13, 'whip', walk=(.6, 700))
def b12(c, t):
    a = at(12, 'run') - .15
    if t < a: c.pan = 0; c.move(U(t, T(12), a), (960, 560, 1.1), (960, 560, 1.25)); c.bg('kitchenday', blur=6); c.tint = AMB; c.spr('k25act', 1, 700, G, 720); pic(c, 'props25', 4, 1270, 760, 340 * back(U(t, T(12) + .7, T(12) + 1.)), rot=6 * math.sin(t * 5)) if t > T(12) + .7 else None; c.text('10!', 1260, 200, 150, T(12) + .1, T(12) + .7, col=YEL)
    else: c.cam(960, 600, 1.05); c.bg('sidelake'); c.tint = NOON; wk(c, 'k25run', 1430, G, 600); letter(c, L12, a, big=92, h=640)
lsfx(L12); sfx(T(12) + .7, 'whistle', .9); rst(at(12, 'run'), T(13), .6)
@scene(13, 14, 'cut', walk=(.6, 700))
def b13(c, t):
    a, b, d = at(13, "he's") - .1, at(13, 'you', 1) - .1, at(13, 'by') - .1
    if t < b: c.pan = 0 if t < a else 380 * (t - a); c.cam(960, 600, 1.08); c.bg('sidelake'); c.tint = NOON; (c.spr('sam25', 5, 960, G, 620) if t < a else c.walk('sam25run', 900, G, 600, sh_w=300)); c.text('SAM', 1450, 340, 160, at(13, 'sam') - .1, a, col=YEL); c.text('SLOW', 1450, 340, 150, a, None)
    elif t < d: c.pan = 380 * (b - a); c.move(U(t, b, d), (960, 600, 1.08), (960, 620, 1.2)); c.bg('sidelake'); c.tint = NOON; c.spr('sam25', 2, 640, G, 590, **c.breathe(.02, 8)); c.spr('k25act', 5, 1240, G, 620, **c.breathe()); c.text('WAIT.', 960, 200, 130, b, None, col=YEL)
    else: c.cam(960, 600, 1.05); c.bg('sidelake'); c.tint = GOLD; c.walk('sam25run', 720, G, 620, sh_w=300); wk(c, 'k25run', 1180, G, 620); c.text('SAME SPEED', 860, 150, 120, d + .4, None, col=GRN)
sfx(at(13, 'sam'), 'pop', .9); rst(at(13, "he's"), at(13, 'you', 1), .6); rst(at(13, 'by'), T(14), .6, .6); sfx(at(13, 'by') + .4, 'reveal', .7)
# ================= AGE 11 =================
L14 = [(14, 'do', 0, 'Do this 10 times.'), (14, 'if', 0, 'If you fall,'), (14, 'drawing', 1, 'the drawing is'), (14, 'wrong', 0, 'wrong, not you.')]
@scene(14, 15, 'whip')
def b14(c, t):
    b, a = at(14, 'one') - .1, at(14, 'do') - .15; f = at(14, 'fall') - .05; v = at(14, 'very', 1) - .1
    if t < b: c.move(U(t, T(14), b), (960, 600, 1.1), (960, 660, 1.4)); c.bg('kitchenday', blur=6); c.tint = AMB; c.spr('k25act', 5, 640, G, 740); c.shadow(1180, 890, 150); gift(c, 1180, 890, 120); c.text('AGE 11', 1400, 230, 130, T(14) + .05, None, col=YEL)
    elif t < a: c.cam(960, 540, 1); c.bg('kitchenday', blur=12, dark=.2); c.fr(sheet('props25').fr[5], 960, 1000, 1.7 * back(U(t, b, b + .3)), rot=-3 + 2 * math.sin(t * 2)); c.text('ART: 2/10', 1500, 260, 100, v, None, col=YEL)
    else: c.move(U(t, a, T(15)), (960, 640, 1.05), (1060, 660, 1.15)); c.bg('garden25'); c.tint = LAWN; c.spr('k25push', PK[int(((t - a) / 1.1 % 1) * 10)] if t < f else 7, 1440, G, 330, sh_w=700); letter(c, L14, a, x=470, y=420, big=100, h=560)
lsfx(L14); sfx(at(14, 'one'), 'paper', 1.); sfx(at(14, 'very', 1), 'pop', .7); sfx(at(14, 'fall'), 'thud', .9)
# ================= AGE 13 =================
card(T(15), 'AGE 13', 'ANGRY', 1.6)
SH = (955, 436)
@scene(15, 17, 'whip')
def d15(c, t):
    q = T(16); m = at(16, 'for', 1) - .1; tn = at(16, 'you') - .1; c.move(U(t, T(15), T(17)), (960, 560, 1.0), (955, 420, 1.9)); c.bg('shelf25'); c.tint = NC; gift(c, SH[0], SH[1], 150, None if t > tn + .3 else 13); (c.act('t15act', [(T(15), 0), (at(15, "don't") - .1, 7 if False else 6)], 500, G, 800) if t < q + 1.5 else None); c.text('NO.', 1380, 360, 180, at(15, "don't") - .1, q, col=RED, anim='slam'); c.text('1 WEEK', 480, 250, 120, at(16, 'week') - .1, m, col=YEL); c.text('1 MONTH', 480, 250, 120, m, tn, col=YEL)
sfx(at(15, "don't"), 'slam', .8); sfx(at(16, 'week'), 'clock', .7); sfx(at(16, 'month'), 'clock', .7); sfx(at(16, 'turn'), 'clank', .4)
@scene(17, 18, 'cut')
def d17(c, t): a = at(17, 'you', 0) - .1; b = at(17, 'you', 1) - .1; c.tremble(3 if t > a else 0); c.move(U(t, T(17), T(18)), (900, 560, 1.1), (760, 480, 1.5)); c.bg('shelf25', tint=(.95, .8, .85)); c.tint = NC; gift(c, SH[0] + 180, SH[1], 150); c.spr('t15act' if t < a else 't25act', 0 if t < a else 7, 640, G, 800); say(c, "YOU DON'T KNOW ME.", 1380, 660, a, b, size=84); say(c, "YOU DON'T KNOW\nANYTHING ABOUT ME.", 1380, 660, b, None, size=72)
sfx(at(17, 'shout'), 'low', .9); sfx(at(17, 'you'), 'thud', .9); sfx(at(17, 'you', 1), 'thud', 1.)
@scene(18, 19, 'cut')
def d18(c, t): c.move(U(t, T(18), T(19)), (960, 600, 1.15), (900, 560, 1.4)); c.bg('shelf25'); c.tint = NC; c.spr('t15act', 1, 860, G, 800, **c.breathe()); c.text('TO PROVE IT', 1430, 260, 96, at(18, 'prove') - .1, None, col=YEL)
sfx(at(18, 'open'), 'paper', .9)
L19 = [(19, "you're", 0, "You're 13, so you're"), (19, 'mad', 0, 'probably mad at me.'), (19, "that's", 0, "That's fine."), (19, 'mad', 1, "I'm mad at me too."), (19, 'boxing', 0, 'Boxing bag: garage,'), (19, 'behind', 0, 'behind the skis.'), (19, 'hit', 0, 'Hit it until you'), (19, 'breathe', 0, 'can breathe.')]
@scene(19, 20, 'cut')
def d19(c, t):
    q = at(19, 'there') if False else at(19, "there's") - .1
    c.move(U(t, T(19), T(20)), (960, 560, 1.0), (1040, 540, 1.12))
    if t < q: c.bg('shelf25'); c.tint = NC; c.act('t15act', [(T(19), 3), (at(19, "that's") - .1, 7)], 1430, G, 800, amp=.01)
    else: c.bg('garage25'); c.tint = AMB; c.spr('t15act', 3, 1420, G, 780, **c.breathe())
    letter(c, L19, T(19), big=84, h=880, y=470)
lsfx(L19); sfx(at(19, "that's"), 'heart', .9)
_hb = at(20, 'and') - .1
@scene(20, 21, 'cut')
def d20(c, t):
    p = .36; k = int((t - T(20)) / p); e = ((t - T(20)) / p) % 1; c.move(U(t, T(20), T(21)), (960, 560, 1.1), (960, 540, 1.35)); c.bg('garage25'); c.tint = AMB
    if t < _hb: c.shake(T(20) + k * p + .1, 9, .15); c.spr('t25bag', (2, 5, 6, 7)[k % 4], 900 + 6 * math.sin(e * 6), G, 860, shadow=False); c.shadow(820, G, 420); c.text('1 HOUR', 430, 240, 120, at(20, 'hour') - .1, None, col=YEL)
    else: c.shadow(840, G, 420); c.spr('t25bag', 8, 900, G, 860, shadow=False, **c.breathe(.012, 3)); c.text('...breathe', 430, 280, 96, at(20, 'breathe') - .2, None, col=GRN, anim='fade')
every(T(20) + .1, _hb, .36, 'thud', .9); sfx(at(20, 'breathe') - .1, 'low', .6)
# ================= AGE 14 =================
card(T(21), 'AGE 14', 'THE BAR', 1.5)
_pu = at(21, 'when') - .1
def bar(c, x, y, h, fr): f = sheet('t25pull').fr[fr]; o = f.ay; yy = int((f.mips[0][1][:int(f.h * .3), :, 3] > 200).sum(1).argmax()); f.ay = yy; X0, Y0 = c.P(x - 700, y); X1, _ = c.P(x + 700, y); cv2.rectangle(c.cv, (int(X0), int(Y0 - 9 * c.z)), (int(X1), int(Y0 + 9 * c.z)), (30, 24, 28), -1); cv2.rectangle(c.cv, (int(X0), int(Y0 - 5 * c.z)), (int(X1), int(Y0 + 5 * c.z)), (176, 170, 164), -1); c.fr(f, x, y, h / 790); f.ay = o
@scene(21, 22, 'whip')
def d21(c, t):
    q = at(21, 'it') - .1; s = at(21, 'sam') - .1; n = at(21, 'neighbors') - .1; c.bg('garage25'); c.tint = AMB
    if t < s:
        c.move(U(t, T(21), s), (960, 560, 1.05), (960, 540, 1.25)); c.bg('garage25'); u = .5 + .5 * math.sin((t - q) * 5); bar(c, 960, 210, 840, (7, 6)[int(u * 1.99)] if t < _pu else (6, 1, 2, 3, 4)[min(4, int(U(t, _pu, _pu + 1.) * 5))]); m = 1 + int(6.99 * U(t, q, _pu)) if t < _pu else 7; c.text(f'MONTH {m}', 420, 220, 110, q, None, col=YEL); c.text('0' if t < _pu + .8 else '1!', 1500, 330, 200, q, None, col=WHT if t < _pu + .8 else GRN); c.tremble(3 if t < _pu + .8 and t > q else 0)
    else: c.tremble(7); c.move(U(t, s, T(22)), (960, 580, 1.15), (960, 520, 1.45)); c.bg('garage25'); c.spr('sam25', 3, 960, G, 760, sy=1 + .03 * math.sin(t * 40)); c.text('AAAAAAH!', 960, 160, 170, s + .05, None, col=YEL, rot=2 * math.sin(t * 30)); (c.flash(t - (t * 3 % 1) * .3, .3, col=(255, 60, 60) if int(t * 3) % 2 else (70, 110, 255), a=.28) if t > n else None)
every(at(21, 'it'), _pu, .63, 'creak', .3); sfx(_pu + .8, 'boom', .8); sfx(at(21, 'sam') - .05, 'crowd:1.5', 1.4); sfx(at(21, 'sam'), 'slam', .8); sfx(at(21, 'police') - .4, 'alarm', .7)
# ================= AGE 15 =================
L22 = [(22, 'see', 0, 'See?'), (22, 'nobody', 0, 'Nobody starts strong.'), (22, 'not', 0, 'Not even me.'), (22, 'carry', 0, "Carry mom's bags."), (22, 'all', 0, 'ALL of them.'), (22, 'every', 0, 'EVERY time.')]
card(T(22), 'AGE 15', 'BOX 8: A PHOTO', 1.6)
@scene(22, 23, 'whip')
def e22(c, t):
    a = at(22, 'see') - .15; s = at(22, 'skinnier') - .2
    if t < a: c.cam(960, 540, 1); c.bg('kitchenday', blur=12, dark=.2); c.fr(sheet('props25').fr[6], 960, 1010, 1.5 * back(U(t, T(22) + .2, T(22) + .5)), rot=-3 + 2 * math.sin(t * 2)); c.text('DAD, 15', 1500, 300, 110, T(22) + 1.7, s, col=YEL); c.text('SKINNY!', 1500, 300, 120, s, None, col=GRN)
    else: b = at(22, 'carry') - .1; c.move(U(t, a, T(23)), (960, 560, 1.0), (1040, 540, 1.12)); c.bg('kitchenday'); c.tint = AMB; (c.spr('t15act', 3, 1430, G, 800, **c.breathe()) if t < b else (c.spr('mom21', 3, 1600, G - 10, 760, flip=True), c.spr('t15act', 4, 1240, G, 800))); letter(c, L22, a, big=92, h=760, x=470)
lsfx(L22); sfx(at(22, 'skinnier') - .1, 'pop', .9)
@scene(23, 24, 'cut')
def e23(c, t):
    a, b = at(23, 'and') - .1, at(23, 'and', 1) - .1
    c.move(U(t, T(23), T(24)), (960, 600, 1.05), (1040, 560, 1.25)); c.bg('kitchennight'); c.tint = AMB; c.spr('mom21', 3 if t < a else 2, 1330, G - 10, 760, flip=True, **c.breathe(.006, 2)); c.spr('t15act' if t < b else 't25act', 4 if t < b else 3, 780, G, 800, **c.breathe()); c.text('THE REAL WORKOUT', 960, 90, 84, at(23, 'real') - .1, None, col=YEL)
sfx(T(23) + .3, 'step', .5); sfx(at(23, 'tired'), 'low', .6); sfx(at(23, 'real'), 'reveal', .6)
# ================= AGE 16 =================
card(T(24), 'AGE 16', 'BOX 9: SHOES', 1.6)
L24 = [(24, 'i', 0, 'I had to guess.'), (24, 'how', 0, 'How tall are you?'), (24, 'i', 1, 'I bet: taller than me.'), (24, 'go', 0, 'Go and find out.')]
@scene(24, 25, 'whip')
def e24(c, t):
    a = at(24, 'i') - .15; s = at(24, 'two') - .1
    if t < a: c.move(U(t, T(24), a), (960, 560, 1.05), (960, 600, 1.25)); c.bg('kitchenday', blur=8); c.tint = AMB; c.shadow(960, 860, 700); pic(c, 'props25b', 0, 960, 870, 420 if t < s else 300); c.text('2 SIZES SMALL', 960, 200, 120, s, None, col=YEL)
    else: c.move(U(t, a, T(25)), (960, 560, 1.0), (1040, 540, 1.12)); c.bg('frame25' if t > at(24, 'go') - .1 else 'kitchenday'); c.tint = AMB; c.act('t15act', [(a, 3), (at(24, 'go') - .1, 2)], 1430, G, 800); letter(c, L24, a, big=92, h=640, x=470)
lsfx(L24); sfx(at(24, 'two'), 'pop', .8)
@scene(25, 27, 'cut')
def e25(c, t):
    q = at(25, 'you') - .1; b = at(25, "you're") - .1; d = T(26); c.move(U(t, T(25), T(27)), (860, 520, 1.05), (840, 330, 1.7)); c.bg('frame25'); y = 330
    x0, y0 = c.P(600, y); x1, y1 = c.P(800, y); cv2.line(c.cv, (int(x0), int(y0)), (int(x1), int(y1)), (60, 50, 60), int(6 * c.z), cv2.LINE_AA); c.text('DAD', 690, 385, 74, col=(70, 60, 130), stroke=0, f=F_HAND, world=True)
    if t > q: c.tint = AMB; c.spr('t15act', 0 if t < d else 7, 1080, 330 - 26 + 1010 if False else 1330, 1030, **c.breathe(.004, 2)); 
    if t > b: k = U(t, b, b + .4); xa, ya = c.P(600, y - 34); xb, yb = c.P(600 + 420 * k, y - 34); cv2.line(c.cv, (int(xa), int(ya)), (int(xb), int(yb)), (90, 220, 100), int(8 * c.z), cv2.LINE_AA); c.text('+1/2 INCH', 1500, 230, 100, b + .3, d, col=GRN)
sfx(at(25, 'mark'), 'scribble', .8); sfx(at(25, "you're") - .1, 'scribble', 1.); sfx(at(25, 'half'), 'reveal', .7); sfx(T(26), 'low', .6)
# ================= AGE 17 =================
card(T(27), 'AGE 17', 'THE LAST BOX', 1.8)
@scene(27, 28, 'whip')
def g27(c, t): c.move(U(t, T(27), T(28)), (960, 580, 1.05), (960, 540, 1.4)); c.bg('kitchennight'); c.tint = AMB; c.spr('t15act', 0, 640, G, 800, **c.breathe()); c.shadow(1130, 900, 270); gift(c, 1130, 900, 230, 17); c.glow(1130, 860, 280, (255, 220, 140), .3 + .1 * math.sin(t * 3)); c.text('NO MORE AFTER', 1400, 330, 90, at(27, "there") - .1, None, col=YEL)
sfx(at(27, 'last'), 'low', .8); sfx(at(27, 'evening'), 'clock', .7)
@scene(28, 29, 'cut')
def g28(c, t):
    a, b = at(28, 'no') - .1, at(28, 'you') - .1; c.move(U(t, T(28), T(29)), (960, 580, 1.1), (960, 540, 1.35)); c.bg('kitchennight'); c.tint = AMB; s = at(28, 'you', 1) - .1; c.act('t25act', [(T(28), 0), (b, 1), (at(28, 'nothing') - .1, 2)], 860 + (8 * math.sin(t * 40) if s < t < at(28, 'nothing') - .1 else 0), G, 800); k = back(U(t, at(28, 'key') - .2, at(28, 'key') + .1)); (key(c, 1420, 560, 300 * k, 8 * math.sin(t * 2)) if k > .02 and t < b else None); c.text('NO LETTER', 1420, 760, 100, a, b, col=RED); c.text('NOTHING', 1420, 350, 120, at(28, 'nothing') - .1, None)
sfx(at(28, 'key') - .1, 'magic', .8); sfx(at(28, 'no'), 'low', .8); every(at(28, 'you', 1), at(28, 'nothing') - .2, .16, 'clank', .35)
@scene(29, 30, 'cut')
def g29(c, t):
    a, b, d = at(29, 'the', 1) - .1, at(29, 'old') - .2, at(29, 'nothing') - .1
    if t < a: q = (t - T(29)) / max(.1, a - T(29)); i = int(q * 3.99); c.move(q, (960, 560, 1.2), (960, 560, 1.35)); c.bg(('door21', 'door22', 'room26', 'hall24')[i], tint=(1.3, 1.25, 1.2) if i in (0, 3) else None); c.tint = AMB; c.spr('t25act', 0, 520, G, 800); c.text('X', 1500, 300, 260, T(29) + i * (a - T(29)) / 4 + .2, None, col=RED, anim='slam')
    else: k = 3 if t < b else 2; c.move(U(t, a, T(30)), (960, 580, 1.1), (960, 560, 1.25)); c.bg('garden25' if t < b else 'garage25', blur=2); c.tint = LAWN if t < b else AMB; (c.shadow(1200, G, 700), pic(c, 'props25b', 3 if t < b else 2, 1200, G, 640 if t < b else 380)); c.spr('t25act', 0 if t < d else 2, 560, G, 800); c.text('X', 1200, 330, 260, (a if t < b else b) + .5, None, col=RED, anim='slam')
[sfx(T(29) + (i + .2 / 1) * (at(29, 'the', 1) - T(29)) / 4, 'knock', .8) for i in range(4)]; sfx(at(29, 'shed'), 'knock', .8); sfx(at(29, 'car'), 'clank', .8)
@scene(30, 31, 'cut')
def g30(c, t): q = at(30, 'he') - .15; c.move(U(t, T(30), T(31)), (960, 560, 1.05), (1040, 480, 1.22)); c.bg('kitchenday'); c.tint = AMB; c.spr('t25act', 3, 640, G, 800); c.act('mom21', [(T(30), 2), (at(30, 'smiles') - .1, 6)], 1260, G - 10, 780, flip=True); say(c, "HE SAID YOU'D FIND IT\nWHEN YOU'RE STRONG ENOUGH.", 960, 100, q, None, col=(176, 90, 40), size=52)
sfx(at(30, 'smiles'), 'reveal', .6)
_m = [T(31)] + [at(31, 'the', i) - .1 for i in range(4)] + [T(32)]
@scene(31, 32, 'whip', walk=(.48, 1000))
def g31(c, t):
    k = [i for i in range(5) if t >= _m[i]][-1]; q = _m[k]
    if k == 0: c.cam(960, 590, 1.08); c.bg('sidelake', tint=GOLD); c.tint = GOLD; wk(c, 't25run', 960, G, 720, RT); c.speed(.4, 30); c.text("IT'S A TEST!", 960, 180, 120, at(31, 'because') - .1, None, col=YEL)
    elif k == 1: c.pan = 0; c.move(U(t, q, _m[2]), (960, 580, 1.1), (960, 560, 1.25)); c.bg('garden25'); c.tint = LAWN; c.spr('k25rope', 0, -900, G, 10); hero_rope(c, t)
    elif k == 2: c.cam(960, 590, 1.1); c.bg('sidelake'); c.tint = NOON; wk(c, 't25run', 960, G, 740, RT); c.speed(.6, 40)
    elif k == 3: c.pan = 0; c.move(U(t, q, _m[4]), (960, 560, 1.1), (960, 540, 1.2)); c.bg('garage25'); c.tint = AMB; bar(c, 960, 210, 840, PU[int(((t - q) / .7 % 1) * 10)])
    else: c.pan = 0; e = int((t - q) / .24); c.shake(q + e * .24 + .05, 10, .12); c.move(U(t, q, T(32)), (960, 560, 1.15), (960, 540, 1.3)); c.bg('garage25'); c.tint = AMB; c.spr('t25bag', (2, 5, 6, 7)[e % 4], 900, G, 860, shadow=False)
    if k: c.text(('ROPE', 'LAKE', 'BAR', 'BAG')[k - 1], 430, 230, 150, q, None, col=GRN, anim='slam')
def hero_rope(c, t):
    q = (t / .42) % 1; hop = 46 * abs(math.sin(math.pi * q)); y = G - hop; c.spr('t25act', 2, 960, y, 760, shadow=False); c.shadow(960, G, 340); a = 2 * math.pi * q; X0, Y0 = c.P(742, y - 505); X1, Y1 = c.P(1178, y - 505); X, Y = c.P(960, y - 440 + 530 * math.cos(a)); pts = np.array([[(1 - u) ** 2 * X0 + 2 * u * (1 - u) * X + u * u * X1, (1 - u) ** 2 * Y0 + 2 * u * (1 - u) * (2 * Y - (Y0 + Y1) / 2) * 1. + u * u * Y1] for u in np.linspace(0, 1, 26)], np.int32); cv2.polylines(c.cv, [pts], False, (40, 26, 30), 12, cv2.LINE_AA); cv2.polylines(c.cv, [pts], False, (70, 150, 230), 6, cv2.LINE_AA)
rst(T(31), _m[1], .48, .6); [sfx(x, 'slam', .7) for x in _m[1:5]]; every(_m[1], _m[2], .42, 'step', .5); rst(_m[2], _m[3], .48, .6); every(_m[4], T(32), .24, 'thud', .8)
@scene(32, 33, 'cut')
def g32(c, t): m = min(11, 1 + int(11 * U(t, T(32), at(32, 'eleven') + .4))); c.cam(960, 540, 1.); c.bg('hall24', tint=(1.5, 1.4, 1.4), blur=4); key(c, 960, 960, 420, 14 * math.sin(t * 3)); c.text(f'MONTH {m}', 960, 260, 200, None, None, col=YEL)
every(T(32), at(32, 'eleven') + .4, .16, 'click', .8)
_sa = at(33, 'and') - .1
@scene(33, 34, 'whip', walk=(.55, 800, _sa, 1.))
def t33(c, t):
    b = at(33, 'and', 1) - .1
    if t < _sa: c.cam(960, 590, 1.06); c.bg('sidetown'); c.tint = GOLD; wk(c, 't25run', 1130, G, 720, RT); c.walk('sam25run', 640, G, 640, sh_w=300)
    elif t < b: c.pan = 0; c.move(U(t, _sa, b), (960, 560, 1.05), (900, 560, 1.15)); c.bg('tree25'); c.tint = WARM; c.spr('t15act', 6, 1180, G, 700); c.spr('sam25', 2, 1500, G, 600)
    else: c.pan = 0; c.move(U(t, b, T(34)), (960, 640, 1.2), (820, 260, 1.7)); c.bg('tree25'); c.tint = WARM; c.glow(820, 120, 340, (255, 235, 160), .5); c.spr('t15act', 6, 1180, G, 700)
rst(T(33), _sa, .55, .6); sfx(_sa, 'step', .8); sfx(at(33, 'up') - .2, 'magic', .9)
@scene(34, 35, 'cut')
def t34(c, t): q = at(34, 'you', 2) - .1; c.move(U(t, T(34), T(35)), (960, 560, 1.0), (960, 540, 1.1)); climb(c, 'k25climbT', T(34), 960, 1060, 1000, v=200 if t < q else 0, tint=(1.1, 1., .78), seq=None if t < q else (5,)); c.text('AGE 9', 400, 220, 140, T(34) + .1, None, col=YEL); c.text('1 BRANCH', 1500, 260, 110, at(34, 'first') - .1, None)
csfx(T(34), at(34, 'you', 2)); sfx(at(34, 'first'), 'pop', .8)
@scene(35, 36, 'cut')
def t35(c, t):
    a, b = at(35, 'higher', 1) - .1, at(35, 'up') - .1; w = 0 if t < b else 1; c.ox = 22 * w * math.sin(t * 1.9); c.move(U(t, T(35), T(36)), (960, 560, 1.15), (960, 540, .98 + .06)); climb(c, 't25climbT', T(35), 960, 1010, 860, cyc=.85, v=420 if t < b else 380, bg='tree25' if t < b else 'top25', blur=12 if t < b else 6); c.text('HIGHER', 400, 230, 130, at(35, 'higher') - .1, a, col=YEL); c.text('HIGHER!', 1500, 230, 150, a, b, col=YEL); (wind(c, t) if t > b else None)
def wind(c, t):
    r = random.Random(3); lay = c.cv.copy()
    for i in range(14): y = r.uniform(80, 960); L = r.uniform(200, 460); x = (r.uniform(0, 2400) + t * r.uniform(900, 1500)) % 2600 - 400; cv2.line(lay, (int(x), int(y)), (int(x + L), int(y + 10 * math.sin(t * 3 + i))), (255, 250, 240), 5, cv2.LINE_AA)
    cv2.addWeighted(lay, .45, c.cv, .55, 0, dst=c.cv)
csfx(T(35), T(36), .85); sfx(at(35, 'higher'), 'pop', .7); sfx(at(35, 'higher', 1), 'pop', .9); sfx(at(35, 'up'), 'whoosh', 1.)
def boxpic(c, t, x=960, y=760, h=330, i=7):
    pic(c, 'props25', i, x, y, h)
@scene(36, 37, 'cut')
def t36(c, t): c.move(U(t, T(36), T(37)), (960, 560, 1.0), (960, 600, 1.4)); c.tint = GOLD; c.bg('top25', blur=6); trunk(c, 't25climbT', 960, 0, 2300); boxpic(c, t); c.glow(960, 600, 420, (255, 220, 130), .35 + .1 * math.sin(t * 3)); [c.text(s, x, y, 100, at(36, w) - .1, None, col=col) for s, w, x, y, col in (('RUSTY', 'rusty', 380, 260, WHT), ('10 YEARS OLD', 'ten', 1530, 260, YEL), ('LOCKED', 'lock', 380, 420, WHT))]
sfx(at(36, "there's"), 'magic', 1.); words_sfx(36, ['rusty', 'ten', 'lock'])
@scene(37, 38, 'cut')
def t37(c, t): a = at(37, 'he', 1) - .1; b = at(37, 'and') - .1; c.move(U(t, T(37), T(38)), (960, 560, 1.05), (960, 540, 1.3)); c.tint = (.92, .9, .98); climb(c, 'd25climbT', T(37), 960, 1010, 880, cyc=1.7, v=110, bg='tree25', tint=(.86, .84, .95), seq=(0, 1)); sweat(c, 1040, 360, 100, 5); c.text('ALREADY SICK', 420, 240, 90, at(37, 'sick') - .2, b); c.text('AND STILL...', 1500, 240, 96, b, None, col=YEL)
every(T(37) + .3, T(38), .85, 'knock', .4); every(T(37), T(38), 1.1, 'heart', .7)
@scene(38, 39, 'cut')
def t38(c, t):
    a, b = at(38, "there's") - .1, at(38, 'and') - .1; c.tint = GOLD
    if t < a: c.move(U(t, T(38), a), (960, 600, 1.3), (960, 640, 1.6)); c.bg('top25', blur=6); trunk(c, 't25climbT', 960, 0, 2300); boxpic(c, t); key(c, lerp(1300, 1060, out3(U(t, T(38), T(38) + .4))), 780, 170, -90 + 70 * U(t, at(38, 'turns') - .1, at(38, 'turns') + .3))
    else: c.move(U(t, a, T(39)), (960, 560, 1.1), (960, 540, 1.3)); c.bg('top25'); c.spr('t25act', 4, 960, 900, 780, shadow=False, **c.breathe()); c.text('THE LONGEST ONE', 960, 130, 100, b, None, col=YEL)
sfx(at(38, 'turns'), 'click', 1.6); sfx(at(38, 'turns') + .2, 'creak', .8); sfx(at(38, "there's"), 'paper', 1.); sfx(at(38, 'longest') - .2, 'reveal', .8)
_l9 = [T(39), at(39, 'this', 1) - .1, at(39, 'you', 1) - .1, at(39, 'rope') - .15, at(39, 'lake') - .15, at(39, 'bar') - .15, at(39, 'and') - .1, T(40)]
@scene(39, 40, 'cut')
def t39(c, t):
    k = [i for i in range(7) if t >= _l9[i]][-1]; q = _l9[k]; c.tint = GOLD
    if k < 2: c.move(U(t, T(39), _l9[2]), (960, 540, 1.0), (1160, 500, 1.35)); c.bg('top25'); c.spr('t25act', 5 if k else 4, 620, 940, 740, shadow=False, **c.breathe()); (c.spr('d25act', 5, 1100, 960, 800, shadow=False, alpha=.55 * U(t, q, q + .8)) if k else None); c.text('LOOK AROUND', 1400, 190, 104, at(39, 'look') - .1, _l9[1], col=YEL); c.text('MY FAVORITE\nPLACE', 1450, 220, 100, at(39, 'favorite') - .1, None, col=YEL)
    elif k == 2: c.move(U(t, q, _l9[3]), (960, 540, 1.0), (960, 540, 1.15)); c.bg('top25', blur=8); c.fr(sheet('props25b').fr[1], 960, 560, .8, rot=10 * math.sin(t * 2)); cv2.line(c.cv, (760, 800), (1190, 330), (64, 52, 255), 26, cv2.LINE_AA) if t > at(39, 'key') - .1 else None
    elif k == 3: c.move(U(t, q, _l9[4]), (960, 580, 1.1), (960, 560, 1.2)); c.bg('garden25'); c.spr('k25rope', ROPE[int((t / .5 % 1) * 6)], 960, G, 680)
    elif k == 4: c.pan = 700 * (t - q); c.cyc = .55; c.cam(960, 600, 1.05); c.bg('sidelake'); wk(c, 'k25run', 1080, G, 640); c.walk('sam25run', 660, G, 620)
    elif k == 5: c.move(U(t, q, _l9[6]), (960, 560, 1.1), (960, 540, 1.2)); c.bg('garage25'); bar(c, 960, 210, 840, 4)
    else: c.move(U(t, q, T(40)), (960, 560, 1.0), (1240, 760, 1.6)); c.bg('tree25', tint=(1.1, .95, .8)); c.spr('sam25', 7, 1300, G, 420, **c.breathe()); c.text('SAM', 1300, 560, 90, at(39, 'somebody') - .1, None, col=YEL, world=True)
sfx(at(39, 'this', 1), 'magic', .7); sfx(at(39, 'key') - .05, 'whoosh', .8); [sfx(x, 'pop', .8) for x in _l9[3:7]]
@scene(40, 41, 'cut')
def t40(c, t):
    a, b, d = at(40, 'so') - .1, at(40, 'you') - .1, at(40, 'i', 2) - .1
    if t < a: c.move(U(t, T(40), a), (1000, 540, 1.2), (1000, 520, 1.35)); c.bg('hospital25'); c.tint = BLU; c.spr('d25act', 0, 900, G, 800, **c.breathe(.006, 2))
    elif t < b: c.tint = GOLD; c.cam(960, 560, 1.05); climb(c, 'k25climbT', a, 960, 1040, 980, v=300, tint=(1.12, 1., .8)); c.text('A WAY UP', 420, 230, 120, a + .3, None, col=YEL)
    elif t < d: c.tint = GOLD; c.cam(960, 560, 1.05); climb(c, 't25climbT', b, 960, 1010, 860, cyc=.85, v=420, bg='top25', blur=6); c.text('ALL YOU', 420, 230, 130, at(40, 'all') - .1, None, col=GRN)
    else: c.tint = GOLD; c.move(U(t, d, T(41)), (960, 580, 1.05), (900, 560, 1.2)); c.bg('garden25', tint=(1.12, 1., .8)); c.glow(960, 500, 620, (255, 230, 160), .35); c.spr('d25act', 6, 900, G, 860); c.text('ONLY THE LADDER', 1440, 210, 84, at(40, 'ladder') - .4, None, col=YEL)
csfx(at(40, 'so'), at(40, 'i', 2)); sfx(at(40, 'ladder') - .3, 'reveal', .7)
@scene(41, 42, 'cut')
def t41(c, t):
    q = at(41, 'sam') - .1; b = at(41, "he's") - .1; k = U(t, T(41), q)
    if t < q: c.move(U(t, T(41), q), (960, 560, 1.1), (960, 520, 1.0)); c.bg('top25', tint=(1 - .25 * k, 1 - .4 * k, 1 - .15 * k)); c.tint = (1.02 - .2 * k, .9 - .2 * k, .8 + .05 * k); c.spr('t25act', 5, 760, 940, 740, shadow=False, **c.breathe(.006, 2)); c.spr('d25act', 5, 1210, 960, 800, shadow=False, alpha=.5 * (1 - k))
    else: c.move(U(t, q, T(42)), (960, 580, 1.05), (1240, 740, 1.6)); c.bg('tree25', tint=(.62, .56, .86)); c.tint = (.78, .74, .96); c.act('sam25', [(q, 7), (b, 4)], 1280, G, 440); c.text('Z z z', 1420, 640, 70, b + .3, None, world=True)
sfx(at(41, 'sam'), 'pop', .6); sfx(at(41, 'good') - .2, 'reveal', .5)
# ================= YEARS LATER =================
card(T(42), 'YEARS LATER', 'SAME TABLE', 1.8)
@scene(42, 43, 'whip')
def y42(c, t): q = at(42, 'and') - .1; c.move(U(t, T(42), T(43)), (960, 580, 1.05), (1000, 620, 1.4)); c.bg('kitchennight'); c.tint = AMB; c.spr('a25act', 4, 1000, G, 560, **c.breathe()); c.text('ALMOST 8', 1420, 240, 110, at(42, 'eight') - .2, None, col=YEL)
sfx(at(42, 'girl'), 'reveal', .7)
@scene(43, 44, 'cut')
def y43(c, t): q = at(43, 'just') - .1; c.move(U(t, T(43), T(44)), (960, 600, 1.1), (960, 580, 1.4)); c.bg('kitchennight'); c.tint = AMB; c.spr('a25act', 0, 940, G, 760, **c.breathe(.006, 2)); c.text('HEALTHY.', 1440, 230, 100, at(43, 'healthy') - .1, q, col=GRN); c.text('JUST A\nGOOD IDEA', 1450, 230, 96, q, None, col=YEL)
every(T(43) + .5, T(44), 1.1, 'scribble', .5); sfx(at(43, 'healthy'), 'pop', .7)
L44 = [(44, 'hey', 0, 'Hey, champ!'), (44, "you'll", 0, "You'll want to"), (44, 'throw', 0, 'throw it out'), (44, 'window', 0, 'of the window.')]
@scene(44, 45, 'cut')
def y44(c, t):
    q = at(44, 'hey') - .15; c.move(U(t, T(44), T(45)), (960, 600, 1.05), (1040, 600, 1.2)); c.bg('kitchennight'); c.tint = AMB; c.act('a25act', [(T(44), 1), (at(44, 'and') - .1, 0)], 960 if t < q else 1430, G, 760); letter(c, L44, q, big=112, h=620) if t > q else None
lsfx(L44); sfx(at(44, 'rope'), 'pop', .7)
_cc = at(45, 'come') - .15
@scene(45, 46, 'cut')
def y45(c, t):
    q = at(45, 'you', 1) - .1
    if t < _cc: c.move(U(t, T(45), _cc), (960, 620, 1.1), (960, 660, 1.4)); c.bg('kitchenday'); c.tint = AMB; c.spr('a25act', 3 if t < q + 1.1 else 6, 760, G, 700); c.spr('a25act', 4 if t < q + 1.1 else 5, 1180, G, 580); c.text('IN PERSON', 1420, 220, 104, at(45, 'yourself') - .1, None, col=YEL)
    else: e = E_(45); f = 7 if int((t - _cc) / .2) % 2 else 9; c.move(U(t, _cc, T(46)), (960, 600, 1.1), (960, 580, 1.25)); c.bg('garden25'); c.tint = LAWN; c.spr('a25act', 10, 700, G, 640, **c.breathe()); c.spr('a25act', 7, 1200, G - 10 - 40 * abs(math.sin((t - _cc) * 8)), 640); say(c, "COME ON. I'LL COUNT.", 760, 170, _cc, None, size=84)
sfx(at(45, 'yourself'), 'reveal', .8); every(_cc + .3, T(46), .39, 'step', .5)
# ================= HONEST =================
@scene(46, 47, 'whip')
def z46(c, t):
    a, b = at(46, 'this') - .1, at(46, 'but') - .1; c.move(U(t, T(46), T(47)), (960, 560, 1.1), (900, 540, 1.3)); c.bg('garden25'); c.tint = LAWN; c.act('t25act', [(T(46), 3), (a, 2)], 700, G, 800); [c.text(s, 1390, 270, z, q, e, col=col) for s, z, q, e, col in (('HONEST\nPART', 140, at(46, 'honest') - .05, a, YEL), ('MADE UP', 130, a, b, WHT), ('THE PLAN\nIS REAL', 130, b, None, GRN))]
sfx(at(46, 'honest'), 'pop', .9); words_sfx(46, ['this', 'but'])
_w7 = [('jump', 'JUMP'), ('climb', 'CLIMB'), ('run', 'RUN'), ('push', 'PUSH'), ('pull', 'PULL'), ('carry', 'CARRY')]; _q7 = [at(47, w) - .1 for w, _ in _w7] + [at(47, 'kids') - .1]
@scene(47, 48, 'cut', walk=(.55, 700))
def z47(c, t):
    k = max([i for i in range(7) if t >= _q7[i]] or [0]); q = _q7[k]; c.tint = LAWN
    if k == 2: c.cam(960, 600, 1.06); c.bg('sidelake'); wk(c, 'k25run', 1130, G, 640); c.walk('sam25run', 700, G, 620)
    elif k == 1: c.pan = 0; c.cam(960, 560, 1.05); climb(c, 'k25climbT', q, 960, 1040, 980)
    elif k == 4: c.pan = 0; c.cam(960, 550, 1.1); c.bg('garage25'); c.tint = AMB; bar(c, 960, 210, 840, PU[int(((t - q) / .9 % 1) * 10)])
    else:
        c.pan = 0; c.move(U(t, q, _q7[k + 1] if k < 6 else T(48)), (960, 600, 1.1), (960, 580, 1.2)); c.bg('garden25')
        if k == 0: c.spr('k25rope', ROPE[int((t / .5 % 1) * 6)], 960, G, 680)
        elif k == 3: c.spr('k25push', PK[int(((t - q) / .9 % 1) * 10)], 960, G, 360, sh_w=760)
        elif k == 5: c.spr('t15act', 4, 960, G, 780)
        else: c.spr('k25act', 5, 620, G, 640); c.spr('sam25', 6, 960, G, 620); c.text('1 HOUR A DAY', 1420, 220, 100, at(47, 'hour') - .1, None, col=YEL); c.text('+ FUN', 1420, 350, 120, at(47, 'fun') - .1, None, col=GRN)
    if k < 6: c.text(_w7[k][1], 420, 230, 150, q, None, col=GRN, anim='slam')
[sfx(x, 'pop', .9) for x in _q7]; sfx(at(47, 'hour'), 'pop', .8); sfx(at(47, 'fun'), 'reveal', .6)
@scene(48, 49, 'cut')
def z48(c, t):
    q = at(48, 'it') - .1; c.move(U(t, T(48), T(49)), (960, 600, 1.08), (960, 580, 1.2)); c.bg('garden25'); c.tint = LAWN; c.spr('k25push', PK[int(((t - T(48)) / 1.3 % 1) * 10)], 560, G, 330, sh_w=700); [c.text(s, 1400, 210 + i * 130, 84, a, None, col=col) for i, (s, a, col) in enumerate((('SAFE FOR KIDS', at(48, 'safe') - .1, GRN), ('+ A TEACHER', at(48, 'somebody') - .1, YEL), ('+ LIGHT WEIGHTS', at(48, 'light') - .3, YEL), ('KEEPS GROWING', q, GRN)))]
words_sfx(48, ['safe', 'somebody', 'light', 'it'])
@scene(49, 50, 'cut')
def z49(c, t): q = at(49, 'just') - .1; c.move(U(t, T(49), T(50)), (960, 560, 1.1), (960, 640, 1.35)); c.bg('garden25'); c.tint = LAWN; c.spr('a25act', 6 if t > q else 8, 960, G, 720 if t > q else 640, sy=1 + (.02 * math.sin(t * 30) if t > q else 0)); c.text('OOOF.', 1330, 330, 130, at(49, 'noises') - .3, None, col=YEL, rot=-6); c.text('CRACK.', 560, 420, 100, at(49, 'noises') - .05, None, rot=5)
sfx(at(49, 'noises') - .2, 'creak', 1.); sfx(at(49, 'noises'), 'snap', .9)
@scene(50, 51, 'cut')
def z50(c, t):
    a, b, d = at(50, 'move') - .1, at(50, 'and', 2) - .1 if False else at(50, 'talk') - .2, at(50, 'both') - .1; c.move(U(t, T(50), T(51)), (960, 580, 1.05), (960, 560, 1.2)); c.bg('top25'); c.tint = GOLD; c.spr('t25act', 5, 640, 940, 740, shadow=False, **c.breathe(.006, 2)); (c.spr('sam25', 7, 1060, 900, 470, shadow=False) if t > b else None); c.text('MOVE A LITTLE', 1430, 200, 84, a, None, col=GRN); c.text('TALK TO SOMEONE', 1430, 320, 78, b, None, col=YEL); c.text('BOTH.', 1430, 460, 120, d, None)
words_sfx(50, ['move', 'talk', 'both'])
@scene(51, 52, 'cut')
def z51(c, t): c.move(U(t, T(51), T(52)), (960, 580, 1.05), (900, 560, 1.2)); c.bg('garden25', tint=(1.12, 1., .8)); c.tint = GOLD; c.glow(900, 500, 620, (255, 230, 160), .35); c.spr('d25act', 6, 900, G, 860)
sfx(at(51, 'carried'), 'reveal', .7)
@scene(52, 53, 'whip')
def z52(c, t):
    a, b = at(52, 'write') - .1, at(52, 'and') - .1; c.move(U(t, T(52), DUR), (960, 600, 1.05), (960, 580, 1.14)); c.bg('kitchenday'); c.tint = AMB; c.act('a25act', [(T(52), 6), (E_(52) - .4, 10)], 520, G, 700); c.spr('a25act', 5, 860, G, 560, **c.breathe()); c.shadow(1180, 900, 230); gift(c, 1180, 900, 200, 8); c.text('WHAT GOES IN\nTHE BOX?', 1430, 200, 92, at(52, 'what') - .1, a, col=YEL); c.text('WRITE IT BELOW', 1430, 180, 84, a, None, col=YEL); c.text('SUBSCRIBE', 1430, 340, 116, at(52, 'subscribe') - .1, None, box=(225, 30, 40))
sfx(at(52, 'what'), 'pop', .9); sfx(at(52, 'write'), 'scribble', .9); sfx(at(52, 'subscribe'), 'pop', 1.)
MUSIC = [(0, T(2), 112, 'maj', 'warm'), (T(2), T(5), 84, 'am', 'mystery'), (T(5), T(8), 72, 'maj', 'love'), (T(8), T(10), 116, 'maj', 'warm'), (T(10), T(11), 70, 'maj', 'love'), (T(11), T(15), 122, 'maj', 'warm'), (T(15), T(18), 86, 'am', 'sad'), (T(18), T(20), 74, 'maj', 'love'), (T(20), T(21), 126, 'am', 'build'), (T(21), T(23), 124, 'maj', 'up'), (T(23), T(27), 72, 'maj', 'love'),
         (T(27), T(31), 88, 'am', 'mystery'), (T(31), T(33), 134, 'maj', 'up'), (T(33), T(35), 96, 'maj', 'warm'), (T(35), T(36), 132, 'am', 'build'), (T(36), T(39), 80, 'am', 'mystery'), (T(39), T(42), 74, 'maj', 'love'), (T(42), T(45), 78, 'maj', 'love'), (T(45), T(46), 100, 'maj', 'epic'), (T(46), T(50), 122, 'maj', 'up'), (T(50), T(52), 76, 'maj', 'love'), (T(52), DUR - 2.4, 118, 'maj', 'warm')]
if __name__ == '__main__': main()
