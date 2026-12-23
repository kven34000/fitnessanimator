# NeonFit 34 - What If You Were Stuck at the Same Day at the Gym 1,000 Times?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(h34act='mid', h34squat='mid', h34bench='heel', h34b='mid', b34act='mid', b34squat='mid', c34carl='mid', r34rosa='mid', props34='mid', people22='feet', people30='feet')
K.REFH.update(h34act=836, h34squat=830, h34bench=520, h34b=848, b34act=850, b34squat=840, c34carl=796, r34rosa=805)
MORN = (1.03, .99, .93); NT = (.6, .64, .92); EVE = (1.0, .86, .8)
BN = (0, 1, 2, 3, 4, 5, 6, 8)
def gym(c, tint=None, blur=0, dark=0.): c.bg('gym33', tint=tint, blur=blur, dark=dark); c.tint = NOON
def ev(c, blur=0, dark=0.): c.bg('gym33', tint=(1.02, .84, .74), blur=blur, dark=dark); c.tint = EVE
def rm(c, blur=0, dark=0., tint=None): c.bg('room19', blur=blur, dark=dark, tint=tint); c.tint = MORN
def me(c, i, x, h=800, y=G - 10, **k): c.spr('h34act', i, x, y, h, **{**c.breathe(), **k})
def mb(c, i, x, h=800, y=G - 10, **k): c.spr('h34b', i, x, y, h, **{**c.breathe(), **k})
def ben(c, i, x, h=900, y=G - 10, **k): c.spr('b34act', i, x, y, h, sh_w=420, **{**c.breathe(), **k})
def carl(c, i, x, h=820, y=G - 20, **k): c.spr('c34carl', i, x, y, h, **{**c.breathe(), **k})
def rosa(c, i, x, h=760, y=G - 20, **k): c.spr('r34rosa', i, x, y, h, **{**c.breathe(), **k})
def squat(c, n, x, h, t0, d, fr=(0, 1, 2, 3, 4, 5, 6, 7)): c.spr(n, cyc8(c.t, t0, d, fr), x, G - 10, h, sh_w=h * .5)
def bench(c, x, w, t0, d): f = sheet('h34bench').fr[cyc8(c.t, t0, d, BN)]; c.shadow(x + w * .5, G - 10, w); c.fr(f, x, G - 10, w / 540.)
def pr(c, i, x, y, h, **k): pic(c, 'props34', i, x, y, h, **k)
def cal(c, big='MON', num='4', x=960, y=900, h=720, col=(40, 40, 60)):
    f = sheet('props34').fr[1]; c.fr(f, x, y, h / f.h); X, Y = c.P(x, y - h * .42); cv2.rectangle(c.cv, tuple(int(v) for v in c.P(x - h * .38, y - h * .72)), tuple(int(v) for v in c.P(x + h * .38, y - h * .07)), (226, 240, 246), -1); c.fr(text_fr(big, int(110 * c.z), (200, 50, 60), 0, F_TITLE, None), X, c.P(0, y - h * .6)[1], 1, world=False); c.fr(text_fr(num, int(250 * c.z), col, 0, F_TITLE, None), X, c.P(0, y - h * .3)[1], 1, world=False)
def alarm(c, x, y, h=300): pr(c, 0, x + 6 * math.sin(c.t * 70), y, h, rot=7 * math.sin(c.t * 60)); [cv2.ellipse(c.cv, tuple(int(v) for v in c.P(x, y - h * .5)), (int((h * .7 + 40 * k) * c.z), int((h * .7 + 40 * k) * c.z)), 0, a, a + 50, (90, 220, 255), 7, cv2.LINE_AA) for k in range(2) for a in (-25, 155)]
def radio(c, x, y, h=330): pr(c, 3, x, y, h, sy=1 + .03 * math.sin(c.t * 12)); [note(c, *c.P(x + 130 + 60 * k + 20 * math.sin(c.t * 3 + k), y - h - 20 - 50 * k + 20 * math.sin(c.t * 4 + 2 * k)), 24 * c.z, k) for k in range(3)]
def note(c, x, y, s, k):
    col = [(90, 230, 255), (140, 255, 120), (255, 190, 90)][k % 3]; x, y, s = int(x), int(y), int(max(6, s))
    for C_, e in (((20, 14, 16), 5), (col, 0)): cv2.line(c.cv, (x + s, y), (x + s, y - 3 * s), C_, max(2, s // 4) + e, cv2.LINE_AA); cv2.line(c.cv, (x + s, y - 3 * s), (x + 2 * s, y - 2 * s), C_, max(2, s // 3) + e, cv2.LINE_AA); cv2.ellipse(c.cv, (x, y), (s + e // 2, int(s * .72) + e // 2), -20, 0, 360, C_, -1, cv2.LINE_AA)
def glitch(c, t0, d=.35):   # the day starts again: the picture tears for a moment
    k = (c.t - t0) / d
    if not 0 <= k < 1: return
    r = random.Random(int(c.t * 30)); im = c.cv.copy()
    for _ in range(int(14 * (1 - k)) + 2): y = r.randint(0, H - 60); h = r.randint(14, 90); c.cv[y:y + h] = np.roll(im[y:y + h], r.randint(-220, 220), axis=1)
    c.cv[:, :, 2] = np.roll(c.cv[:, :, 2], int(26 * (1 - k)), axis=1); c.flash(t0, d, a=.5)
# ---------- LOOP DAY ----------
YK = [(T(5), 1), (T(10), 2), (T(13), 30), (T(15), 41), (T(19), 50), (T(20), 101), (at(20, 'but'), 150), (T(21), 200), (T(23), 400), (T(25), 600), (T(26), 640), (T(30), 641), (T(31), 700), (T(35), 701), (T(36), 999)]
HON = [(T(6), T(9)), (T(10) + .4, T(12)), (T(13) + 1.8, T(18)), (T(19), T(22)), (T(23) + 1.8, T(25)), (T(25) + 1.8, T(29)), (T(30), T(31)), (T(31) + 1.8, T(33)), (T(35), T(36)), (T(36) + 1.8, T(39))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    k = max(i for i, y in enumerate(YK) if t >= y[0]); q, n = YK[k]; n = int(lerp(701, 998, U(t, T(35), T(36)))) if n == 701 else int(lerp(51 - 50, 50, U(t, T(19), T(20)))) + 50 if n == 50 else n; x = 1920 - 560; box(c, x, 36, 520, 150); label(c, f'DAY {n}', x + 262, 84, 66, YEL); label(c, 'MONDAY, MARCH 4', x + 262, 146, 44, WHT)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    q = at(0, 'again') - .1; b = at(0, 'a') - .1; b = at(0, 'thousand') - .3; k = int(max(0, t - q) / .3); c.move(U(t, 0, T(1)), (1250, 640, 1.4), (1250, 600, 1.55)); rm(c); me(c, 2, 1250, 640); alarm(c, 1560, 760, 220); c.text('SAME DAY.' if t < q else f'DAY {min(1000, 1 + int(999 * U(t, b, b + .8)))}' if t > b else 'AGAIN.', 480, 260, 140, .3 if t < q else b if t > b else q, None, col=YEL)
    [glitch(c, x) for x in (q, at(0, 'again', 1) - .1, b)]
sfx(.1, 'alarm', .7); sfx(at(0, 'again') - .1, 'alarm', .7); sfx(at(0, 'again', 1) - .1, 'alarm', .7); every(at(0, 'thousand') - .3, at(0, 'thousand') + .5, .07, 'click', .5); sfx(at(0, 'thousand'), 'boom', .9)
_1 = [T(1), at(1, 'same', 1) - .1, at(1, 'same', 2) - .1]; _pl = at(1, 'foot') - .15
@scene(1, 2, 'cut')
def h1(c, t):
    k = max(i for i in range(3) if t >= _1[i]); c.move(U(t, _1[k], (_1 + [T(2)])[k + 1]), (960, 580, 1.1), (960, 580, 1.25)); gym(c, blur=4 if k < 2 else 0)
    if k == 0: radio(c, 960, 860, 520)
    elif k == 1: pr(c, 4, 960, 880, 620)
    else: carl(c, 0 if t < at(1, 'drops') - .1 else 1 if t < _pl + .25 else 2, 960); c.shake(_pl, 14, .3)
sfx(_1[0], 'pop', .7); sfx(_1[1], 'pop', .7); sfx(_pl, 'clank', 1.3); sfx(_pl + .02, 'thud', 1.)
@scene(2, 3, 'cut')
def h2(c, t): q = at(2, 'your') - .1; b = at(2, 'zero') - .4; c.move(U(t, T(2), T(3)), (1250, 640, 1.3), (1250, 560, 1.6)); rm(c); (me(c, 2, 1250, 640) if t < q else me(c, 4, 1250, 800)); c.text('MUSCLES: GONE', 480, 240, 92, q, b, col=YEL); c.text('0', 480, 300, 300, b, None, col=YEL, anim='slam'); glitch(c, T(2) + .02)
sfx(T(2) + .05, 'alarm', .7); sfx(at(2, 'gone'), 'low', .8); sfx(at(2, 'zero'), 'thud', 1.)
@scene(3, 4, 'cut')
def h3(c, t): q = [at(3, 'stronger') - .1, at(3, 'bigger') - .1, at(3, 'better') - .2]; c.move(U(t, T(3), T(4)), (960, 580, 1.08), (960, 560, 1.25)); gym(c); squat(c, 'h34squat', 620, 800, T(3), 1.3); [c.text(s, 1400, 250 + 140 * i, 110 if i < 2 else 140, q[i], None, col=(WHT, WHT, GRN)[i]) for i, s in enumerate(('STRONGER', 'BIGGER', 'BETTER'))]; [cv2.line(c.cv, (1110, 260 + 140 * i), (int(1110 + 590 * U(t, q[i] + .3, q[i] + .5)), 240 + 140 * i), (60, 50, 235), 20, cv2.LINE_AA) for i in (0, 1) if t > q[i] + .3]
sfx(at(3, 'stronger') + .25, 'whoosh', .6); sfx(at(3, 'bigger') + .25, 'whoosh', .6); sfx(at(3, 'better'), 'ding', .9)
@scene(4, 5, 'cut')
def h4(c, t): q = at(4, 'the') - .1; c.move(U(t, T(4), T(5)), (960, 600, 1.05), (1300, 620, 1.7)); ev(c, dark=.15); ben(c, 0, 1400, 800); me(c, 4, 460, 780) if t < q else None; c.text('DAY 1,000', 480, 200, 130, at(4, 'day') - .1, q, col=YEL)
sfx(T(4), 'mystery', .9)
# ================= DAY 1 =================
card(T(5), 'DAY 1', 'MONDAY, MARCH 4', 1.8)
@scene(5, 6, 'whip')
def a5(c, t): q = at(5, "you're") - .1; c.move(U(t, T(5), T(6)) if t < q else U(t, q, T(6)), (960, 580, 1.1) if t < q else (960, 800, 1.7), (960, 560, 1.3) if t < q else (960, 830, 1.9)); gym(c); mb(c, 0, 960); (c.glow(960, 960, 160, (255, 255, 230), .4), None) if t > q else None; c.text('NEW SHOES', 440, 260, 110, q + .1, None, col=YEL)
sfx(at(5, "you're"), 'reveal', .7); sfx(at(5, 'first'), 'pop', .5)
_6 = at(6, 'drops') + .35
@scene(6, 7, 'cut')
def a6(c, t):
    q = at(6, 'a', 1) - .1
    if t < q: c.move(U(t, T(6), q), (960, 580, 1.1), (960, 580, 1.25)); gym(c, blur=4); radio(c, 960, 860, 520); c.text('SUMMER SONG', 960, 210, 100, at(6, 'song') - .1, None, col=YEL)
    else: c.move(U(t, q, T(7)), (960, 580, 1.1), (960, 640, 1.3)); gym(c); c.shake(_6, 14, .3); carl(c, 0 if t < _6 - .2 else 1 if t < _6 + .35 else 2, 960)
sfx(_6, 'clank', 1.3); sfx(_6 + .02, 'thud', 1.); sfx(at(6, 'song'), 'pop', .6)
@scene(7, 8, 'cut')
def a7(c, t): a, b = at(7, 'for') - .1, at(7, 'somebody') - .1; c.move(U(t, T(7), T(8)), (960, 580, 1.1), (960, 560, 1.3)); gym(c); me(c, 0, 900, 820); c.text('BACKWARDS', 440, 220, 104, at(7, 'backwards') - .1, a, col=YEL); c.text('10 MIN', 440, 220, 130, a, b, col=YEL); (c.spr('people22', 5, 1560, G - 20, 800, flip=True), cv2.circle(c.cv, (240, 210), 22, (50, 50, 235), -1, cv2.LINE_AA) if int(t * 3) % 2 else None, c.text('REC', 370, 210, 80, None, None, col=WHT), [cv2.line(c.cv, p, q_, (255, 255, 255), 8) for p, q_ in (((120, 120), (240, 120)), ((120, 120), (120, 220)), ((1800, 860), (1680, 860)), ((1800, 860), (1800, 760)))]) if t > b else None
sfx(at(7, 'backwards'), 'pop', .9); sfx(at(7, 'films'), 'click', 1.2); sfx(at(7, 'for'), 'clock', .7)
_8 = at(8, 'it') - .1
@scene(8, 9, 'cut')
def a8(c, t): c.shake(_8, 18, .4); c.move(U(t, T(8), T(9)), (960, 600, 1.1), (960, 640, 1.35)); gym(c); me(c, 5 if t < _8 else 1, 960, 820); c.text('0 PLATES', 440, 220, 110, at(8, 'just') - .1, _8, col=YEL); c.text('CRUSHED.', 440, 220, 130, _8, None, col=WHT, anim='slam')
sfx(_8, 'drop', 1.); sfx(_8, 'clank', .9); sfx(at(8, 'empty'), 'pop', .7)
@scene(9, 10, 'cut')
def a9(c, t): c.move(U(t, T(9), T(10)), (960, 560, 1.1), (960, 560, 1.25)); c.bg('street_pm'); c.tint = EVE; mb(c, 3, 960, 760 - 60 * U(t, T(9), T(10))); c.text('"TOMORROW: BETTER"', 960, 160, 92, at(9, 'tomorrow') - .1, None, col=GRN)
steps(T(9), T(10), .5); sfx(at(9, 'tomorrow'), 'pop', .6)
# ================= LOOP =================
_10 = [T(10), at(10, 'the', 1) - .1, at(10, 'your') - .1]
@scene(10, 11, 'cut')
def b10(c, t):
    k = max(i for i in range(3) if t >= _10[i])
    if k == 0: c.move(U(t, T(10), _10[1]), (1250, 640, 1.4), (1250, 620, 1.5)); rm(c); me(c, 2, 1250, 640); alarm(c, 1560, 760, 220)
    elif k == 1: c.cam(960, 580, 1.15); rm(c, 5); radio(c, 960, 860, 520)
    else: c.move(U(t, _10[2], T(11)), (960, 600, 1.1), (960, 600, 1.25)); rm(c, 5); pr(c, 5, 960, 820, 480); c.radial(960, 600, .25); c.text('NEW. AGAIN?', 960, 190, 110, _10[2] + .2, None, col=YEL)
    glitch(c, T(10) + .02)
sfx(T(10) + .05, 'alarm', .9); sfx(T(10) + .6, 'alarm', .8); sfx(_10[1], 'pop', .7); sfx(_10[2], 'mystery', .8)
_11 = at(11, 'drops') + .3
@scene(11, 12, 'cut')
def b11(c, t): c.move(U(t, T(11), T(12)), (960, 580, 1.15), (960, 640, 1.35)); gym(c); c.shake(_11, 14, .3); carl(c, 0 if t < _11 - .2 else 1 if t < _11 + .35 else 2, 960); mb(c, 6, 330, 780); c.text('AGAIN?!', 1480, 330, 130, _11 + .2, None, col=YEL)
sfx(_11, 'clank', 1.3); sfx(_11 + .02, 'thud', 1.)
@scene(12, 13, 'cut')
def b12(c, t): c.move(U(t, T(12), T(13)), (960, 540, 1.05), (960, 540, 1.3)); rm(c, 6, .1); cal(c); c.shake(at(12, 'fourth') - .1, 10, .3)
sfx(at(12, 'monday'), 'low', .8); sfx(at(12, 'fourth'), 'boom', .9)
card(T(13), 'DAY 30', 'STILL MONDAY', 1.7)
_13 = at(13, 'at') - .1
@scene(13, 14, 'whip')
def b13(c, t):
    if t < _13: c.cam(960, 600, 1.1); gym(c); k = int((t - T(13)) / .6) % 3; mb(c, 4 if k == 0 else 7 if k == 1 else 4, 960 if k != 1 else 860, 800)
    else: c.move(U(t, _13, T(14)), (1250, 640, 1.4), (1250, 600, 1.55)); rm(c); me(c, 2, 1250, 640); pr(c, 5, 1640, G - 30, 120); c.text('6:00 AM', 480, 230, 130, at(13, 'six') - .1, None, col=YEL)
    glitch(c, _13)
sfx(_13, 'alarm', .9); sfx(at(13, 'tried'), 'clank', .7); sfx(at(13, 'shoes'), 'pop', .5)
@scene(14, 15, 'cut')
def b14(c, t): q = at(14, "i'll") - .1; c.move(U(t, T(14), T(15)), (960, 520, 1.25), (960, 480, 1.5)); rm(c, 1); mb(c, 1 if t < q else 5, 960, 830); c.text('FOREVER?', 440, 330, 110, at(14, 'forever') - .1, q, col=YEL); c.text('HUGE.', 440, 330, 150, q, None, col=GRN, anim='slam')
sfx(at(14, 'forever'), 'pop', .7); sfx(at(14, "i'll"), 'slam', .9)
_15 = at(15, 'and') - .1
@scene(15, 16, 'cut')
def b15(c, t):
    q = at(15, 'you', 1) - .1
    if t < q: k = int((t - T(15)) / .7) % 2; c.cam(960, 600, 1.15); gym(c); (squat(c, 'h34squat', 960, 800, T(15), .7) if k == 0 else bench(c, 620, 860, T(15), .7)); c.text(f'{min(8, 1 + int(8 * U(t, T(15), q)))} HOURS', 440, 220, 130, None, None, col=YEL)
    elif t < _15: c.cam(960, 560, 1.2); c.bg('room26', dark=.35, blur=2); c.tint = NT; me(c, 7, 960, 900)
    else: b = at(15, 'your') - .1; c.move(U(t, _15, T(16)), (960, 520, 1.2), (960, 440, 1.6)); rm(c, 1); me(c, 4, 960, 830); c.text('NOODLES', 1440, 330, 130, b, None, col=YEL)
    glitch(c, _15)
every(T(15) + .35, at(15, 'you', 1), .7, 'thud', .5); sfx(_15, 'alarm', .9); sfx(at(15, 'noodles'), 'low', .8)
@scene(16, 17, 'cut')
def b16(c, t): q = at(16, 'except') - .1; c.move(U(t, T(16), T(17)), (960, 480, 1.5), (960, 400, 1.9)); rm(c, 2, .1); me(c, 4 if t < q else 3, 960, 830); c.glow(960, 260, 200, (120, 220, 255), .7 * U(t, q, q + .3) * (1 + .2 * math.sin(t * 8)))
sfx(at(16, 'except'), 'reveal', .9)
@scene(17, 18, 'cut')
def b17(c, t): a, b = at(17, 'your') - .1, at(17, 'but') - .1; c.move(U(t, T(17), T(18)), (960, 600, 1.1), (960, 560, 1.3)); gym(c); mb(c, 6, 620, 800) if t < at(17, 'the', 1) - .1 else squat(c, 'h34squat', 620, 800, T(17), 1.4); c.glow(620, 300, 170, (120, 220, 255), .5 + .15 * math.sin(t * 8)); c.text('MUSCLES: FORGOT', 1370, 330, 84, a, None, col=WHT); c.text('YOU: DID NOT', 1370, 470, 100, b, None, col=GRN)
sfx(at(17, 'right'), 'ding', .8); sfx(at(17, 'your'), 'pop', .6); sfx(at(17, 'but'), 'reveal', .8)
card(T(18), 'LEARN', 'ONE THING AT A TIME', 1.7)
@scene(18, 19, 'whip')
def d18(c, t): c.move(U(t, T(18), T(19)), (960, 560, 1.15), (960, 500, 1.35)); gym(c); mb(c, 5, 960, 820)
sfx(at(18, 'learn'), 'reveal', .6)
_19 = [at(19, 'where') - .1, at(19, 'where', 1) - .1, at(19, 'how') - .1, at(19, 'the', 2) - .1]
@scene(19, 20, 'cut')
def d19(c, t):
    b = at(19, 'she') - .1; c.move(U(t, T(19), T(20)), (960, 600, 1.05), (960, 590, 1.18)); gym(c); k = max([i for i in range(4) if t >= _19[i]], default=-1)
    if k < 3: squat(c, 'h34squat', 620, 800, T(19), 1.4); rosa(c, 4 if k == 1 else 7 if k == 2 else 2, 1180, flip=True) if k >= 0 else None; (c.glow(620, G - 20, 200, (90, 255, 130), .6) if k == 0 else c.glow(620, 780, 200, (90, 255, 130), .5) if k == 1 else c.glow(620, 520, 200, (120, 220, 255), .5 + .3 * math.sin(t * 3)) if k == 2 else None); [c.text(s, 1530, 330 + 130 * i, 92, q, None, col=(YEL, WHT, GRN)[i]) for i, (s, q) in enumerate(zip(('FEET', 'KNEES', 'BREATH'), _19))]
    else: squat(c, 'h34squat', 560, 800, _19[3], 1.6); rosa(c, 1 if t < b - 1 else 3, 1160, flip=True); say(c, 'WOW. A NATURAL!', 880, 100, b, None, size=62, col=(150, 60, 170))
[sfx(q, 'pop', .8) for q in _19[:3]]; every(T(19) + .7, _19[2], 1.4, 'thud', .4); sfx(at(19, 'natural'), 'reveal', .8)
_20 = [at(20, 'and') - .1, at(20, 'your') - .1, at(20, 'but') - .1]
@scene(20, 21, 'cut')
def d20(c, t):
    c.move(U(t, T(20), T(21)), (960, 600, 1.08), (960, 600, 1.2)); gym(c, (.82, .82, .92) if t > _20[2] else None)
    (bench(c, 560, 900, T(20), 1.2) if t < _20[1] else me(c, 4, 960, 820) if t < _20[2] else me(c, 1, 960, 820)); c.text('SAME NOODLES', 440, 220, 100, at(20, 'same', 1) - .1, _20[2], col=YEL); c.text('DAY 1', 440, 220, 130, _20[2], None, col=WHT)
every(T(20) + .6, _20[1], 1.2, 'clank', .5); sfx(_20[0], 'reveal', .5); sfx(_20[2], 'thud', .9)
@scene(21, 22, 'cut')
def d21(c, t): q = at(21, 'and') - .1; c.move(U(t, T(21), T(22)), (960, 620, 1.1), (960, 640, 1.3)); gym(c); bench(c, 520, 980, T(21) if t < q else q, 1.1 if t < q else .9) if t > q else c.fr(sheet('h34bench').fr[0], 520, G - 10, 980 / 540); c.text('+40 LB', 470, 200, 150, at(21, 'forty') - .1, None, col=YEL, anim='slam'); c.text('UP!', 1450, 330, 170, q + .1, None, col=GRN)
sfx(at(21, 'forty'), 'slam', .9); sfx(at(21, 'lift'), 'clank', .9); sfx(at(21, 'lift'), 'reveal', .8)
def nerve(c, x, y, k, t):   # a net of small lamps: muscle fibres that switch on
    r = random.Random(2); P = [(x + r.uniform(-420, 420), y + r.uniform(-230, 230)) for _ in range(46)]; n = int(len(P) * k); [cv2.line(c.cv, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), (140, 110, 80), 3, cv2.LINE_AA) for i, a in enumerate(P) for b in P[i + 1:] if math.dist(a, b) < 130]
    for i, (a, b) in enumerate(P): on = i < n; cv2.circle(c.cv, (int(a), int(b)), 17, (20, 14, 16), -1, cv2.LINE_AA); cv2.circle(c.cv, (int(a), int(b)), 13, (90, 235, 255) if on else (90, 80, 78), -1, cv2.LINE_AA); (c.glow(a, b, 46, (255, 235, 120), .4, world=False) if on else None)
@scene(22, 23, 'cut')
def d22(c, t): q = at(22, 'you') - .1; c.move(U(t, T(22), T(23)), (960, 540, 1.1), (960, 540, 1.18)); gym(c, blur=6, dark=.3); box(c, 480, 270, 960, 570, .7); nerve(c, 960, 550, .25 + .75 * U(t, q + .3, T(23) - .6), t); c.text('SAME MUSCLE', 960, 180, 100, T(22) + .1, q, col=WHT); c.text('ALL SWITCHED ON', 960, 180, 100, q, None, col=GRN)
every(at(22, 'you') + .3, T(23) - .6, .16, 'tick', .7); sfx(at(22, 'same'), 'magic', .8)
# ================= DAY 400 =================
card(T(23), 'DAY 400', 'YOU KNOW EVERYBODY', 1.7)
_c = at(23, 'catch') - .05
@scene(23, 24, 'whip')
def e23(c, t):
    b = at(23, 'carl', 1) - .1; c.move(U(t, T(23), T(24)), (960, 580, 1.05), (960, 560, 1.25)); gym(c); carl(c, 0 if t < _c - .1 else 3, 1220, flip=True); mb(c, 1, 620, 800) if t < _c - .1 else me(c, 5, 760, 820); (pr(c, 2, 960, lerp(560, 640, U(t, _c - .1, _c)), 150, rot=60 * U(t, _c - .1, _c)) if t > _c - .1 else None); c.text('CARL', 1600, 420, 100, at(23, 'carl') - .1, _c, col=YEL); c.text('A WIZARD?!', 1330, 330, 90, b, None, col=YEL); c.radial(960, 560, .3) if _c < t < _c + .6 else None
sfx(at(23, 'carl'), 'pop', .8); sfx(_c, 'snap', 1.2); sfx(at(23, 'wizard'), 'magic', .9)
@scene(24, 25, 'cut')
def e24(c, t): q = at(24, 'and', 1) - .1; b = at(24, "you've") - .1; c.move(U(t, T(24), T(25)), (960, 580, 1.05), (960, 600, 1.3)); gym(c, (.72, .74, .9) if t > q else None); c.tint = (.8, .82, .96) if t > q else NOON; [(c.spr('people30', n, x, G - 40, 740)) for n, x in ((1, 200), (4, 470), (5, 1400), (7, 1700))] if t > b else None; me(c, 6, 960, 640); say(c, 'HI! FIRST DAY?', 900, 200, q + .3, None, size=66)
sfx(T(24), 'low', .8); sfx(at(24, 'hundred'), 'pop', .6); sfx(at(24, 'first'), 'sad', .3) if False else None
card(T(25), 'DAY 600', 'THE CEILING', 1.6)
@scene(25, 26, 'whip')
def e25(c, t): c.move(U(t, T(25), T(26)), (960, 560, 1.15), (960, 460, 1.6)); c.bg('room26', dark=.4, blur=2); c.tint = NT; me(c, 7, 960, 900); c.text('CRACKS: 14', 1470, 240, 84, at(25, 'ceiling') - .1, None, col=WHT)
every(T(25), T(26), .6, 'clock', .7)
@scene(26, 27, 'cut')
def e26(c, t): c.move(U(t, T(26), T(27)), (960, 600, 1.05), (900, 640, 1.3)); ev(c); me(c, 6, 760, 640)
sfx(at(26, 'sit'), 'low', .6)
@scene(27, 28, 'cut')
def e27(c, t): a, b = at(27, 'a') - .1, at(27, "he's") - .1; c.move(U(t, T(27), T(28)), (900, 600, 1.05), (1420, 640, 1.9)); ev(c); me(c, 6, 420, 600); ben(c, 0, 1420, 780); c.text('A BIG GUY', 480, 200, 92, a, b, col=YEL)
sfx(T(27) + .2, 'mystery', .8); sfx(at(27, 'bag'), 'pop', .6)
_28 = [T(28), at(28, 'he', 1) - .1, at(28, 'he', 2) - .1, at(28, 'and') - .1]
@scene(28, 29, 'cut')
def e28(c, t): k = max(i for i in range(4) if t >= _28[i]); c.move(U(t, T(28), T(29)), (960, 600, 1.08), (960, 600, 1.2)); ev(c); (ben(c, 4 if k == 0 else 0, 960, 880) if k < 3 else ben(c, 2, lerp(960, 1300, U(t, _28[3], T(29))), 880)); c.text(('5:10 PM', f'{int(20 * U(t, _28[1], _28[2])) if k == 1 else 20} MIN', 'LOOKS AT WEIGHTS', 'GOES HOME')[k], 420, 240, (110, 110, 62, 92)[k], _28[k], None, col=(YEL, YEL, WHT, WHT)[k])
sfx(T(28), 'pop', .7); every(_28[1], _28[2], .2, 'clock', .6); sfx(_28[3], 'low', .8); steps(_28[3], T(29), .5)
@scene(29, 30, 'cut')
def e29(c, t): a, b = at(29, 'six') - .1, at(29, 'and') - .1; c.move(U(t, T(29), T(30)), (960, 580, 1.1), (960, 560, 1.3)); ev(c, blur=2, dark=.1); (ben(c, 0, 1350, 780) if int((t - T(29)) / .25) % 2 or t > a else None); c.text('640', 520, 300, 320, a, b, col=YEL, anim='slam'); c.text('TIMES', 520, 490, 100, a, b); c.text('YOU NEVER\nSAW HIM.', 520, 330, 120, b, None, col=WHT)
sfx(at(29, 'six'), 'boom', .9); sfx(at(29, 'and'), 'low', 1.)
_30 = at(30, 'he') - .1
@scene(30, 31, 'cut')
def e30(c, t): q = at(30, 'and') - .1; b = at(30, 'hi') - .1; c.shake(_30, 10, .3); c.move(U(t, T(30), T(31)), (960, 620, 1.12), (960, 600, 1.25)); ev(c); me(c, 6, 640, 640); (ben(c, 0, 1240, 780) if t < _30 else ben(c, 1, 1240, 820) if t < q else ben(c, 2, 1240 + 420 * U(t, q, T(31)), 880)); say(c, 'HI.', 640, 200, b, _30, size=120, col=(200, 140, 20)); say(c, 'SORRY!', 1240, 330, at(30, 'says') - .05, q, size=90)
sfx(at(30, 'hi'), 'pop', .8); sfx(_30, 'snap', .8); steps(at(30, 'and'), T(31), .25)
card(T(31), 'DAY 700', 'THE TRUTH', 1.6)
@scene(31, 32, 'whip')
def f31(c, t): a, b = at(31, 'i') - .1, at(31, 'on', 1) - .1; b = at(31, 'everybody') - .1; c.move(U(t, T(31), T(32)), (960, 600, 1.12), (900, 580, 1.3)); ev(c); me(c, 6, 640, 660); ben(c, 0, 1260, 790); say(c, 'I SAT ON THAT MACHINE\nBACKWARDS.', 760, 170, a, at(31, 'for') - .1, size=62, col=(200, 140, 20)); say(c, 'FOR 10 MINUTES.', 760, 170, at(31, 'for') - .1, b, size=74, col=(200, 140, 20)); say(c, 'EVERYBODY SAW.', 760, 170, b, None, size=74, col=(200, 140, 20))
sfx(at(31, 'i'), 'pop', .6); sfx(at(31, 'everybody'), 'low', .7)
@scene(32, 33, 'cut')
def f32(c, t): q = at(32, 'really') - .1; b = at(32, "that's") - .1; c.move(U(t, T(32), T(33)), (1150, 560, 1.25), (1200, 520, 1.5)); ev(c); me(c, 6, 640, 660); ben(c, 0 if t < q else 3, 1260, 790 if t < q else 800); say(c, 'REALLY?', 520, 260, q, b, size=110); say(c, "THAT'S WHAT\nI'M SCARED OF.", 520, 280, b, None, size=72)
sfx(at(32, 'really'), 'reveal', .8)
_33 = [at(33, 'ben') - .1, at(33, 'his', 1) - .1, at(33, "it's") - .1, at(33, "he's") - .1]
@scene(33, 34, 'cut')
def f33(c, t): c.move(U(t, T(33), T(34)), (960, 580, 1.08), (960, 560, 1.22)); ev(c, blur=1); ben(c, 6, 620, 890); [c.text(s, 1370, 260 + 135 * i, z, q, None, col=(YEL, WHT, GRN, WHT)[i]) for i, (s, z, q) in enumerate(zip(('BEN', "DOCTOR'S ORDERS", 'GYM No. 9', 'NEVER PAST THE BENCH'), (130, 80, 100, 66), _33))]
[sfx(q, 'pop', .8) for q in _33]
@scene(34, 35, 'cut')
def f34(c, t): c.move(U(t, T(34), T(35)), (960, 560, 1.15), (960, 520, 1.35)); ev(c); me(c, 6, 620, 660); ben(c, 3, 1260, 800); c.glow(960, 500, 500, (255, 215, 150), .3); c.text('SOMETHING NEW', 960, 150, 110, at(34, "don't") - .1, None, col=YEL)
sfx(at(34, "don't"), 'love', .8)
@scene(35, 36, 'cut')
def f35(c, t):
    a, b = at(35, 'listening') - .1, at(35, 'you') - .1; n = at(35, 'never') - .1; b = at(35, 'you', 1) - .1; c.move(U(t, T(35), T(36)), (960, 600, 1.08), (960, 590, 1.12)); ev(c); ben(c, 6 if t > b else 3, 1260, 800 if t < b else 890); mb(c, 1, 620, 800) if t > b else me(c, 6, 620, 660)
    c.text('LIFTING', 960, 150, 110, at(35, 'not') - .1, a, col=WHT); c.text('LISTENING', 960, 150, 120, a, n, col=GRN); (c.text('"COME ON!"', 960, 150, 110, n, b, col=WHT), cv2.line(c.cv, (640, 170), (int(640 + 640 * U(t, n + .7, n + .95)), 130), (60, 50, 235), 22, cv2.LINE_AA) if n + .7 < t < b else None); c.text(f'{int(300 * U(t, b, b + 1.4))} DAYS TO TEACH 1', 760, 80, 72, b, None, col=YEL)
sfx(at(35, 'listening'), 'ding', .7); sfx(at(35, 'never') + .7, 'whoosh', .8); every(at(35, 'you', 1), at(35, 'you', 1) + 1.4, .09, 'click', .4)
# ================= DAY 999 =================
card(T(36), 'DAY 999', '5:10 PM', 1.7)
_36 = [at(36, 'he') - .1, at(36, 'you') - .1, at(36, 'first') - .1, at(36, 'mine') - .1, at(36, 'want') - .1]
@scene(36, 37, 'whip')
def g36(c, t): c.move(U(t, T(36), T(37)), (960, 600, 1.05), (960, 580, 1.25)); ev(c); me(c, 6, 760 if t < _36[1] else lerp(760, 560, ease(U(t, _36[1], _36[1] + .5))), 660); (ben(c, 4, 1260, 890, flip=True) if t < _36[2] else ben(c, 0, 1260, 790)) if t > _36[0] else None; say(c, 'FIRST DAY?', 640, 170, _36[2], _36[3], size=90, col=(200, 140, 20)); say(c, 'MINE TOO.', 640, 170, _36[3], _36[4], size=90, col=(200, 140, 20)); say(c, 'WANT TO LOOK\nSTUPID TOGETHER?', 640, 180, _36[4], None, size=70, col=(200, 140, 20))
sfx(_36[0], 'pop', .6); [sfx(q, 'pop', .6) for q in _36[2:4]]; sfx(_36[4], 'reveal', .8)
@scene(37, 38, 'cut')
def g37(c, t): q = at(37, 'he', 1) - .1; c.move(U(t, T(37), T(38)), (1180, 560, 1.3), (1180, 600, 1.5)); ev(c); ben(c, 3 if t < q else 7, 1200, 800 if t < q else 890); c.glow(1200, 500, 380, (255, 215, 150), .3)
sfx(T(37) + .1, 'love', .8); sfx(at(37, 'bag'), 'thud', .9)
_38 = [T(38), at(38, 'you') - .1, at(38, 'you', 1) - .1, at(38, 'he') - .1, at(38, 'he', 1) - .1, at(38, 'you', 2) - .1]
@scene(38, 40, 'cut')
def g38(c, t):
    e = T(39); u = U(t, T(38), e); c.move(u, (960, 600, 1.05), (900, 620, 1.35)); ev(c, dark=.08); mb(c, 2, 480, 820)
    f = 0 if t < _38[3] else min(4, int((t - _38[3]) / .22)) if t < e else min(7, 4 + int((t - e) / .2) + 1); c.tremble(1.5 if _38[4] < t < e else 0); c.spr('b34squat', f, 960, G - 10, 880, sh_w=440); c.glow(960, G - 20, 220, (90, 255, 130), .5) if _38[2] < t < _38[3] else None
    c.text('EMPTY BAR', 1440, 330, 96, T(38) + .1, _38[1], col=YEL); c.text('...', 1450, 330, 200, _38[4], _38[5], col=WHT, anim='fade'); (c.glow(720, 500, 330, (150, 225, 255), .2 + .2 * math.sin(t * 2.6)), c.text('IN... OUT...', 1430, 330, 84, at(38, 'breathe') - .2, e, col=GRN)) if t > _38[5] and t < e else None; c.text('HE STANDS UP', 1400, 330, 100, e, None, col=GRN, anim='slam')
sfx(at(38, 'he'), 'low', .6); every(at(38, 'he', 1), T(39), .85, 'heart', 1.); sfx(T(39), 'riser', .5); sfx(T(39) + .5, 'boom', .8); sfx(T(39) + .6, 'love', .9)
@scene(40, 41, 'cut')
def g40(c, t): a, b = at(40, 'then') - .1, at(40, 'same') - .1; c.move(U(t, T(40), T(41)), (1000, 560, 1.2), (1000, 520, 1.45)); ev(c); mb(c, 1, 560, 820); ben(c, 4 if t < a else 7, 1140, 900); say(c, 'SAME TIME\nTOMORROW?', 640, 170, b, None, size=76)
sfx(at(40, 'same'), 'reveal', .7)
@scene(41, 42, 'cut')
def g41(c, t): a, b, d = at(41, 'there') - .1, at(41, 'but') - .1, at(41, 'same') - .1; c.move(U(t, T(41), T(42)), (700, 520, 1.3), (640, 440, 1.7)); ev(c, dark=.1); mb(c, 1, 600, 830); ben(c, 7, 1300, 900); c.text('THERE IS NO\nTOMORROW', 1380, 260, 84, a, b, col=WHT); say(c, 'SAME TIME\nTOMORROW.', 1380, 280, d, None, size=84, col=(200, 140, 20))
sfx(at(41, 'there'), 'low', .9); sfx(at(41, 'same'), 'love', .7)
# ================= TUESDAY =================
@scene(42, 43, 'cut')
def i42(c, t): q = at(42, "it's") - .1; c.move(U(t, T(42), T(43)), (1250, 640, 1.4), (1250, 600, 1.55)); rm(c, 0 if t < q else 5); (me(c, 2, 1250, 640), alarm(c, 1560, 760, 220)) if t < q else (c.cam(960, 580, 1.15), rm(c, 5), radio(c, 960, 860, 520), c.text('DIFFERENT?!', 960, 200, 110, q + .1, None, col=YEL))
sfx(T(42) + .05, 'alarm', .9); sfx(at(42, 'different'), 'reveal', .8)
@scene(43, 44, 'cut')
def i43(c, t): q = at(43, 'your', 1) - .1; c.move(U(t, T(43), T(44)), (960, 600, 1.1), (960, 600, 1.25)); rm(c, 5 if t < q else 0); (pr(c, 6, 960, 830, 480), c.text('DIRTY!', 960, 200, 130, T(43) + .2, None, col=YEL)) if t < q else (me(c, 3, 960, 820), c.glow(960, 820, 220, (255, 80, 60), .5 + .15 * math.sin(t * 8)))
sfx(T(43) + .2, 'pop', .9); sfx(at(43, 'your', 1), 'magic', .8)
@scene(44, 45, 'cut')
def i44(c, t): c.move(U(t, T(44), T(45)), (960, 540, 1.1), (960, 540, 1.25)); rm(c, 6); cal(c, 'TUE', '5', col=(60, 140, 60)); c.flash(T(44), .3); c.radial(960, 540, .3)
sfx(T(44) + .02, 'boom', 1.); sfx(T(44) + .05, 'magic', 1.)
_45 = at(45, 'ten') - .15; _46 = at(45, 'the') - .1
@scene(45, 46, 'cut')
def i45(c, t):
    if t < _46: c.pan = 900 * t; c.cam(960, 600, 1.1); c.bg('sidetown', tint=(1.05, .92, .85)); c.tint = EVE; mb(c, 4, 960, 800, G - 10 - 22 * abs(math.sin(t * 11))); c.speed(.35, 26); c.text('5:10', 460, 230, 170, _45, None, col=YEL)
    else: c.pan = 0; c.move(U(t, _46, T(46)), (960, 620, 1.15), (960, 680, 1.45)); ev(c); benchonly(c, 960); c.text('EMPTY.', 960, 200, 140, at(45, 'empty') - .1, None, col=WHT)
def benchonly(c, x): P = lambda a, b: tuple(int(v) for v in c.P(x + a, G - 10 + b)); c.shadow(x, G - 10, 620); [cv2.rectangle(c.cv, P(a - e, b - e), P(a2 + e, b2 + e), col, -1) for e, col in ((6, (24, 40, 62)), (0, (58, 98, 150))) for a, b, a2, b2 in ((-250, -210, -205, 0), (205, -210, 250, 0), (-300, -250, 300, -205))]
steps(T(45), _46, .2); sfx(_45, 'clock', .8); sfx(at(45, 'empty'), 'low', 1.)
@scene(46, 47, 'cut')
def i46(c, t):
    a, b, d = at(46, 'with') - .1, at(46, 'two') - .1, at(46, "you're") - .1; c.move(U(t, T(46), T(47)), (960, 580, 1.05), (1060, 540, 1.3)); ev(c); ben(c, 5 if t > a else 7, 1160, 900); mb(c, 3 if t < d else 5, 560, 800); (pr(c, 7, 1500, G - 20, 190), pr(c, 8, 1580, G - 20, 190)) if t > b else None; c.glow(1160, 500, 420, (255, 215, 150), .3); say(c, "YOU'RE LATE.", 760, 160, d, None, size=96)
sfx(T(46) + .1, 'love', .9); sfx(at(46, 'two'), 'pop', .7); sfx(at(46, "you're"), 'reveal', .8)
# ================= HONEST =================
card(T(47), 'HONEST', 'PART', 1.4)
@scene(47, 48, 'whip')
def z47(c, t): a, b = at(47, 'you') - .1, at(47, 'but') - .1; c.move(U(t, T(47), T(48)), (960, 560, 1.12), (960, 540, 1.3)); gym(c); mb(c, 1, 760, 820); c.text('NO LOOP', 1370, 280, 120, a, b, col=WHT); c.text('1 THING IS TRUE', 1370, 280, 92, b, None, col=GRN)
sfx(at(47, 'true'), 'ding', .8)
@scene(48, 50, 'cut')
def z48(c, t): e = T(49); q = at(48, "that's") - .1; c.move(U(t, T(48), T(50)), (960, 540, 1.05), (960, 540, 1.12)); gym(c, blur=5, dark=.25); (squat(c, 'h34squat', 460, 760, T(48), 1.5), box(c, 860, 300, 900, 540, .75), nerve(c, 1310, 570, .1 + .9 * U(t, q, e), t)); c.text('STRONGER. SAME SIZE.', 1200, 190, 84, at(48, 'stronger') - .1, q, col=YEL); c.text('NERVOUS SYSTEM', 1250, 190, 96, q, e, col=GRN); c.text('READING THE MANUAL', 1230, 190, 84, e, None, col=YEL)
sfx(at(48, 'stronger'), 'pop', .8); every(at(48, "that's"), T(49), .18, 'tick', .6); sfx(T(49), 'paper', 1.)
_50 = [at(50, 'light') - .1, at(50, 'three') - .1, at(50, 'the', 1) - .1]
@scene(50, 51, 'cut')
def z50(c, t): c.move(U(t, T(50), T(51)), (960, 600, 1.08), (960, 600, 1.18)); gym(c, blur=1); squat(c, 'h34squat', 600, 810, T(50), 1.3); [c.text(s, 1370, 270 + 140 * i, 96, q, None, col=(YEL, GRN, WHT)[i]) for i, (s, q) in enumerate(zip(('LIGHT + OFTEN', '3x A WEEK', 'WEIGHT: LATER'), _50))]
[sfx(q, 'pop', .8) for q in _50]
@scene(51, 52, 'cut')
def z51(c, t): q = at(51, 'everybody') - .1; c.move(U(t, T(51), T(52)), (960, 580, 1.05), (960, 560, 1.18)); gym(c); (ben(c, 0, 960, 790) if t < q else ([carl(c, 4, 360, 700), rosa(c, 5, 700, 650), ben(c, 7, 1420, 770), mb(c, 5, 1060, 690)])); c.text('YOU ARE NOT ALONE', 960, 130, 92, at(51, "you're", 1) - .1, q, col=GRN); c.text('EVERYBODY WAS BAD ONCE', 960, 110, 80, q, None, col=YEL)
sfx(at(51, 'not'), 'pop', .7); sfx(at(51, 'everybody'), 'reveal', .7)
_ze = at(52, 'same') - .1
@scene(52, NP, 'cut')
def z52(c, t):
    a, b, d = at(52, "i'll") - .1, at(52, 'the', 1) - .1, at(52, 'and') - .1; b = at(52, 'machine') - .25; c.move(U(t, T(52), _ze) if t < _ze else U(t, _ze, DUR), (960, 580, 1.05), (960, 570, 1.18))
    if t < _ze: gym(c); (mb(c, 1, 960, 800) if t < b else me(c, 0, 960, 830)); c.text('YOUR FIRST DAY?', 960, 120, 104, T(52) + .4, a, col=YEL); c.text('ME FIRST:', 440, 260, 100, a, b, col=WHT); c.text('BACKWARDS.', 440, 260, 110, b, d, col=YEL); c.text('SUBSCRIBE', 440, 260, 120, d, None, col=GRN)
    else: ev(c); mb(c, 5, 640, 700); ben(c, 7, 1240, 780); c.text('SAME TIME TOMORROW', 960, 110, 100, _ze, None, col=YEL)
sfx(at(52, "i'll"), 'pop', .7); sfx(b_ if False else at(52, 'machine') - .2, 'pop', .8); sfx(at(52, 'subscribe'), 'ding', .8); sfx(_ze, 'love', .7)
MUSIC = [(0, T(4), 124, 'maj', 'up'), (T(4), T(5), 90, 'am', 'mystery'), (T(5), T(10), 120, 'maj', 'warm'), (T(10), T(13), 120, 'am', 'mystery'), (T(13), T(16), 126, 'maj', 'up'), (T(16), T(18), 96, 'am', 'mystery'), (T(18), T(24), 126, 'maj', 'up'), (T(24), T(27), 74, 'am', 'sad'), (T(27), T(30), 84, 'am', 'mystery'), (T(30), T(35), 92, 'maj', 'warm'), (T(35), T(38), 110, 'maj', 'warm'), (T(38), T(39), 90, 'am', 'build'), (T(39), T(42), 88, 'maj', 'love'), (T(42), T(44), 110, 'am', 'mystery'), (T(44), T(46), 134, 'maj', 'epic'), (T(46), T(47), 90, 'maj', 'love'), (T(47), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
