# NeonFit 35 - What If the Only Way to School Was to Swim There?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(s35swim='mid', s35swim2='mid', s35act='mid', t35act='mid', marta35='mid', mayor35='mid', vest35='mid', props35='mid', kids35='mid', people30='feet', l26class='mid', t26teach='feet')
K.REFH.update(s35act=790, t35act=800, marta35=800, mayor35=790)
MORN = (1.02, .98, .95); STORM = (.6, .66, .92); DUSK = (.86, .74, .8)
WY = 770   # water line of the swimming shots
def isl(c, tint=None, blur=0, dark=0.): c.bg('island35', tint=tint, blur=blur, dark=dark); c.tint = MORN
def pier(c, tint=None, blur=0, dark=0.): c.bg('pier35', tint=tint, blur=blur, dark=dark); c.tint = DUSK
def sea(c, storm=0, tint=None, dark=0.): c.bg('sideseastorm35' if storm else 'sidesea35', tint=tint, dark=dark); c.tint = STORM if storm else MORN; return c.cv.copy()
def water(c, B, y=WY, amp=12, sp=3.2, dim=.92):
    """the clean sea picture below a moving wave line, drawn over the swimmers"""
    Y = int(c.P(0, y)[1]); xs = np.arange(0, W + 40, 40); q = xs + c.pan * .9; ys = Y + amp * c.z * np.sin(q * .011 + c.t * sp) + amp * .5 * np.sin(q * .029 - c.t * 4.1); m = np.zeros((H, W), np.uint8); p = np.array([[0, H]] + [[int(a), int(b)] for a, b in zip(xs, ys)] + [[W, H]], np.int32); cv2.fillPoly(m, [p], 255, cv2.LINE_AA); cv2.copyTo(cv2.convertScaleAbs(B, alpha=dim), m, c.cv); cv2.polylines(c.cv, [p[1:-1]], False, (250, 245, 235), max(3, int(6 * c.z)), cv2.LINE_AA)
def swim(c, n, x, w, cy=1.3, y=WY, ph=0., tint=None): f = sheet(n).fr[int(((c.t / cy + ph) % 1) * 8)]; k = w / 760.; c.fr(f, x, y + 128 * k + 7 * math.sin(c.t * 2 * math.pi / cy + ph), k, rot=-2 + 2 * math.sin(c.t * 2.1 + ph), tint=tint)
def barrel(c, x, h=150, y=WY, ph=0., i=0): pic(c, 'props35', 0, x, y + h * .42 + 8 * math.sin(c.t * 2.6 + ph), h, rot=8 * math.sin(c.t * 2 + ph))
def rope(c, x0, y0, x1, y1, sag=30): pts = [(lerp(x0, x1, k / 16), lerp(y0, y1, k / 16) + sag * math.sin(math.pi * k / 16)) for k in range(17)]; pts = np.array([c.P(*p) for p in pts], np.int32); [cv2.polylines(c.cv, [pts], False, col, max(2, int(w * c.z)), cv2.LINE_AA) for col, w in (((24, 34, 50), 13), ((110, 170, 215), 7))]
def spl(c, x, y=WY, n=8, k=1.):   # drops around the arms
    r = random.Random(int(c.t * 9))
    for _ in range(n): X, Y = c.P(x + r.uniform(-90, 90) * k, y - r.uniform(0, 80) * k); cv2.circle(c.cv, (int(X), int(Y)), int(r.uniform(3, 9) * c.z), (255, 250, 240), -1, cv2.LINE_AA)
def kid(c, i, x, h=640, y=G - 10, **k): c.spr('s35act', i, x, y, h, **{**c.breathe(), **k})
def teen(c, i, x, h=780, y=G - 10, **k): c.spr('t35act', i, x, y, h, **{**c.breathe(), **k})
def mar(c, i, x, h=740, y=G - 10, **k): c.spr('marta35', i, x, y, h, **{**c.breathe(), **k})
def may(c, i, x, h=760, y=G - 10, **k): c.spr('mayor35', i, x, y, h, **{**c.breathe(), **k})
def pr(c, i, x, y, h, **k): pic(c, 'props35', i, x, y, h, **k)
def boat(c, x, y=WY + 60, h=330): f = sheet('marta35').fr[0]; c.fr(f, x, y + 8 * math.sin(c.t * 2), h / f.h, rot=1.5 * math.sin(c.t * 1.8))
def wx(c, bolts=(), n=190): rain(c, n, .28, 46, -24); [lightning(c, b) for b in bolts]
def arm(c, s, t0):   # forearm close-up with ink
    P = lambda a, b: tuple(int(v) for v in c.P(a, b))
    for e, col in ((14, (30, 36, 60)), (0, (150, 190, 235))): cv2.fillPoly(c.cv, [np.array([P(-60, 500 - e), P(1150, 440 - e), P(1150, 700 + e), P(-60, 780 + e)], np.int32)], col, cv2.LINE_AA); cv2.ellipse(c.cv, P(1240, 570), (int((190 + e) * c.z), int((135 + e) * c.z)), 0, 0, 360, col, -1, cv2.LINE_AA)
    for k in range(4): [cv2.line(c.cv, P(1380, 500 + 46 * k), P(1540 - 12 * abs(k - 1), 490 + 50 * k), col, int(w * c.z), cv2.LINE_AA) for col, w in (((30, 36, 60), 60), ((150, 190, 235), 42))]
    n = min(len(s), int(max(0, c.t - t0) / .07) + 1) if c.t > t0 else 0; (c.fr(text_fr(s[:n], int(150 * c.z), (60, 40, 30), 0, F_HAND, None), *c.P(620, 600), 1, rot=-2, world=False) if n else None)
# ---------- YEAR / TIME ----------
YK = [(T(12), 1, '1:50'), (T(16), 1, '1:10'), (T(17), 2, '1:10'), (T(21), 2, '0:45'), (at(21, 'then') - .1, 2, '0:40'), (T(22), 4, '0:29'), (T(28), 6, '0:24')]
HON = [(T(12) + .1, T(15)), (T(16), T(17)), (T(17) + 1.8, T(19)), (T(21), T(22)), (T(22) + 1.8, T(24)), (T(28) + 1.8, T(30))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    y, s = [(y, s) for q, y, s in YK if t >= q][-1]; s = '???' if y == 4 else s; x = 1920 - 560; box(c, x, 36, 520, 150); label(c, f'YEAR {y}', x + 262, 84, 62, YEL); label(c, f'CROSSING: {s}', x + 262, 146, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1, None, walk=(1., 200))
def h0(c, t): q = at(0, 'every') - .1; b = at(0, 'for') - .1; c.cam(960, 640, lerp(1.0, 1.2, U(t, 0, T(1)))); B = sea(c); rope(c, 560, WY + 10, 800, WY + 10, 14); barrel(c, 520); swim(c, 's35swim', 1040, 760); water(c, B); spl(c, 1240); c.text('SWIM TO SCHOOL', 960, 180, 140, at(0, 'swim') - .1, q, col=YEL, anim='slam'); c.text('EVERY DAY', 960, 180, 150, q, b); c.text('6 YEARS', 960, 180, 190, b, None, col=YEL, anim='slam')
every(.2, T(1), .65, 'splash', .4); sfx(at(0, 'swim'), 'slam', .9); sfx(at(0, 'for'), 'slam', .9)
@scene(1, 2, 'cut')
def h1(c, t): q = at(1, 'with') - .1; c.move(U(t, T(1), T(2)), (960, 600, 1.0), (960, 640, 1.2)); B = sea(c, 0, (.72, .95, .88)); (barrel(c, 960, 360, WY - 40) if t > q else None); water(c, B, WY - 40, 18); c.text('1 MILE. COLD.', 960, 190, 130, T(1) + .1, q, col=YEL); c.text('YOUR BOOKS', 960, 230, 110, q + .1, None, col=WHT)
sfx(T(1), 'splash', .7); sfx(at(1, 'barrel'), 'knock', .9)
@scene(2, 3, 'cut')
def h2(c, t): c.move(U(t, T(2), T(3)), (960, 640, 1.3), (1000, 660, 1.6)); c.tremble(4); B = sea(c); c.fr(sheet('s35act').fr[6], 960, WY + 430 + 24 * math.sin(t * 6), .95, rot=10 * math.sin(t * 5)); water(c, B, WY, 26, 5.); spl(c, 960, WY, 20, 2.); c.text('GLUG.', 340, 260, 140, at(2, 'drink') - .1, None, col=YEL, rot=-6)
every(T(2), T(3), .4, 'splash', .9); sfx(at(2, 'drink'), 'cough', 1.)
_3 = [T(3), at(3, 'and', 0) - .1, at(3, 'and', 1) - .1]
def vests(c, y=WY, xs=((0, 330), (1, 620), (2, 900), (3, 1200), (4, 1480), (7, 1720)), h=330, drift=0.): [c.fr(sheet('vest35').fr[n], x + drift + 14 * math.sin(c.t + n), y + 150 + 16 * math.sin(c.t * 2.2 + n * 1.7), h / 770., rot=6 * math.sin(c.t * 1.7 + n)) for n, x in xs]
@scene(3, 4, 'whip')
def h3(c, t):
    k = max(i for i in range(3) if t >= _3[i]); c.move(U(t, T(3), T(4)), (960, 580, 1.05), (960, 640, 1.3)); B = sea(c, 1); (pr(c, 3, 1240, WY + 60, 520) if k == 1 else None); (vests(c) if k == 2 else None); water(c, B, WY, 26, 4.); wx(c, (T(3) + .2, _3[1])); c.text('19 PEOPLE', 960, 190, 170, _3[2] + .3, None, col=YEL, anim='slam')
sfx(T(3), 'rain:8', .9); sfx(T(3) + .3, 'thunder', 1.); sfx(_3[1] + .3, 'crash', .7); sfx(at(3, 'nineteen'), 'boom', 1.)
@scene(4, 5, 'cut')
def h4(c, t): c.move(U(t, T(4), T(5)), (960, 560, 1.15), (960, 480, 1.6)); pier(c, dark=.1); teen(c, 3, 960); wx(c, (), 110)
sfx(at(4, 'knows'), 'reveal', .7)
# ================= ISLAND =================
card(T(5), 'THE ISLAND', '40 HOUSES', 1.6)
@scene(5, 6, 'whip')
def a5(c, t): a, b = at(5, 'nine') - .1, at(5, 'the') - .1; c.move(U(t, T(5), T(6)), (960, 480, 1.2), (960, 560, 1.0)); isl(c); kid(c, 0, 900, 560) if t > b else None; c.text('9 KIDS', 960, 170, 130, a, b, col=YEL); c.text('SCHOOL: OVER THERE', 960, 150, 92, b, None, col=WHT); (cv2.arrowedLine(c.cv, (1360, 300), (1640, 300), (90, 220, 255), 16, cv2.LINE_AA, tipLength=.3) if t > b else None)
sfx(at(5, 'nine'), 'pop', .7); sfx(at(5, 'the'), 'pop', .7)
_s6 = at(6, 'and') - .1
@scene(6, 7, 'cut')
def a6(c, t):
    q = at(6, 'one') - .1; b = at(6, 'captain') - .2; c.move(U(t, T(6), T(7)), (960, 620, 1.05), (960, 650, 1.2)); B = sea(c); u = U(t, _s6, T(7) + .6); pr(c, 1, 960, WY + 130 + 330 * u, 440, rot=-3 + 14 * u); 
    if t > b: c.fr(sheet('vest35').fr[2], lerp(1150, 1480, U(t, b, b + .6)), WY + 60, .34)
    water(c, B, WY + 20, 14); c.text('MOOOO.', 480, 230, 150, at(6, 'cow') - .1, _s6, col=YEL, rot=-5); c.text('BLUB.', 1400, 260, 130, _s6 + .6, b, col=WHT)
sfx(at(6, 'cow') - .2, 'engine', 1.1); sfx(_s6, 'splash', 1.); sfx(_s6 + .5, 'low', .8); sfx(at(6, 'steps'), 'splash', .7)
@scene(7, 8, 'cut')
def a7(c, t): q = at(7, 'maybe') - .1; c.move(U(t, T(7), T(8)), (960, 560, 1.15), (960, 520, 1.35)); isl(c, blur=2); may(c, 0 if t < q else 1, 820); say(c, 'MAYBE\nNEXT YEAR.', 1420, 280, q, None, size=92)
sfx(at(7, 'no'), 'pop', .6); sfx(at(7, 'maybe'), 'reveal', .7)
@scene(8, 9, 'cut')
def a8(c, t): q = at(8, 'you', 1) - .1; c.move(U(t, T(8), T(9)), (960, 620, 1.1), (1060, 560, 1.4)); isl(c, (1.05, .92, .85)); c.tint = SUNSET; kid(c, 5 if t < q else 0, 900, 620); c.text("YOU'RE 11", 1420, 230, 110, T(8) + .1, q, col=YEL)
sfx(T(8) + .1, 'pop', .6); sfx(at(8, 'school') - .4, 'mystery', .7)
# ================= MARTA =================
@scene(9, 10, 'whip')
def b9(c, t): q = at(9, 'she') - .1; c.move(U(t, T(9), T(10)), (960, 580, 1.15), (960, 540, 1.35)); isl(c); mar(c, 3, 960, 790); c.text('MARTA, 80', 1450, 230, 100, T(9) + .1, None, col=YEL)
sfx(T(9) + .1, 'reveal', .7)
@scene(10, 11, 'cut')
def b10(c, t):
    a, b, d = at(10, 'for') - .1, at(10, 'learn') - .1, at(10, 'then') - .1; c.move(U(t, T(10), T(11)), (960, 640, 1.1), (960, 660, 1.3)); B = sea(c); boat(c, 1400); f = sheet('s35act').fr[1]; c.fr(f, 700, WY + 170 + 9 * math.sin(t * 2), .95, rot=2 * math.sin(t * 1.6)); water(c, B, WY + 22, 9, 2.2)
    c.text('NO SWIMMING', 960, 190, 100, T(10) + .1, a, col=WHT); c.text('2 WEEKS: FLOAT', 960, 190, 110, a, b, col=GRN); say(c, 'LEARN TO REST FIRST.', 960, 190, b, d, size=72); say(c, 'THEN NOBODY\nCAN DROWN YOU.', 960, 210, d, None, size=68)
sfx(at(10, 'for'), 'pop', .7); every(T(10) + .5, T(11), 1.6, 'splash', .25); sfx(at(10, 'then'), 'low', .6)
@scene(11, 12, 'cut')
def b11(c, t):
    a, b = at(11, 'never') - .1, at(11, 'she') - .1; b = at(11, 'she', 1) - .1
    if t < b: c.pan = 160 * t; c.cam(960, 640, lerp(1.1, 1.2, U(t, T(11), b))); B = sea(c); boat(c, 1350); swim(c, 's35swim', 700, 640, 1.3); water(c, B); spl(c, 860); c.text('NEVER ALONE', 960, 180, 130, a, None, col=YEL, anim='slam')
    else: c.pan = 0; c.move(U(t, b, T(12)), (960, 560, 1.05), (900, 580, 1.2)); isl(c, blur=6); arm(c, 'Never alone.', b + .2)
every(T(11), at(11, 'never'), .65, 'splash', .4); sfx(at(11, 'never'), 'slam', .8); sfx(at(11, 'she', 1) + .2, 'scribble', 1.); sfx(at(11, 'she', 1) + .6, 'scribble', .8)
@scene(12, 13, 'cut')
def b12(c, t): a, b = at(12, 'you', 1) - .1, at(12, 'the', 1) - .1; b = at(12, 'teacher') - .2; c.move(U(t, T(12), T(13)), (960, 600, 1.05), (960, 580, 1.2)); ((sea_kid(c, t), None) if t < a else (c.bg('class26'), setattr(c, 'tint', MORN), kid(c, 2, 900, 640, tint=(.72, .84, 1.1)), c.spr('t26teach', 1, 1500, G - 10, 780, flip=True) if t > b else None)); c.text('1 HOUR 50', 960, 330, 150, at(12, 'hour') - .2, a, col=YEL); c.text('ABSENT', 1470, 330, 130, at(12, 'absent') - .15, None, col=WHT, box=(200, 30, 45), anim='slam', rot=-6)
def sea_kid(c, t): c.cam(960, 640, 1.1); c.pan = 90 * t; B = sea(c); swim(c, 's35swim', 960, 560, 1.7); water(c, B, WY, 18); spl(c, 1080)
sfx(at(12, 'an'), 'pop', .7); sfx(at(12, 'blue'), 'low', .6); sfx(at(12, 'absent'), 'slam', .9); every(T(12), at(12, 'you', 1), .8, 'splash', .4)
@scene(13, 14, 'cut', walk=(1.4, 170))
def b13(c, t): q = at(13, 'everything') - .1; c.cam(960, 640, lerp(1.1, 1.25, U(t, T(13), T(14)))); B = sea(c); rope(c, 560, WY + 10, 840, WY + 10, 18); barrel(c, 500, 190); swim(c, 's35swim', 1080, 700, 1.4); water(c, B); spl(c, 1260); c.text('LUNCH: SALTY', 480, 230, 96, q, None, col=YEL)
every(T(13), T(14), .7, 'splash', .4); sfx(at(13, 'everything'), 'pop', .7)
@scene(14, 15, 'cut')
def b14(c, t): q = at(14, 'the', 1) - .1; c.move(U(t, T(14), T(15)), (960, 640, 1.2), (960, 640, 1.5)); c.tremble(5 if t < q else 0); B = sea(c); c.fr(sheet('s35act').fr[6], 960, WY + 430 + 24 * math.sin(t * 7), .95, rot=9 * math.sin(t * 6)); water(c, B, WY, 26 if t < q else 10, 5. if t < q else 2.); spl(c, 960, WY, 22, 2.) if t < q else None; c.text('WATER: OK.', 350, 260, 90, q, None, col=WHT)
every(T(14), at(14, 'the', 1), .3, 'splash', 1.); sfx(at(14, 'mind'), 'pop', .6)
_15 = [T(15), at(15, 'you', 1) - .1, at(15, 'and', 1) - .1]
@scene(15, 16, 'cut')
def b15(c, t):
    k = max(i for i in range(3) if t >= _15[i]); c.cam(960, 640, lerp(1.35, 1.05, ease(U(t, T(15), T(16))))); c.pan = 0 if k == 0 else 260 * (t - _15[1]); B = sea(c, 0, (1.05, .95, .9)); c.tint = SUNSET
    (c.fr(sheet('s35act').fr[1], 960, WY + 170 + 9 * math.sin(t * 2), .95) if k == 0 else swim(c, 's35swim', 960, 820, 1.7)); water(c, B, WY + (22 if k == 0 else 0), 9, 2.); c.glow(960, WY - 40, 420, (255, 225, 160), .3) if k == 2 else None
    c.text('LONG.', 480, 240, 130, at(15, 'long') - .1, at(15, 'slow') - .1, col=GRN); c.text('SLOW.', 480, 240, 130, at(15, 'slow') - .1, _15[2], col=GRN); c.text('IT CARRIES YOU', 960, 200, 110, _15[2], None, col=YEL)
sfx(at(15, 'long'), 'splash', .5); sfx(at(15, 'slow'), 'splash', .5); sfx(_15[2], 'love', .9)
@scene(16, 17, 'cut', walk=(1.3, 260))
def b16(c, t): q = at(16, 'becomes') - .1; c.cam(960, 640, 1.1); B = sea(c); swim(c, 's35swim', 960, 720, 1.3); water(c, B); spl(c, 1160); c.text('1:50' if t < q else '1:10', 960, 330 if False else 260, 230, T(16) if t < q else q, None, col=WHT if t < q else GRN, anim='slam')
every(T(16), T(17), .65, 'splash', .4); sfx(at(16, 'becomes'), 'slam', .8)
# ================= YEAR 2 =================
card(T(17), 'YEAR 2', 'THE DUCKS', 1.6)
_17 = [T(17), at(17, 'four') - .1, at(17, 'six') - .1, at(17, 'nine') - .1]
@scene(17, 18, 'whip', walk=(1.3, 240))
def c17(c, t):
    k = max(i for i in range(4) if t >= _17[i]); n = (1, 4, 6, 9)[k]; w = 420 if n < 7 else 330; c.cam(960, 640, lerp(1.1, 1.0, U(t, T(17), T(18)))); B = sea(c); gap = 1500 / max(4, n)
    for i in range(n): x = 1640 - gap * i; barrel(c, x - gap * .52, 74, WY - (0 if n < 7 else 0), i); swim(c, 's35swim', x, w * (1 - .02 * i), 1.3, WY, i * .13)
    water(c, B, WY, 9); c.text(str(n), 960, 290, 260, _17[k], None, col=YEL if n < 9 else GRN, anim='slam') if k else None
every(T(17), T(18), .33, 'splash', .3); [sfx(q, 'pop', .9) for q in _17[1:]]; sfx(at(17, 'ducks'), 'reveal', .6)
_18 = [at(18, 'here') - .1, at(18, 'here', 1) - .1, at(18, 'wait') - .1, at(18, 'never') - .1]
@scene(18, 19, 'cut')
def c18(c, t):
    k = max([i for i in range(4) if t >= _18[i]], default=-1); c.move(U(t, T(18), T(19)), (960, 640, 1.0), (960, 640, 1.06)); B = sea(c, 0, (.86, .95, .95))
    X = lambda q: 200 + 380 * q; (pr(c, 6, 1300, WY + 130, 240) if k >= 2 else None); ([teeth(c, 1560 + 130 * i, WY + 60, 180 + 60 * (i % 2)) for i in range(3)] if k >= 3 else None); swim(c, 's35swim', lerp(260, 1000, U(t, T(18), T(19))), 330, 1.3); water(c, B, WY, 9)
    for i, (s, x, col) in enumerate((('COLD', 300, (255, 220, 150)), ('PULLS LEFT', 760, WHT), ('2 FLAT ROCKS', 1230, GRN), ('THE TEETH!', 1600, RED if False else YEL))):
        if k >= i: c.text(s, x, 420 if i % 2 == 0 else 330, 62, _18[i], None, col=col, world=True)
    if k >= 1: [cv2.arrowedLine(c.cv, tuple(int(v) for v in c.P(860 - 60 * j + 20 * math.sin(t * 4), 520 + 40 * j)), tuple(int(v) for v in c.P(700 - 60 * j + 20 * math.sin(t * 4), 520 + 40 * j)), (255, 235, 190), 10, cv2.LINE_AA, tipLength=.35) for j in range(3)]
def teeth(c, x, y, h): P = lambda a, b: tuple(int(v) for v in c.P(x + a, y + b)); [cv2.fillPoly(c.cv, [np.array([P(-70 - e, e), P(-20, -h - e), P(20, -h * .8 - e), P(70 + e, e)], np.int32)], col, cv2.LINE_AA) for e, col in ((9, (18, 16, 20)), (0, (74, 66, 62)))]
[sfx(q, 'pop', .8) for q in _18[:3]]; sfx(_18[3], 'low', 1.); every(T(18), T(19), 1.3, 'splash', .25)
@scene(19, 20, 'cut', walk=(1.3, 200))
def c19(c, t): q = at(19, 'you') - .1; c.cam(960, 640, lerp(1.15, 1.3, U(t, T(19), T(20)))); B = sea(c); swim(c, 's35swim', 560, 520, 1.3); pr(c, 4, 1250, WY + 90 + 12 * math.sin(t * 2.2), 330, rot=3 * math.sin(t * 2)); water(c, B, WY + 10, 9); c.text('LATE TOO', 1450, 220, 100, at(19, 'late') - .1, q, col=WHT); c.text('PROFESSOR', 1400, 220, 110, q + .3, None, col=YEL)
sfx(T(19) + .2, 'splash', .6); sfx(at(19, 'professor'), 'reveal', .8)
@scene(20, 21, 'cut')
def c20(c, t): q = at(20, 'your', 1) - .1; c.move(U(t, T(20), T(21)), (960, 520, 1.3), (960, 460, 1.6)); isl(c, blur=2); teen(c, 3, 960); c.glow(960, 440, 260, (90, 255, 130), .35); c.text('JACKET: RIP', 1470, 260, 96, q, None, col=YEL)
sfx(at(20, 'wide'), 'pop', .7); sfx(at(20, 'gives'), 'snap', 1.2)
@scene(21, 22, 'cut', walk=(1.05, 340))
def c21(c, t): q = at(21, 'then') - .1; c.cam(960, 640, 1.12); B = sea(c); swim(c, 's35swim2', 960, 820, 1.05); water(c, B); spl(c, 1200); c.text('45' if t < q else '40', 440, 280, 270, T(21) if t < q else q, None, col=YEL if t < q else GRN, anim='slam')
every(T(21), T(22), .52, 'splash', .5); sfx(T(21) + .05, 'slam', .7); sfx(at(21, 'then'), 'slam', .8)
# ================= YEAR 4 =================
card(T(22), 'YEAR 4', 'THE STOPWATCH', 1.6)
@scene(22, 23, 'whip')
def d22(c, t): q = at(22, 'he') - .1; c.move(U(t, T(22), T(23)), (960, 580, 1.05), (960, 600, 1.2)); isl(c); c.spr('people30', 4, 1080, G - 20, 760, flip=True, **c.breathe()); teen(c, 0, lerp(160, 520, U(t, q, T(23)))) if t > q else None; pic(c, 'props37', 0, 1560, 620, 260, rot=6 * math.sin(t * 4)) if at(22, 'stopwatch') - .1 < t < q else None
K.ANCH.update(props37='mid'); sfx(at(22, 'stopwatch'), 'click', 1.); sfx(at(22, 'out'), 'splash', .8)
@scene(23, 24, 'cut')
def d23(c, t): a, b = at(23, 'you', 1) - .1, at(23, 'you', 2) - .1; c.move(U(t, T(23), T(24)), (900, 600, 1.15), (900, 560, 1.35)); isl(c); pr(c, 0, 330, G - 10, 230); teen(c, 0 if t < b else 1, 760); c.spr('people30', 4, 1500, G - 20, 820, flip=True); say(c, 'GOOD MORNING.', 1130, 320, b, None, size=58, col=(200, 140, 20))
sfx(T(23) + .3, 'thud', .7); sfx(at(23, 'you', 1), 'splash', .5); sfx(at(23, 'good'), 'pop', .6)
@scene(24, 25, 'cut')
def d24(c, t): q = at(24, 'twenty') - .1; c.move(U(t, T(24), T(25)), (960, 540, 1.1), (960, 540, 1.25)); isl(c, blur=6); pic(c, 'props37', 0, 960, 900, 720 if False else 640, rot=2 * math.sin(t * 5)); c.text('29 MIN', 960, 480, 220, q, None, col=YEL, anim='slam')
every(T(24), at(24, 'twenty'), .25, 'tick', .8); sfx(at(24, 'twenty'), 'boom', 1.)
@scene(25, 26, 'cut')
def d25(c, t): a = at(25, 'warm') - .1; c.move(U(t, T(25), T(26)), (1100, 560, 1.2), (1200, 500, 1.5)); isl(c, blur=1); c.spr('people30', 4, 1200, G - 20, 820, **c.breathe()); [c.text(s, 560, 230 + 135 * i, z, q, None, col=(YEL, WHT, GRN)[i]) for i, (s, z, q) in enumerate((('A TEAM', 120, at(25, 'team') - .1), ('A REAL POOL', 100, at(25, 'real') - .1), ('WARM WATER', 110, a)))]
[sfx(at(25, w), 'pop', .8) for w in ('team', 'real')]; sfx(at(25, 'warm'), 'magic', .8)
@scene(26, 27, 'cut')
def d26(c, t): q = at(26, 'warm') - .1; c.move(U(t, T(26), T(27)), (960, 560, 1.2), (960, 480, 1.6)); isl(c, (1.05, .9, .8), 2); c.tint = SUNSET; teen(c, 3, 900); c.text('WARM... WATER...', 1400, 260, 80, q, None, col=(170, 220, 255), anim='fade')
sfx(at(26, 'warm'), 'magic', .5); every(T(26), T(27), .7, 'clock', .5)
@scene(27, 28, 'cut')
def d27(c, t):
    a, b, d = at(27, 'so') - .1, at(27, 'maybe') - .1, at(27, "i've") - .1
    if t < a: c.pan = 220 * t; c.cam(960, 640, 1.08); B = sea(c); swim(c, 's35swim2', 1400, 560, 1.2); [swim(c, 's35swim', 1000 - 260 * i, 330, 1.2, WY, .2 * i) for i in range(4)]; water(c, B, WY, 9); c.text('SOMEBODY IN FRONT', 960, 200, 96, at(27, 'somebody') - .1, None, col=YEL)
    else: c.pan = 0; c.move(U(t, a, T(28)), (900, 560, 1.15), (860, 540, 1.35)); isl(c); teen(c, 1, 700); c.spr('people30', 4, 1500, G - 20, 820, flip=True); say(c, 'MAYBE NEXT YEAR.', 1130, 300, b, d, size=56, col=(200, 140, 20)); say(c, "I'VE GOT A CLASS\nTO GET TO.", 1130, 300, d, None, size=56, col=(200, 140, 20))
every(T(27), at(27, 'so'), .6, 'splash', .35); sfx(at(27, 'maybe'), 'reveal', .7); sfx(at(27, "i've"), 'love', .7)
# ================= YEAR 6 =================
card(T(28), 'YEAR 6', 'THE LAST WEEK', 1.6)
@scene(28, 29, 'whip', walk=(.95, 400))
def e28(c, t): c.cam(960, 640, 1.12); B = sea(c); swim(c, 's35swim2', 960, 860, .95); water(c, B); spl(c, 1210, WY, 12); c.text('24 MIN', 440, 270, 180, at(28, 'twenty') - .1, None, col=GRN, anim='slam')
every(T(28), T(29), .47, 'splash', .5); sfx(at(28, 'twenty'), 'slam', .9)
@scene(29, 30, 'cut')
def e29(c, t): c.move(U(t, T(29), T(30)), (960, 560, 1.0), (960, 440, 1.25)); isl(c, (.55, .85, .6)); c.tint = (.65, .9, .7); teen(c, 3, 960, 560)
sfx(T(29), 'low', 1.); sfx(at(29, 'green'), 'thunder', .6)
@scene(30, 31, 'cut')
def e30(c, t):
    q = at(30, 'she') - .1
    if t < q: c.move(U(t, T(30), q), (960, 560, 1.15), (960, 460, 1.6)); pier(c, (.8, .95, .85)); mar(c, 2, 960, 790)
    else: c.move(U(t, q, T(31)), (960, 560, 1.05), (900, 580, 1.2)); pier(c, blur=6); arm(c, 'Not today.', at(30, 'not') - .3)
sfx(at(30, 'smells'), 'mystery', .7); sfx(at(30, 'she'), 'scribble', .9); sfx(at(30, 'not'), 'scribble', 1.)
@scene(31, 32, 'cut')
def e31(c, t): q = at(31, 'metal') - .1; c.shake(q, 16, .6); c.move(U(t, T(31), T(32)), (960, 520, 1.3), (960, 440, 1.7)); pier(c, dark=.1); teen(c, 3, 960); wx(c, (at(31, 'thunder'),), 130); c.text('METAL.', 460, 300, 170, q, None, col=YEL, anim='slam')
sfx(T(31), 'mystery', .6); sfx(at(31, 'metal') - .1, 'crash', 1.1); sfx(at(31, 'metal'), 'creak', 1.2); sfx(T(31), f'rain:{T(43) - T(31):.0f}', .7)
_32 = [T(32), at(32, "it's") - .1, at(32, 'and', 1) - .1]
@scene(32, 33, 'cut')
def e32(c, t):
    b = at(32, 'and') - .1; b = [i for i, w in enumerate(PW[32]) if _nm_(w[0]) == 'and'][-1]; b = PW[32][b][1] - .1; c.move(U(t, T(32), b) if t < b else U(t, b, T(33)), (960, 600, 1.0), (1000, 640, 1.25)); B = sea(c, 1); (pr(c, 2, lerp(500, 1000, U(t, T(32), b)), WY + 60, 360, rot=4 * math.sin(t * 2)) if t < b else pr(c, 3, 1040, WY + 110, 600)); water(c, B, WY + 20, 26, 4.); wx(c, (b,)); [c.text(s, 420, 200 + 120 * i, 84, at(32, w) - .1, b, col=(WHT, YEL, GRN)[i]) for i, (s, w) in enumerate((('1 MAYOR', 'mayor'), ('1 BAND', 'band'), ('1 CAKE', 'cake')))]; c.text('BETWEEN THE TEETH', 960, 170, 100, at(32, 'between') - .1, None, col=YEL)
def _nm_(s): return re.sub(r"[^a-z']", '', s.lower())
words_sfx(32, ['mayor', 'band', 'cake']); sfx(at(32, 'lying'), 'crash', 1.); sfx(at(32, 'lying') + .3, 'thunder', .8)
@scene(33, 34, 'cut')
def e33(c, t): a, b, d = at(33, 'the', 1) - .1, at(33, 'nineteen') - .1, T(34); c.move(U(t, T(33), T(34)), (960, 640, 1.05), (900, 660, 1.2)); B = sea(c, 1); pr(c, 3, 1600, WY + 60, 380); vests(c, drift=-60 * (t - T(33)) if t > b else 0, h=300); water(c, B, WY, 26, 4.); wx(c, (b,)); c.text('RESCUE: 40 MIN', 960, 170, 104, T(33) + .3, a, col=WHT); c.text('WATER: 52°F' if False else 'WATER: 52 F', 960, 170, 120, a, b, col=(150, 210, 255)); c.text('19 PEOPLE', 960, 170, 150, b, None, col=YEL, anim='slam')
sfx(T(33) + .3, 'pop', .7); sfx(at(33, 'the', 1), 'low', .8); sfx(at(33, 'nineteen'), 'boom', 1.)
@scene(34, 35, 'cut')
def e34(c, t): q = at(34, 'you') - .1; c.move(U(t, T(34), T(35)), (960, 600, 1.0), (960, 600, 1.05)) if t < q else c.move(U(t, q, T(35)), (960, 560, 1.2), (960, 480, 1.6)); (mapb(c, t) if t < q else (pier(c, dark=.1), teen(c, 6, 960), wx(c, (), 150))); c.text('OF COURSE.', 1450, 270, 100, at(34, 'of') - .1, q, col=YEL)
def mapb(c, t):
    B = sea(c, 1); pr(c, 6, 620, WY + 130, 240); pr(c, 3, 1500, WY + 90, 420); [cv2.arrowedLine(c.cv, (int(1200 - 230 * j + 30 * math.sin(t * 5)), 560 + 24 * j), (int(1020 - 230 * j + 30 * math.sin(t * 5)), 570 + 24 * j), (120, 230, 255), 16, cv2.LINE_AA, tipLength=.35) for j in range(3)]; vests(c, xs=((1, 1100), (4, 1260)), h=230, drift=-50 * (t - T(34))); water(c, B, WY, 20, 4.); wx(c, (), 150)
sfx(at(34, 'left'), 'whoosh', .7); sfx(at(34, 'you'), 'reveal', .8)
@scene(35, 36, 'cut')
def e35(c, t): q = at(35, 'you', 1) - .1; c.move(U(t, T(35), T(36)), (960, 520, 1.3), (960, 420, 1.8)); pier(c, dark=.1); teen(c, 3, 960); wx(c, (), 130); c.text('THINK FIRST', 460, 280, 100, q, None, col=GRN)
sfx(at(35, 'you', 1), 'heart', 1.2); sfx(at(35, 'you', 1) + .8, 'heart', 1.2)
@scene(36, 37, 'cut')
def e36(c, t):
    a, b = at(36, 'you', 1) - .1, at(36, 'and') - .1; c.move(U(t, T(36), T(37)), (960, 620, 1.05), (960, 640, 1.2)); pier(c); teen(c, 2 if t < b else 2, 420, 620)
    n = min(9, 1 + int((t - T(36)) / .16)); [pr(c, 0, 760 + 118 * i, G - 20, 170) for i in range(n)]; [rope(c, 760 + 118 * i, G - 110, 878 + 118 * i, G - 110, 34) for i in range(min(8, int(max(0, t - a) / .2)))] if t > a else None; wx(c, (), 140); c.text('9 BARRELS', 960, 170, 110, T(36) + .1, a, col=YEL); c.text('1 ROPE', 960, 170, 120, a, b, col=YEL); c.text('1 ISLAND', 960, 170, 130, b, None, col=GRN)
every(T(36), T(36) + 1.4, .16, 'knock', .6); sfx(at(36, 'you', 1), 'creak', .7); sfx(at(36, 'and'), 'thud', .8)
@scene(37, 38, 'whip')
def e37(c, t):
    a, b, d = at(37, 'not') - .1, at(37, 'to', 1) - .1, at(37, 'because') - .1; c.pan = 330 * (t - T(37)); c.cam(960, 640, lerp(1.1, 1.0, U(t, T(37), T(38)))); B = sea(c, 1); c.pan = 0; x = 900; [barrel(c, x - 380 - 120 * i, 110, WY + 10, i) for i in range(6)]; rope(c, x - 300, WY + 16, -200, WY + 26, 10); swim(c, 's35swim2', x, 780, .95); (pr(c, 6, lerp(2100, 1480, U(t, d, T(38))), WY + 130, 300) if t > d else None); water(c, B, WY, 24, 4.); spl(c, x + 240, WY, 14); wx(c, (d,)); c.text('THE SHIP', 960, 180, 110, a, b, col=WHT); (cv2.line(c.cv, (690, 200), (int(690 + 540 * U(t, a + .35, a + .6)), 150), (60, 50, 235), 22, cv2.LINE_AA) if a + .35 < t < b else None); c.text('THE 2 FLAT ROCKS', 960, 180, 110, b, d, col=GRN); c.text('IN 10 MINUTES', 960, 180, 110, d, None, col=YEL)
every(T(37), T(38), .47, 'splash', .7); sfx(at(37, 'not') + .3, 'whoosh', .8); sfx(at(37, 'to', 1), 'ding', .7)
@scene(38, 39, 'cut')
def e38(c, t): a, b = at(38, "you") - .1, at(38, 'long') - .1; c.pan = 300 * (t - T(38)); u = math.sin(t * 1.7); c.cam(960, 600 + 26 * u, 1.15); B = sea(c, 1); y = WY + 70 * u; swim(c, 's35swim2', 960, 820, 1.15 if t < b else 1.5, y); water(c, B, y, 60, 1.7); spl(c, 1190, y, 16); wx(c, (T(38) + .2,)); c.text('LONG.', 460, 250, 140, b, at(38, 'slow') - .1, col=GRN); c.text('SLOW.', 460, 250, 140, at(38, 'slow') - .1, None, col=GRN)
every(T(38), T(39), .6, 'splash', .8); sfx(T(38) + .3, 'thunder', .8); sfx(at(38, 'waves'), 'boom', .7)
_39 = [T(39), at(39, 'the', 1) - .1, at(39, 'the', 2) - .1]
@scene(39, 40, 'cut')
def e39(c, t):
    k = max(i for i in range(3) if t >= _39[i]); c.move(U(t, T(39), T(40)), (960, 640, 1.15), (960, 660, 1.3)); B = sea(c, 1); c.fr(sheet('t35act').fr[4], 480, WY + 90 + 14 * math.sin(t * 2.5), .95); [(c.fr(sheet('vest35').fr[n], 980 + 300 * i, WY + 130 + 12 * math.sin(t * 2 + i), .42), barrel(c, 860 + 300 * i, 170, WY + 20, i)) for i, n in enumerate((0, 5, 6)) if i <= k]; water(c, B, WY + 26, 20, 4.); wx(c, (), 170); c.text(f'{k + 1}/19', 960, 210, 200, _39[k], None, col=YEL, anim='slam')
[sfx(q, 'splash', 1.) for q in _39]; [sfx(q + .1, 'thud', .7) for q in _39]
@scene(40, 41, 'cut')
def e40(c, t):
    q = at(40, 'and', 2) - .1; u = (t - T(40)); c.move(U(t, T(40), T(41)), (960, 600, 1.05), (960, 640, 1.25)); c.tremble(3 if t > q else 0); pier(c, dark=.05); fr = (0, 1, 3, 5, 3, 1) if t > q else (0, 1); f = sheet('kids35').fr[fr[int(t / .32) % len(fr)]]; k = 1650 / f.w; c.shadow(960, G - 20, 1500); c.fr(f, 960 - (30 * U(t % .96, 0, .5) if t > q else 0), G - 20, k); rope(c, -100, G - 330, 160, G - 332, 4) if False else None; wx(c, (), 170); c.text('8 KIDS', 960, 190, 130, at(40, 'eight') - .1, q, col=YEL); c.text('PULL!', 960, 200, 200, q, None, col=GRN, anim='slam')
sfx(at(40, 'eight'), 'pop', .8); every(at(40, 'and', 2), T(41) - .2, .5, 'strain', .4); sfx(at(40, 'pull'), 'boom', .9)
@scene(41, 42, 'cut')
def e41(c, t): a, b, d, e = at(41, 'you') - .1, at(41, 'i') - .1, at(41, "i'm") - .1, at(41, 'i', 2) - .1; c.move(U(t, T(41), T(42)), (1000, 640, 1.2), (1100, 620, 1.45)); B = sea(c, 1); c.fr(sheet('mayor35').fr[2 if t < a else 3], 1250, WY + (190 if t < a else 185) + 14 * math.sin(t * 2.3), .85 if t < a else 1.0); c.fr(sheet('t35act').fr[4], 660, WY + 90 + 14 * math.sin(t * 2.5), .95) if t > a - .6 else None; water(c, B, WY + 30, 20, 4.); wx(c, (), 170); c.text('THE CAKE: DRY', 480, 220, 90, at(41, 'cake') - .1, a, col=YEL); say(c, 'I SAID NEXT YEAR.', 760, 170, b, d, size=74); say(c, "I'M SO SORRY.", 760, 170, d, e, size=84); say(c, 'I SAID IT EVERY YEAR.', 760, 170, e, None, size=70)
sfx(at(41, 'cake'), 'pop', .8); sfx(at(41, 'you'), 'splash', .7); sfx(at(41, "i'm"), 'sad', .8)
@scene(42, 43, 'cut')
def e42(c, t): q = at(42, 'kick') - .1; b = at(42, "we've") - .1; d = at(42, 'long') - .1; c.pan = 90 * t if t > q else 0; c.move(U(t, T(42), T(43)), (960, 640, 1.1), (960, 640, 1.25)); B = sea(c, 1, (1.2, 1.1, 1.1)); c.tint = (.75, .78, .98); swim(c, 's35swim2', 1240, 640, 1.4); c.fr(sheet('mayor35').fr[3], 680, WY + 150 + 12 * math.sin(t * 2.3), .85); water(c, B, WY + 14, 18, 3.4); wx(c, (), 110); say(c, 'KICK, SIR.', 960, 170, q, b, size=96, col=(200, 140, 20)); say(c, "WE'VE GOT YOU.", 960, 170, b, d, size=90, col=(200, 140, 20)); say(c, 'LONG. AND SLOW.', 960, 170, d, None, size=90, col=(200, 140, 20))
every(at(42, 'kick'), T(43), .7, 'splash', .6); sfx(at(42, "we've"), 'reveal', .7)
@scene(43, 44, 'whip')
def e43(c, t):
    a, b, d = at(43, 'nineteen', 1) - .1, at(43, 'when') - .1, at(43, 'and') - .1; c.move(U(t, T(43), T(44)), (960, 600, 1.0), (960, 640, 1.25)); isl(c, (1.05, .92, .84)); c.tint = SUNSET
    if t < b: vk = ((0, 260), (1, 520), (2, 780), (3, 1040), (4, 1300), (5, 1560)); [c.fr(sheet('vest35').fr[n], x, G + 40, .62) for n, x in vk]; c.text('19' if t < a else '19 / 19', 960, 200, 220, T(43) + .05 if t < a else a, None, col=YEL if t < a else GRN, anim='slam')
    else: may(c, 4, 460, 520); teen(c, 7, 900, 500); mar(c, 7, 1420, 760); (pr(c, 5, 660 if False else 1160, G - 10, 200)); c.text('CAKE: SALTY', 960, 190, 110, d + .3, None, col=YEL)
sfx(T(43) + .05, 'slam', .9); sfx(at(43, 'nineteen', 1), 'boom', .8); sfx(at(43, 'nineteen', 1) + .1, 'clap', 1.); sfx(at(43, 'when'), 'love', .9); sfx(at(43, 'tastes'), 'pop', .6)
# ================= SUMMER =================
card(T(44), 'SUMMER', 'THE NEW BOAT', 1.5)
@scene(44, 45, 'whip')
def f44(c, t): q = at(44, 'and') - .1; c.move(U(t, T(44), T(45)), (960, 600, 1.05), (960, 620, 1.2)); (isl(c), may(c, 5, 960, 760)) if t < q else None; (lambda B: (pr(c, 2, 960, WY + 60 + 8 * math.sin(t * 2), 440, rot=1.2 * math.sin(t * 1.7)), water(c, B, WY + 16, 9, 2.)))(sea(c)) if t >= q else None; c.text('IT FLOATS!', 960, 200, 130, at(44, 'floats') - .2, None, col=GRN)
sfx(at(44, 'pier') - .1, 'snap', .7); sfx(at(44, 'floats'), 'clap', .9)
@scene(45, 46, 'cut')
def f45(c, t):
    q = at(45, 'it', 1) - .1; b = at(45, 'marta') - .15; c.move(U(t, T(45), T(46)), (960, 640, 1.2), (900, 660, 1.5)); B = sea(c); y = WY + 60 + 8 * math.sin(t * 2); pr(c, 2, 960, y, 560, rot=1.2 * math.sin(t * 1.7)); (c.fr(text_fr('MARTA', int(84 * c.z), (150, 70, 30), 0, F_TITLE, None), *c.P(900, y - 130), 1, rot=1.2 * math.sin(t * 1.7), world=False) if t > b else None); water(c, B, WY + 16, 9, 2.); mar(c, 7, 1560, 560, WY + 300) if False else None; c.text('NOT THE MAYOR', 520, 130, 84, at(45, 'not') - .1, b, col=WHT)
sfx(at(45, 'not'), 'pop', .6); sfx(at(45, 'marta'), 'love', 1.)
@scene(46, 47, 'cut')
def f46(c, t): q = [at(46, w) - .1 for w in ('warm', 'dry', 'full')]; c.move(U(t, T(46), T(47)), (960, 620, 1.0), (960, 620, 1.12)); B = sea(c, 0, (1.06, .95, .86)); c.tint = SUNSET; pr(c, 2, lerp(700, 1150, U(t, T(46), T(47))), WY + 60 + 6 * math.sin(t * 2), 330); pr(c, 4, 420, WY + 90 + 10 * math.sin(t * 2.2), 230); water(c, B, WY + 16, 9, 2.); [c.text(s, 560 + 400 * i, 210, 110, q[i], None, col=(YEL, WHT, GRN)[i]) for i, s in enumerate(('WARM', 'DRY', 'FULL'))]
[sfx(at(46, w), 'pop', .8) for w in ('warm', 'dry', 'full')]; sfx(T(46) + .1, 'bell', .4)
# ================= HONEST =================
card(T(47), 'HONEST', 'PART', 1.4)
@scene(47, 48, 'whip')
def z47(c, t): q = at(47, 'cold') - .1; c.move(U(t, T(47), T(48)), (960, 560, 1.1), (960, 540, 1.3)); pier(c); teen(c, 1, 760); c.text("DON'T TRY THIS", 1380, 260, 92, at(47, "don't") - .1, None, col=WHT, box=(200, 30, 45), anim='slam'); c.text('COLD + CURRENTS\n= DANGER', 1380, 450, 76, q, None, col=YEL)
sfx(at(47, "don't"), 'slam', .9); sfx(at(47, 'cold'), 'low', .9)
_48 = [at(48, 'learn') - .1, at(48, 'never') - .1, at(48, 'look') - .1, at(48, 'throw') - .1]
@scene(48, 49, 'cut')
def z48(c, t): c.move(U(t, T(48), T(49)), (960, 580, 1.05), (960, 570, 1.15)); isl(c); mar(c, 4 if t < at(48, "don't") - .1 else 6, 420, 780); [c.text(s, 1270, 230 + 130 * i, 84, q, None, col=(YEL, WHT, GRN, YEL)[i]) for i, (s, q) in enumerate(zip(('1. FLOAT FIRST', '2. NEVER ALONE', '3. LOOK BEFORE YOU GO', '4. THROW. DO NOT JUMP.'), _48))]
[sfx(q, 'pop', .9) for q in _48]
@scene(49, 50, 'cut', walk=(1.2, 280))
def z49(c, t): c.cam(960, 640, 1.12); B = sea(c); swim(c, 's35swim2', 960, 820, 1.2); water(c, B); spl(c, 1200); c.text('CAN SAVE YOUR LIFE', 960, 200, 110, at(49, 'save') - .3, None, col=GRN)
every(T(49), T(50), .6, 'splash', .4); sfx(at(49, 'save'), 'reveal', .7)
_50 = [at(50, 'whole') - .1, at(50, 'four') - .1, at(50, 'rest') - .1, at(50, 'add') - .1]
@scene(50, 51, 'cut', walk=(1.2, 280))
def z50(c, t): c.cam(960, 640, 1.05); B = sea(c); swim(c, 's35swim2', 960, 700, 1.2, WY + 40); c.glow(960, WY + 10, 300, (90, 255, 130), .3) if t > _50[0] and t < _50[1] else None; water(c, B, WY + 40); [c.text(s, (480, 1420)[i % 2], (200, 200, 340, 340)[i], 84, q, None, col=(GRN, YEL, WHT, GRN)[i]) for i, (s, q) in enumerate(zip(('WHOLE BODY', '4 SHORT LAPS', 'REST BETWEEN', '+1 EVERY WEEK'), _50))]
[sfx(q, 'pop', .8) for q in _50]
@scene(51, 52, 'cut')
def z51(c, t):
    q = at(51, 'is') - .1
    def L(c): c.cam(960, 640, 1); c.pan = 330 * t; B = sea(c); swim(c, 's35swim2', 480, 560, 1.5); water(c, B); c.pan = 0
    def R(c): c.cam(960, 640, 1); c.pan = 0; B = sea(c, 0, (.85, .85, .9)); c.fr(sheet('s35act').fr[6], 1440, WY + 400 + 20 * math.sin(t * 7), .85, rot=9 * math.sin(t * 6)); water(c, B, WY, 24, 5.); spl(c, 1440, WY, 16, 1.8)
    split(c, L, R, 960); c.text('LONG + SLOW', 470, 200, 100, at(51, 'long') - .1, None, col=GRN); c.text('SHORT + ANGRY', 1450, 200, 92, at(51, 'short') - .1, None, col=WHT)
sfx(at(51, 'long'), 'ding', .7); sfx(at(51, 'short'), 'thud', .7)
_ze = at(52, 'professor') - .1
@scene(52, NP, 'cut')
def z52(c, t):
    a, b, d = at(52, 'if') - .1, at(52, 'and') - .1, at(52, 'and', 1) - .1
    if t < _ze: c.move(U(t, T(52), _ze), (960, 580, 1.05), (960, 570, 1.18)); isl(c); teen(c, 0, 640); (may(c, 6, 1480, 740) if b < t < d else None); c.text('CAN YOU SWIM?', 1330, 250, 110, T(52) + .3, a, col=YEL); c.text('WRITE: THIS YEAR', 1330, 250, 96, a, b, col=GRN); c.text("DON'T BE A MAYOR", 1330, 150, 84, b, d, col=YEL); c.text('SUBSCRIBE', 1330, 250, 130, d, None, col=GRN)
    else: c.move(U(t, _ze, DUR), (960, 640, 1.1), (960, 640, 1.3)); B = sea(c); pr(c, 4, 960, WY + 90 + 12 * math.sin(t * 2.2), 420, rot=4 * math.sin(t * 2.4)); water(c, B, WY + 10, 9); say(c, 'HI.', 1330, 330, _ze + .2, None, size=130)
sfx(at(52, 'if'), 'pop', .7); sfx(at(52, 'subscribe'), 'ding', .8); sfx(_ze, 'splash', .7); sfx(_ze + .2, 'reveal', .8)
MUSIC = [(0, T(3), 122, 'maj', 'up'), (T(3), T(5), 110, 'am', 'build'), (T(5), T(9), 112, 'maj', 'warm'), (T(9), T(15), 116, 'maj', 'warm'), (T(15), T(17), 92, 'maj', 'love'), (T(17), T(22), 126, 'maj', 'up'), (T(22), T(26), 112, 'maj', 'warm'), (T(26), T(28), 88, 'maj', 'love'), (T(28), T(29), 126, 'maj', 'up'), (T(29), T(31), 84, 'am', 'mystery'), (T(31), T(35), 124, 'am', 'build'), (T(36), T(41), 134, 'am', 'epic'), (T(41), T(43), 100, 'maj', 'warm'), (T(43), T(47), 104, 'maj', 'love'), (T(47), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
