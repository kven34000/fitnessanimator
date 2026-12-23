# NeonFit 32 - What If You Lifted a Baby Cow Every Day Until It Became a Giant Bull?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(f32calf='mid', f32mid='mid', f32act='mid', milo32='mid', uncle32='feet', river32='mid', props32='mid')
K.REFH.update(f32calf=866, f32mid=822, f32act=850, milo32=480)
MORN = (1.05, .97, .86); NT = (.52, .56, .84); STORM = (.6, .64, .9)
def barn(c, night=0, blur=0): c.bg('barn32', tint=(.5, .46, .6) if night else None, blur=blur); c.tint = (.72, .64, .72) if night else MORN
def farm(c, tint=None, blur=0): c.bg('farm32', tint=tint, blur=blur); c.tint = WARM
def boy(c, i, x, h=800, y=G - 10, **k): c.spr('f32act', i, x, y, h, **{**c.breathe(), **k})
def calf(c, i, x, h=800, y=G - 10, **k): c.spr('f32calf', i, x, y, h, **{**c.breathe(.005), **k})
def mid(c, i, x, h=800, y=G - 10, **k): c.spr('f32mid', i, x, y, h, **{**c.breathe(.005), **k})
def milo(c, i, x, h=430, y=G - 10, **k): c.spr('milo32', i, x, y, h, sh_w=h * 1.1, **{**c.breathe(.006), **k})
def unc(c, i, x, h=820, y=G - 10, **k): c.spr('uncle32', i, x, y, h, **{**c.breathe(), **k})
def lift(c, n, seq, x, h, t0, d, y=G - 10): i = min(len(seq) - 1, max(0, int((c.t - t0) / d * len(seq)))); c.spr(n, seq[i], x, y, h, sh_w=h * .55, **c.breathe(.005, 4))
def carry(c, n, x, h, t0, cy=1.0, y=G - 10): st = sheet(n); f = ((5, 4, 6, 4) if n == 'f32calf' else (4, 3, 5, 3))[int(((c.t - t0) / cy % 1) * 4)]; c.spr(n, f, x, y - 7 * abs(math.sin((c.t - t0) * 2 * math.pi / cy)), h, sh_w=h * .55)
def water(c, B, y, amp=16):
    """muddy flood water in front of everybody: the clean picture below a moving wave line"""
    Y = int(c.P(0, y)[1]); xs = np.arange(0, W + 40, 40); ys = Y + amp * c.z * np.sin(xs * .012 + c.t * 3.2) + amp * .5 * np.sin(xs * .031 - c.t * 4.1); m = np.zeros((H, W), np.uint8); p = np.array([[0, H]] + [[int(a), int(b)] for a, b in zip(xs, ys)] + [[W, H]], np.int32); cv2.fillPoly(m, [p], 255, cv2.LINE_AA); D = cv2.convertScaleAbs(B, alpha=.9); cv2.copyTo(D, m, c.cv); cv2.polylines(c.cv, [p[1:-1]], False, (190, 200, 205), max(3, int(6 * c.z)), cv2.LINE_AA)
def river(c, dark=0.): c.bg('river32bg', dark=dark); c.tint = STORM; return c.cv.copy()
def wx(c, bolts=(), n=200): rain(c, n, .3, 46, -20); [lightning(c, b) for b in bolts]
def sun(c): c.glow(960, 420, 520, (255, 225, 150), .25)
# ---------- DAY / MILO ----------
YK = [(T(8), 1, 70), (T(10), 30, 120), (T(13), 70, 200), (T(18), 100, 260), (T(23), 101, 262), (at(25, 'day') - .1, 110, 280), (at(25, 'day', 1) - .1, 120, 300), (T(26), 131, 325)]
HON = [(T(8), T(9)), (T(10) + 1.8, T(13)), (T(13) + 1.8, T(16)), (T(18) + 1.8, T(21)), (T(23) + 1.8, T(26)), (T(26) + .1, T(28))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    d, n = [(d, n) for q, d, n in YK if t >= q][-1]; x = 1920 - 540; box(c, x, 36, 500, 150); label(c, f'DAY {d}', x + 255, 84, 62, YEL); label(c, f'MILO: {n} LB', x + 255, 146, 52, GRN if d < 131 else RED)
kit.OVER.append(hud)
# ================= HOOK =================
_u = at(0, 'until') - .1
@scene(0, 1)
def h0(c, t):
    if t < _u: c.move(U(t, 0, _u), (960, 580, 1.05), (960, 600, 1.2)); barn(c); sun(c); k = int(t / .62) % 2; calf(c, 1 if k else 4, 960, 820); c.text('LIFT IT', 440, 220, 140, at(0, 'lifted') - .1, None, col=YEL, anim='slam'); c.text('EVERY DAY', 440, 360, 110, at(0, 'every') - .1, None)
    else: u = U(t, _u, _u + .5); c.move(U(t, _u, T(1)), (960, 560, 1.0), (960, 520, 1.12)); farm(c); boy(c, 1 if False else 6, 380, 640); milo(c, 7, 1150, lerp(430, 900, back(u)) * 480 / 665 * 1.0); c.text('GIANT BULL', 960, 150, 160, at(0, 'giant') - .15, None, col=YEL, anim='slam')
sfx(at(0, 'lifted'), 'slam', .9); sfx(at(0, 'every'), 'pop', .8); sfx(_u, 'riser', .5); sfx(at(0, 'giant'), 'boom', 1.1)
@scene(1, 2, 'cut')
def h1(c, t):
    q = at(1, 'twenty') - .1; b = at(1, 'his') - .1; c.move(U(t, T(1), T(2)), (960, 560, 1.05), (960, 540, 1.2)); c.bg('farm32', tint=(1.05, .85, .6), blur=4); c.tint = (.16, .12, .1); mid(c, 3, 960, 860); c.tint = (1, 1, 1); c.radial(960, 560, .25); c.text('2,500\nYEARS AGO', 450, 240, 120, q, b, col=YEL); c.text('MILO', 450, 260, 190, b, None, col=YEL, anim='slam')
sfx(T(1), 'gong', .6); sfx(at(1, 'his'), 'slam', .9)
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, 'day', 1) - .1
    def L(c): c.cam(960, 580, 1); barn(c); calf(c, 4, 470, 780)
    def R(c): c.cam(960, 580, 1); farm(c); mid(c, 3, 1430, 800); c.shake(q, 0, .1); sweat(c, 1400, 300)
    split(c, L, R, lerp(2100, 960, out3(U(t, q, q + .3)))); c.text('70 LB', 470, 120, 150, at(2, 'seventy') - .1, None, col=GRN, anim='slam'); c.text('250 LB', 1440, 110, 150, at(2, 'two') - .1, None, col=YEL, anim='slam')
sfx(at(2, 'seventy'), 'slam', .7); sfx(at(2, 'easy'), 'ding', .7); sfx(at(2, 'day', 1), 'whoosh', .6); sfx(at(2, 'two'), 'boom', .9)
@scene(3, 4, 'cut')
def h3(c, t): c.move(U(t, T(3), T(4)), (960, 640, 1.15), (980, 680, 1.4)); farm(c, (.7, .66, .8)); c.tint = (.78, .74, .86); mid(c, 6, 960, 800); c.text('STOP.', 440, 230, 170, at(3, 'stop') - .1, None, col=YEL, anim='slam')
sfx(at(3, 'stop'), 'drop', .9)
@scene(4, 5, 'cut')
def h4(c, t): c.move(U(t, T(4), T(5)), (1000, 700, 1.4), (1130, 640, 2.0)); farm(c, (.85, .8, .85)); milo(c, 6, 960, 560); c.text('?', 520, 300, 260, at(4, 'thinks') - .3, None, col=YEL)
sfx(T(4), 'mystery', .8)
# ================= DAY 1 =================
card(T(5), 'DAY 1', '4:00 AM', 1.6)
@scene(5, 6, 'whip')
def a5(c, t): a, b, d = at(5, "he's") - .1, at(5, "he's", 1) - .1, at(5, 'and') - .1; c.move(U(t, T(5), T(6)), (960, 640, 1.15), (960, 760, 1.7)); barn(c, 1); c.glow(1390, 300, 420, (255, 190, 90), .4 + .04 * math.sin(t * 7)); pic(c, 'props32', 7, 960, G + 10, 300); milo(c, 0, 960, 480 if False else 640, G - 60); [c.text(s, 430, 220, 130, q, e, col=col) for s, q, e, col in (('WET', a, b, WHT), ('ANGRY', b, d, YEL), ("CAN'T STAND", d, None, YEL))]
sfx(T(5), 'clock', .6); words_sfx(5, ["he's"]); sfx(at(5, "he's", 1), 'pop', .9); sfx(at(5, 'stand'), 'thud', .8)
@scene(6, 7, 'cut')
def a6(c, t): q = at(6, 'your') - .1; c.move(U(t, T(6), T(7)), (960, 620, 1.1), (1060, 520, 1.4)); barn(c, 1); c.glow(1390, 300, 420, (255, 190, 90), .4); milo(c, 0, 640, 560, G - 20); unc(c, 0 if t > q else 2, 1240, 830, flip=True); c.text('...', 700, 260, 170, at(6, 'says') - .1, None, col=YEL, anim='fade')
sfx(at(6, "doesn't"), 'low', .8); every(at(6, 'clock'), T(7), .5, 'clock', .8)
_a7 = [T(7), at(7, 'you') + .3, at(7, 'you', 1) - .1, at(7, 'he') - .1]
@scene(7, 8, 'cut')
def a7(c, t):
    if t < _a7[2]: c.move(U(t, T(7), _a7[2]), (960, 640, 1.15), (960, 580, 1.25)); barn(c, 1); c.glow(1390, 300, 420, (255, 190, 90), .4); lift(c, 'f32calf', (0, 0, 1, 1, 1, 2, 3, 4), 960, 800, T(7), _a7[2] - T(7)); c.text('1 ARM: CHEST', 440, 220, 80, at(7, 'chest') - .4, None, col=YEL); c.text('1 ARM: LEGS', 440, 330, 80, at(7, 'legs') - .4, None, col=GRN)
    elif t < _a7[3]: c.cam(960, 600, 1.12); farm(c, (.55, .55, .8)); c.tint = (.72, .7, .9); carry(c, 'f32calf', lerp(620, 1250, U(t, _a7[2], _a7[3])), 780, _a7[2])
    else: c.move(U(t, _a7[3], T(8)), (960, 480, 1.4), (980, 380, 1.9)); barn(c); sun(c); calf(c, 7, 960, 820); [c.text('z', 1300 + 60 * k, 330 - 60 * k, 70 + 14 * k, None, None, col=WHT, rot=8 * math.sin(t * 2 + k)) for k in range(3)] if t > at(7, 'sleep') - .3 else None
sfx(at(7, 'chest') - .3, 'pop', .7); sfx(at(7, 'legs') - .3, 'pop', .7); steps(_a7[2], _a7[3], .5); sfx(at(7, 'sleep'), 'love', .7)
@scene(8, 9, 'cut')
def a8(c, t): q = at(8, 'you') - .1; c.move(U(t, T(8), T(9)), (960, 460, 1.5), (980, 400, 1.7)); barn(c); sun(c); calf(c, 7, 960, 820); c.text('70 LB', 430, 330, 140, T(8) + .1, q, col=GRN); c.text('MILO', 430, 330, 160, q + .3, None, col=YEL, anim='slam')
sfx(T(8) + .1, 'pop', .8); sfx(at(8, 'milo'), 'slam', .8)
@scene(9, 10, 'cut')
def a9(c, t): a, b, d = at(9, 'he') - .1, at(9, 'he', 1) - .1, at(9, "he's", 1) - .1; c.move(U(t, T(9), T(10)), (900, 620, 1.1), (1060, 700, 1.6)); barn(c); sun(c); milo(c, 1, 1120, 390, flip=True); boy(c, 6, 560, 800); c.text('ARMS?', 1450, 280, 120, b, d, col=YEL); c.text('WAITING.', 1430, 280, 110, d, None, col=GRN)
sfx(T(9) + .1, 'warm', .5); sfx(at(9, 'he', 1), 'pop', .8); sfx(at(9, 'waiting'), 'love', .6)
# ================= DAY 30 =================
card(T(10), 'DAY 30', '120 POUNDS', 1.6)
@scene(10, 11, 'whip')
def b10(c, t): c.move(U(t, T(10), T(11)), (960, 640, 1.15), (1000, 700, 1.5)); barn(c); sun(c); milo(c, 2, 860, 440); c.shadow(1230, G - 5, 260); pic(c, 'props32', 6, 1230, G - 5 + 5 * math.sin(t * 14), 250); c.text('GLUG GLUG', 440, 240, 100, at(10, 'drinks') - .1, None, col=YEL, rot=-5)
sfx(at(10, 'drinks'), 'splash', .4); sfx(at(10, 'somebody'), 'pop', .5)
_b11 = [at(11, 'you') - .1, at(11, 'back') - .1, at(11, 'chest') - .1, at(11, 'hug') - .1, at(11, 'stand') - .1, at(11, 'ten') - .1, at(11, 'put') - .1]
@scene(11, 12, 'cut')
def b11(c, t):
    k = max([i for i in range(7) if t >= _b11[i]], default=-1); c.cam(960, 600, 1.08); farm(c)
    if k == 5: carry(c, 'f32calf', lerp(860, 1180, U(t, _b11[5], _b11[6])), 800, _b11[5], .8)
    else: c.act('f32calf', [(T(11), 0), (_b11[3], 1), (_b11[4], 2), (_b11[4] + .22, 3), (_b11[4] + .45, 4), (_b11[6], 1)], 860 if k < 6 else 1180, G - 10, 800)
    if k >= 0: c.text(('SQUAT', 'BACK STRAIGHT', 'CHEST UP', 'HUG CLOSE', 'STAND UP', f'STEP {min(10, 1 + int((t - _b11[5]) / max(.05, (_b11[6] - _b11[5]) / 10)))}', 'DOWN')[k], 440, 250, 92 if k == 1 else 110, _b11[k], None, col=GRN if k in (0, 2, 4, 6) else YEL)
    c.glow(840, 700, 200, (90, 255, 130), .4) if k in (1, 2) else None
[sfx(q, 'pop', .8) for q in _b11]; every(_b11[5], _b11[6], .16, 'step', .5)
@scene(12, 13, 'cut')
def b12(c, t):
    a, b = at(12, 'you') - .1, at(12, "that's") - .1; c.move(U(t, T(12), T(13)), (960, 560, 1.05), (960, 540, 1.15)); barn(c, blur=5); k = int((t - T(12)) / .55); box(c, 260, 330, 1400, 520, .72); n = min(14, k + 1)
    for i in range(n): h = 120 + 22 * i; cv2.rectangle(c.cv, (320 + 94 * i, 790 - h), (390 + 94 * i, 790), (90, 200, 255) if i < n - 1 else (90, 235, 100), -1)
    c.text('+2 LB A DAY', 960, 200, 120, T(12) + .1, a, col=YEL); c.text('FEELS LIKE: 0', 960, 200, 120, a, b, col=WHT); c.text("THAT'S THE TRICK", 960, 200, 110, b, None, col=GRN)
every(T(12), T(12) + 7.7, .55, 'pop', .35); sfx(at(12, "that's"), 'ding', .8)
# ================= DAY 70 =================
card(T(13), 'DAY 70', '200 POUNDS', 1.6)
@scene(13, 14, 'whip')
def d13(c, t): c.move(U(t, T(13), T(14)), (960, 600, 1.1), (900, 640, 1.3)); farm(c); boy(c, 6, 760, 820); milo(c, 3, 1300, 470, flip=True); c.glow(760, 830, 210, (90, 255, 130), .35 + .1 * math.sin(t * 6)) if t > at(13, 'legs') - .1 else None; c.text('PANTS: TOO SMALL', 1260, 340, 76, at(13, "don't") - .1, None, col=YEL)
sfx(at(13, 'fit'), 'snap', 1.)
@scene(14, 15, 'cut')
def d14(c, t): a, b = at(14, 'he', 1) - .1, at(14, 'it') - .1; c.move(U(t, T(14), T(15)), (960, 620, 1.12), (1010, 680, 1.4)); farm(c); milo(c, 3 if t < a else 5, 1000, 500); boy(c, 5 if t > b else 6, 500, 780); c.text('"I HELP!"', 1050, 330, 96, a, b, col=GRN); c.text("IT DOESN'T.", 1050, 330, 96, b, None, col=YEL)
sfx(at(14, 'he', 1), 'reveal', .7); sfx(at(14, "doesn't"), 'thud', .7)
@scene(15, 16, 'cut')
def d15(c, t): a, b = at(15, 'a') - .1, at(15, 'milo') - .1; c.move(U(t, T(15), T(16)), (960, 600, 1.05), (960, 660, 1.35)); farm(c); [c.spr('people31', n, x, G - 60, h) for n, x, h in ((5, 260, 760), (6, 480, 760), (7, 1640, 740))]; milo(c, 3 if t < b else 4, 960, 520, **(dict(sy=1 + .015 * math.sin(t * 14)) if t > b else {})); (pic(c, 'props32', 3, 1420, 700, 260, rot=6 * math.sin(t * 3)) if a < t < b else None); c.text('DELICIOUS.', 480, 200, 110, b + .3, None, col=YEL)
K.ANCH.update(people31='feet'); sfx(at(15, 'newspaper'), 'paper', 1.); sfx(at(15, 'eats'), 'paper', 1.2); sfx(at(15, 'eats') + .3, 'paper', 1.)
def chart(c, t, t0, t1, x0=470, y0=800, w=980, h=520, cross=False):   # paper with two hand drawn lines
    P = lambda u, v: (int(x0 + w * u), int(y0 - h * v)); cv2.rectangle(c.cv, (x0 - 90, y0 - h - 60), (x0 + w + 60, y0 + 60), (206, 232, 244), -1); cv2.line(c.cv, P(0, 0), P(1, 0), (60, 50, 50), 6, cv2.LINE_AA); cv2.line(c.cv, P(0, 0), P(0, 1), (60, 50, 50), 6, cv2.LINE_AA)
    A = lambda u: .12 + .82 * u; B = lambda u: .22 + .34 * (1 - math.exp(-2.6 * u)) / .93
    for f, col, q0, q1 in ((A, (60, 60, 220), t0, t0 + .7), (B, (200, 130, 40), t1, t1 + .7)):
        k = U(t, q0, q1); pts = [P(u / 40, f(u / 40) + .004 * math.sin(u)) for u in range(int(40 * k) + 1)]; (cv2.polylines(c.cv, [np.array(pts, np.int32)], False, col, 14, cv2.LINE_AA) if len(pts) > 1 else None)
    label(c, 'MILO', x0 + w - 60, y0 - h + 10, 60, (225, 60, 60)) if t > t0 + .6 else None; label(c, 'YOU', x0 + w - 60, y0 - int(h * .43), 60, (60, 130, 220)) if t > t1 + .6 else None
    if cross: u = min((abs(A(i / 200) - B(i / 200)), i) for i in range(60, 200))[1] / 200; p = P(u, A(u)); r = 60 + 8 * math.sin(t * 8); cv2.circle(c.cv, p, int(r), (40, 40, 230), 12, cv2.LINE_AA)
_16 = [at(16, 'in') - .1, at(16, 'in', 1) - .1, at(16, 'you', 1) - .1, at(16, 'that') - .1]
@scene(16, 17, 'cut')
def d16(c, t):
    if t < _16[2]: c.move(U(t, T(16), _16[2]), (960, 580, 1.15), (900, 540, 1.4)); barn(c, 1); c.glow(1390, 300, 420, (255, 190, 90), .4); boy(c, 3, 760, 820); c.text('1 MONTH: 260 LB', 1370, 260, 80, _16[0], None, col=YEL); c.text('1 YEAR: 900 LB', 1370, 400, 90, _16[1], None, col=RED if False else WHT)
    else: c.cam(960, 540, 1.1); barn(c, 1, blur=6); chart(c, t, _16[2] + .3, at(16, 'and', 1) - .1 if False else at(16, 'another') - .5)
sfx(_16[0], 'pop', .8); sfx(_16[1], 'slam', .8); sfx(_16[2] + .3, 'scribble', 1.); sfx(at(16, 'another') - .4, 'scribble', 1.); sfx(at(16, 'you', 3), 'low', .7)
@scene(17, 18, 'cut')
def d17(c, t): c.move(U(t, T(17), T(18)), (960, 540, 1.0), (960, 540, 1.0)); barn(c, 1, blur=6); chart(c, t, -9, -9, cross=t > at(17, 'cross') - .1)
sfx(at(17, 'cross'), 'low', 1.); sfx(at(17, 'where'), 'heart', 1.1)
# ================= DAY 100 =================
card(T(18), 'DAY 100', '260 POUNDS', 1.7)
@scene(18, 19, 'whip')
def e18(c, t): a, b, d = at(18, 'you') - .1, at(18, 'milo') - .1, at(18, "he's") - .1; c.move(U(t, T(18), T(19)), (960, 640, 1.08), (980, 700, 1.45)); farm(c); k = int((t - a) / .55); mid(c, 0 if t < a or t > b else (0, 1)[k % 2], 960, 800); c.text(f'TRY {min(3, 1 + max(0, k) // 2)}', 440, 240, 130, a, b, col=YEL); c.text('...', 440, 240, 200, d, None, col=WHT, anim='fade'); sweat(c, 820, 520) if a < t < b else None
sfx(at(18, 'you'), 'strain', .4); sfx(at(18, 'tries') + .3, 'thud', .6); every(at(18, "he's"), T(19), .8, 'heart', 1.)
_19 = [at(19, 'one') - .1, at(19, 'two') - .1, at(19, 'ten') - .1]
@scene(19, 20, 'cut')
def e19(c, t):
    c.cam(960, 600, 1.1); c.tremble(3); farm(c)
    if t < _19[0]: lift(c, 'f32mid', (1, 2, 2, 3), 800, 810, T(19), .7)
    else: carry(c, 'f32mid', lerp(800, 1100, U(t, _19[0], T(20))), 810, _19[0], .9)
    k = max([i for i in range(3) if t >= _19[i]], default=-1); c.text(('UP!', '1', '2', '10')[k + 1], 420, 260, 220, T(19) if k < 0 else _19[k], None, col=GRN if k in (-1, 2) else YEL, anim='slam')
sfx(T(19), 'strain', .6); [sfx(q, 'thud', .9) for q in _19]; sfx(_19[2], 'ding', .9)
@scene(20, 21, 'cut')
def e20(c, t): q = at(20, 'your') - .1; c.move(U(t, T(20), T(21)), (960, 600, 1.1), (1160, 520, 1.45)); farm(c); boy(c, 6, 420, 800); milo(c, 3, 820, 480); unc(c, 2 if t < q else 1, 1360, 830, flip=True); c.glow(1360, 400, 240, (255, 225, 140), .35) if t > q else None
sfx(at(20, 'hat'), 'reveal', .9); sfx(T(20) + .2, 'thud', .6)
def truck(c, x, h=480, y=G - 30): c.shadow(x, y, 900); pic(c, 'props32', 0, x, y, h)
@scene(21, 22, 'cut')
def e21(c, t): c.move(U(t, T(21), T(22)), (960, 580, 1.05), (1160, 660, 1.35)); farm(c, (.86, .62, .62)); c.tint = (.9, .7, .72); truck(c, 1200); milo(c, 6, 420, 430)
sfx(at(21, 'truck') - .2, 'engine', .7); sfx(at(21, 'truck'), 'low', 1.)
@scene(22, 23, 'cut')
def e22(c, t):
    a, b = at(22, 'a', 1) - .1 if False else at(22, 'costs') - .2, at(22, 'when') - .1; d = at(22, 'worth') - .2; c.move(U(t, T(22), T(23)), (960, 560, 1.1), (900, 500, 1.5)); farm(c, (.86, .62, .62)); c.tint = (.92, .74, .76); unc(c, 2, 760, 830); milo(c, 6, 1420, 440, G - 60) if t < b else None
    c.text('-$ EVERY DAY', 1340, 330, 84, a, d, col=YEL); c.text('+$ ONE DAY', 1340, 330, 92, d, b, col=GRN); say(c, "WHEN YOU CAN'T\nLIFT HIM ANYMORE...", 1390, 260, b, at(22, 'he', 0) - .1 if False else at(22, 'goes') - .25, size=62); say(c, 'HE GOES.', 1390, 260, at(22, 'goes') - .25, None, size=110)
sfx(at(22, 'costs'), 'pop', .6); sfx(at(22, 'worth'), 'coin', .7); sfx(at(22, 'goes'), 'boom', .9)
# ================= DAY 101 =================
card(T(23), 'DAY 101', 'NOT A GAME', 1.5)
@scene(23, 24, 'whip')
def f23(c, t): c.move(U(t, T(23), T(24)), (960, 540, 1.2), (960, 440, 1.7)); farm(c, (.95, .8, .75)); boy(c, 6, 960, 830)
sfx(T(23), 'boom', .7)
_24 = [T(24), at(24, 'squats') - .1, at(24, 'carries') - .1, at(24, 'you', 1) - .1]
@scene(24, 25, 'cut')
def f24(c, t):
    k = max(i for i in range(4) if t >= _24[i]); c.cam(960, 600, 1.12); barn(c) if k != 2 else farm(c); sun(c) if k != 2 else None
    if k <= 1: boy(c, int((t - T(24)) / .42) % 2, 960, 820)
    elif k == 2: boy(c, 2, lerp(620, 1300, U(t, _24[2], _24[3])), 820, G - 10 - 8 * abs(math.sin(t * 7)), rot=1.5 * math.sin(t * 7))
    else: boy(c, 4, 960, 830)
    c.text(('TWICE A DAY', 'BARREL SQUATS', 'MILK CAN CARRY', 'EGGS: 12')[k], 480, 220, 96, _24[k], None, col=(YEL, GRN, YEL, GRN)[k])
every(T(24), _24[2], .42, 'thud', .4); steps(_24[2], _24[3], .4); [sfx(q, 'pop', .7) for q in _24[1:]]
_25 = [T(25), at(25, 'up') - .15, at(25, 'day', 1) - .1, at(25, 'up', 1) - .15]
@scene(25, 26, 'cut')
def f25(c, t):
    k = max(i for i in range(4) if t >= _25[i]); c.cam(960, 600, 1.1 + .06 * (k > 1)); farm(c, (1.05, .95, .85) if k < 2 else None); lift(c, 'f32mid', (0,) if k in (0, 2) else (1, 2, 3), 960, 810, _25[k], .4); c.text(('280 LB', 'UP!', '300 LB', 'UP!')[k], 430, 260, 150 if k in (0, 2) else 230, _25[k] if k in (1, 3) else _25[k] + .4, None, col=YEL if k in (0, 2) else GRN, anim='slam')
[sfx(_25[k], 'strain' if False else 'slam', .8) for k in (1, 3)]; sfx(at(25, 'two'), 'pop', .6); sfx(at(25, 'three'), 'pop', .6)
@scene(26, 27, 'cut')
def f26(c, t): c.move(U(t, T(26), T(27)), (960, 580, 1.05), (1060, 640, 1.35)); farm(c, (.8, .78, .9)); c.tint = (.86, .84, .95); milo(c, 3, 1160, 560, flip=True); boy(c, 6, 560, 800); c.text('325 LB', 960, 170, 170, at(26, 'three') - .1, None, col=YEL, anim='slam')
sfx(at(26, 'three'), 'boom', .9); sfx(T(26), 'low', .8)
_27 = [T(27), at(27, 'back') - .1, at(27, 'chest') - .1, at(27, 'you', 1) - .1, at(27, 'you', 2) - .1]
@scene(27, 30, 'cut')
def f27(c, t):
    e, g = T(28), T(29); k = max(i for i in range(5) if t >= _27[i]); c.move(U(t, T(27), g), (960, 660, 1.1), (980, 740, 1.6)); c.tremble(0 if t < _27[4] or t > g else 5); farm(c, (.8, .78, .9)); c.tint = (.86, .84, .95); mid(c, 0 if k < 4 else 6 if t > g else 1, 960, 810) if False else c.spr('f32mid', 0 if k < 3 else (0 if k == 3 else 6), 960, G - 10, 810)
    if _27[4] < t < g: sweat(c, 780, 560); c.glow(800, 640, 260, (255, 70, 50), .35)
    c.text(('SQUAT', 'BACK STRAIGHT', 'CHEST UP', 'HUG', 'PUSH!')[k] if t < e else 'PUSH!!!' if t < g else '0 INCHES', 310, 240, 72 if k == 1 else 110, _27[k] if t < e else e if t < g else g, None, col=YEL if t < g else WHT)
[sfx(q, 'pop', .6) for q in _27[:4]]; sfx(_27[4], 'strain', .7); sfx(T(28), 'strain', .9); sfx(T(29), 'drop', .8)
@scene(30, 31, 'cut')
def f30(c, t): a, b = at(30, "it's") - .1, at(30, 'this') - .1; c.move(U(t, T(30), T(31)), (1000, 660, 1.3), (1120, 600, 2.0)); farm(c, (.8, .78, .9)); c.tint = (.9, .87, .95); milo(c, 6, 960, 580); c.text("IT'S MORNING.", 480, 250, 80, a, b, col=WHT); c.text('WE DO THIS\nIN THE MORNING.', 480, 260, 72, b, None, col=WHT)
sfx(T(30), 'sad', .4) if False else sfx(T(30), 'low', .7)
@scene(31, 32, 'cut')
def f31(c, t): q = at(31, 'then') - .1; k = int((t - T(31)) / .3); c.move(U(t, T(31), T(32)), (960, 680, 1.2), (960, 760, 1.7)); farm(c, (.72, .68, .85)); c.tint = (.82, .78, .92); mid(c, (0, 6)[k % 2] if t < q else 7, 960, 810 if t < q else 1000); c.text(f'TRY {min(4, 1 + k // 2)}', 440, 260, 130, T(31), q, col=YEL)
every(T(31) + .3, at(31, 'then'), .6, 'thud', .5); sfx(at(31, 'then'), 'love', .6)
# ================= RIVER =================
card(T(32), 'THURSDAY', '2:00 AM', 1.5)
@scene(32, 33, 'whip')
def g32(c, t): q = at(32, 'and') - .1; c.move(U(t, T(32), T(33)), (960, 560, 1.05), (1000, 620, 1.3)); farm(c, (.34, .38, .62)); c.tint = NT; truck(c, 1300) if t < q else None; milo(c, 3, 760, 460, tint=(.45, .48, .75)) if t > q else None; wx(c, (q,)); c.text('FRIDAY: TRUCK', 480, 200, 90, T(32) + .2, q, col=YEL)
sfx(at(32, 'and'), f'rain:{T(39) - at(32, "and"):.0f}', 1.); sfx(at(32, 'and') + .2, 'thunder', 1.)
@scene(33, 34, 'cut')
def g33(c, t):
    a, b = at(33, 'your') - .1, at(33, 'and') - .1; B = river(c); c.move(U(t, T(33), T(34)), (960, 560, 1.0), (1000, 680, 1.4)); c.tremble(4 if t < a else 0); B = river(c)
    if t < a: milo(c, 3, -900, 400); c.speed(.3, 30)
    elif t < b: unc(c, 3, lerp(400, 1000, U(t, a, b)), 720, 900 - 10 * abs(math.sin(t * 9))); water(c, B, 800)
    else: k = t - b; c.spr('uncle32', 4, 1000 + 60 * k, 1170 + 16 * math.sin(t * 5), 760, shadow=False, rot=8 * math.sin(t * 3)); water(c, B, 850); c.text('HELP!', 480, 260, 150, b + .2, None, col=YEL, anim='slam')
    wx(c, (T(33) + .1, b)); 
sfx(T(33), 'boom', 1.1); sfx(T(33) + .2, 'splash', 1.3); sfx(at(33, 'your') + .3, 'splash', .8); sfx(at(33, 'and'), 'splash', 1.4); sfx(at(33, 'and') + .2, 'thunder', .8)
def swim(c, i, x, y, w): f = sheet('river32').fr[i]; c.fr(f, x, y, w / 600., rot=2.2 * math.sin(c.t * 2.1))
_34 = [T(34), at(34, 'you', 1) - .1, at(34, 'but') - .1, at(34, 'and', 1) - .1]
@scene(34, 36, 'cut')
def g34(c, t):
    e = T(35); d = at(34, "there's") - .2; B = river(c); c.move(U(t, T(34), T(36)), (960, 640, 1.1), (960, 700, 1.5)); B = river(c, .1 if t > _34[2] else 0); y = 800
    if t < _34[2]: c.spr('f32act', 7, lerp(200, 700, U(t, T(34), _34[1] + .3)), y + 60 + 12 * math.sin(t * 5), 760 * 850 / 850, shadow=False, rot=-6 + 5 * math.sin(t * 6)); c.spr('uncle32', 4, 1140, 1120 + 16 * math.sin(t * 5), 760, shadow=False, rot=8 * math.sin(t * 3)); water(c, B, y)
    else: swim(c, 0, 900, y + 40 + 14 * math.sin(t * 3), 800); water(c, B, y); c.text('CHEST DEEP', 460, 230, 96, _34[2] + .3, d, col=YEL); c.text('NOTHING TO HOLD', 480, 230, 84, d, e, col=WHT)
    if t > e: shadow_ = min(1, (t - e) / .8); f = sheet('river32').fr[2]; c.fr(f, 1230 - 60 * shadow_, y + 30, 1.6, tint=(.06, .06, .12), alpha=.85 * shadow_)
    wx(c, (_34[2], e + .1))
sfx(T(34) + .3, 'splash', 1.4); sfx(at(34, 'you', 1), 'splash', .8); sfx(at(34, "there's"), 'low', .9); sfx(T(35), 'riser', .6)
@scene(36, 37, 'whip')
def g36(c, t): B = river(c); c.move(U(t, T(36), T(37)), (960, 700, 1.4), (960, 620, 1.05)); B = river(c); c.tint = (.86, .84, .98); swim(c, 2, 960, 840 + 8 * math.sin(t * 2), 1250); water(c, B, 815); wx(c, (T(36) + .05, at(36, 'like')), 170); c.glow(960, 640, 420, (255, 200, 130), .22); c.text('LIKE A WALL', 960, 170, 130, at(36, 'like') - .1, None, col=YEL, anim='slam')
sfx(T(36), 'boom', 1.1); sfx(T(36) + .1, 'thunder', .9); sfx(at(36, 'like'), 'slam', .9)
@scene(37, 38, 'cut')
def g37(c, t): a, b = at(37, 'you', 1) - .1, at(37, 'and') - .1; B = river(c); c.move(U(t, T(37), T(38)), (960, 660, 1.2), (960, 640, 1.1)); B = river(c); c.tint = (.88, .86, .98); i = 1 if t < a else 3 if t < b else 4; x = 900 + (90 * (t - b) if t > b else 0); swim(c, i, x, (850 if i == 1 else 850) + 8 * math.sin(t * 2.4), 1200); water(c, B, 815); wx(c, (b,), 170); c.text('HE WALKS.', 960, 170, 130, b + .2, None, col=GRN)
sfx(at(37, 'you'), 'splash', .8); sfx(at(37, 'you', 1), 'splash', .9); sfx(at(37, 'and') + .1, 'epic', .3) if False else sfx(at(37, 'and') + .1, 'thud', 1.)
_38 = at(38, 'ten') - .1; _sw = at(38, 'i') - .1
@scene(38, 39, 'cut')
def g38(c, t):
    b = at(38, 'ten', 1) - .1; B = river(c); u = U(t, T(38), T(39)); c.move(u, (960, 660, 1.1), (1040, 660, 1.3)); B = river(c); c.tint = (.9, .88, 1.0); bob = abs(math.sin(t * 2 * math.pi / 1.4)); swim(c, 4 if t < b else 5, lerp(660, 1160, u), 850 - 14 * bob + (30 if t > b else 0), 1150); water(c, B, lerp(815, 900, U(t, b - 1, T(39)))); wx(c, (), 140)
    n = int(1 + 9 * U(t, _38, b)); c.text(str(n) if t < b else '10', 430, 250, 260, _38, None, col=YEL if t < b else GRN); c.text('STEPS', 430, 420, 90, _38, None)
every(T(38), T(39), .7, 'splash', .55); every(T(38) + .1, T(39), .7, 'thud', .6); sfx(at(38, 'ten', 1), 'ding', .9)
# ================= MORNING =================
card(T(39), 'FRIDAY', 'THE TRUCK', 1.6)
@scene(39, 40, 'whip')
def i39(c, t): a, b = at(39, 'the', 1) - .1, at(39, 'your') - .1; d = at(39, 'he') - .1; c.move(U(t, T(39), T(40)), (1000, 580, 1.05), (900, 620, 1.35)); farm(c); truck(c, 1500, 430, G - 70); (c.spr('people31', 1, 1060, G - 20, 800, flip=True, **c.breathe()), pic(c, 'props32', 4, 900, 560, 170, rot=5)) if a < t < d else None; unc(c, 5 if t < d else 6, 560, 560 if t < d else 830); milo(c, 3, 200, 420, G - 40)
sfx(T(39) + .2, 'engine', .7); sfx(at(39, 'paper'), 'paper', 1.); every(at(39, 'reads'), T(40), .5, 'clock', .6)
@scene(40, 41, 'cut')
def i40(c, t): q = at(40, 'and') - .1; c.move(U(t, T(40), T(41)), (900, 580, 1.15), (860, 640, 1.45)); farm(c); unc(c, 7, 1260, 830); milo(c, 3 if t < q else 4, 700, 540, **(dict(sy=1 + .018 * math.sin(t * 15)) if t > q else {})); c.text('CONTRACT: EATEN', 960, 170, 100, q + .4, None, col=GRN, anim='slam')
sfx(at(40, 'gives'), 'paper', .9); sfx(at(40, 'eats'), 'paper', 1.3); sfx(at(40, 'eats') + .25, 'paper', 1.1); sfx(at(40, 'eats') + .4, 'reveal', .8)
card(T(41), '3 YEARS', 'LATER', 1.4)
@scene(41, 42, 'whip')
def i41(c, t): a, b = at(41, 'every') - .1, at(41, 'you', 2) - .1; c.move(U(t, T(41), T(42)), (960, 560, 1.0), (1000, 580, 1.15)); farm(c, (1.05, .96, .86)); milo(c, 7, 1080, 900 * 480 / 665); boy(c, 6 if t < a else 7 if False else 6, 380 if t < a else lerp(380, 560, U(t, a, b)), 700); c.text('2,000 LB', 560, 170, 150, at(41, 'ton') - .1, at(41, 'nobody') - .1, col=YEL, anim='slam'); c.text('LIFTED BY: 0', 560, 170, 110, at(41, 'nobody') - .1, a, col=WHT); c.glow(900, 560, 420, (255, 215, 140), .3 * U(t, b, b + .5))
sfx(at(41, 'ton'), 'boom', 1.); sfx(at(41, 'nobody'), 'pop', .7); sfx(at(41, 'hug'), 'love', .9)
@scene(42, 43, 'cut')
def i42(c, t): c.move(U(t, T(42), T(43)), (1080, 640, 1.3), (1160, 700, 1.7)); farm(c, (1.05, .96, .86)); milo(c, 7, 1080, 900 * 480 / 665, rot=-1.5 * U(t, T(42), T(42) + .4)); boy(c, 6, 460, 700); c.text('"I HELP."', 520, 230, 110, at(42, 'to') - .1, None, col=GRN)
sfx(T(42) + .3, 'thud', .8); sfx(at(42, 'help'), 'reveal', .8)
# ================= HONEST =================
card(T(43), 'HONEST', 'PART', 1.4)
@scene(43, 44, 'whip')
def z43(c, t):
    a, b, d = at(43, 'no') - .1, at(43, 'even') - .1, at(43, 'a') - .1; c.move(U(t, T(43), T(44)), (960, 540, 1.05), (960, 540, 1.12)); farm(c, blur=0 if t < d else 5)
    if t < d: mid(c, 6, 960, 800); c.text('NO.', 440, 240, 200, a, b, col=YEL, anim='slam'); c.text('NOT EVEN\nTHE STRONGEST', 460, 250, 80, b, None, col=YEL)
    else: chart(c, t, d + .2, at(43, 'your') - .1, cross=t > at(43, 'long') - .3); c.text('+2 LB A DAY', 960, 130, 90, d + .3, None, col=YEL)
sfx(at(43, 'no'), 'thud', .9); sfx(at(43, 'a') + .1, 'scribble', .8); sfx(at(43, 'your'), 'scribble', .8)
@scene(44, 45, 'cut')
def z44(c, t): q = at(44, 'a') - .1; c.move(U(t, T(44), T(45)), (960, 600, 1.05), (960, 580, 1.15)); farm(c); [calf(c, 4, 420, 640), mid(c, 3, 960, 700) if t > T(44) + .8 else None]; mid(c, 3, 1500, 820) if t > at(44, 'progressive') - .3 else None; c.text('PROGRESSIVE\nOVERLOAD', 640, 150, 92, at(44, 'progressive') - .1, q, col=YEL); c.text('+ A LITTLE. AGAIN.', 620, 110, 84, q, None, col=GRN)
[sfx(T(44) + .1 + .8 * k, 'pop', .7) for k in range(2)]; sfx(at(44, 'progressive'), 'slam', .8); sfx(at(44, 'a'), 'ding', .7)
_45 = [at(45, 'you') - .1, at(45, 'you', 1) - .1, at(45, 'you', 2) - .1]
@scene(45, 46, 'cut')
def z45(c, t): c.move(U(t, T(45), T(46)), (900, 560, 1.12), (860, 540, 1.3)); barn(c); sun(c); boy(c, 5 if t < _45[1] else 4 if t < _45[2] else int((t - _45[2]) / .4) % 2, 640, 820); c.text('STUCK?', 1350, 200, 120, at(45, 'when') - .1, _45[0], col=YEL); [c.text(s, 1350, 250 + 140 * i, 84, q, None, col=(WHT, YEL, GRN)[i]) for i, (s, q) in enumerate(zip(("1. DON'T BREAK", '2. EASIER WEEK', '3. NEW EXERCISE'), _45))]
[sfx(q, 'pop', .8) for q in _45]
_46 = [at(46, 'close') - .1, at(46, 'back') - .1, at(46, 'push') - .1, at(46, 'do') - .1]
@scene(46, 47, 'cut')
def z46(c, t): c.move(U(t, T(46), T(47)), (960, 600, 1.08), (960, 600, 1.2)); farm(c); k = max([i for i in range(4) if t >= _46[i]], default=-1); lift(c, 'f32calf', (1, 1, 2, 3, 4, 4, 3, 2), 640, 820, T(46) + 2.4 * int((t - T(46)) / 2.4), 2.4); [c.text(s, 1370, 220 + 130 * i, 84, _46[i], _46[3], col=(YEL, WHT, GRN)[i]) for i, s in enumerate(('CLOSE TO BODY', 'BACK STRAIGHT', 'PUSH WITH LEGS'))]; [c.text(s, 1370, 220 + 130 * i, 100, at(46, w) - .1, None, col=(YEL, WHT, GRN)[i]) for i, (s, w) in enumerate((('A BOX', 'box'), ('A SUITCASE', 'suitcase'), ('A BIG DOG', 'very')))]
[sfx(q, 'pop', .8) for q in _46[:3]]; words_sfx(46, ['box', 'suitcase', 'very'])
@scene(47, 48, 'cut')
def z47(c, t): q = at(47, 'after') - .1; c.move(U(t, T(47), T(48)), (960, 580, 1.08), (960, 560, 1.22)); farm(c, SUNSET if t > q else None); (boy(c, 1, 640, 820) if t < q else boy(c, 6, 640, 820)); c.text('+5 LB A WEEK', 1330, 260, 100, at(47, 'add') - .1, q, col=GRN); c.text('10 YEARS LATER:', 1330, 220, 76, q, None); c.text('+1 LB!!!', 1330, 370, 160, at(47, 'one') - .1, None, col=YEL, anim='slam'); confetti(c, at(47, 'one'))
sfx(at(47, 'add'), 'pop', .7); sfx(at(47, 'one'), 'clap', .9); sfx(at(47, 'one'), 'slam', .7)
_ze = at(48, 'milo') - .1
@scene(48, NP, 'cut')
def z48(c, t):
    a, b = at(48, 'kids') - .1, at(48, 'and') - .1
    if t < _ze: c.move(U(t, T(48), _ze), (960, 600, 1.05), (960, 580, 1.2)); farm(c); calf(c, 4, 760, 820); c.text('HEAVIEST LIVING THING?', 960, 130, 88, T(48) + .4, a, col=YEL); c.text('KIDS COUNT', 1380, 300, 90, a, None, col=WHT); c.text('CATS COUNT', 1380, 430, 90, at(48, 'cats') - .1, None, col=WHT); c.text('SUBSCRIBE', 1380, 570, 110, b, None, col=GRN); pic(c, 'props29', 7, 1600, G - 30, 230) if t > at(48, 'cats') - .1 else None
    else: c.move(U(t, _ze, DUR), (960, 620, 1.1), (960, 660, 1.45)); barn(c); sun(c); milo(c, 1, 960, 420); c.text('HE IS WAITING.', 960, 190, 110, _ze, None, col=YEL)
K.ANCH.update(props29='mid'); words_sfx(48, ['kids', 'cats']); sfx(at(48, 'subscribe'), 'ding', .8); sfx(_ze, 'love', .8)
MUSIC = [(0, T(3), 124, 'maj', 'up'), (T(3), T(5), 92, 'am', 'mystery'), (T(5), T(10), 92, 'maj', 'love'), (T(10), T(16), 118, 'maj', 'up'), (T(16), T(18), 96, 'am', 'mystery'), (T(18), T(20), 126, 'am', 'build'), (T(20), T(21), 112, 'maj', 'warm'), (T(21), T(23), 80, 'am', 'sad'), (T(23), T(26), 130, 'am', 'epic'), (T(26), T(29), 116, 'am', 'build'), (T(29), T(32), 74, 'am', 'sad'), (T(32), T(35), 128, 'am', 'build'), (T(36), T(39), 126, 'maj', 'epic'), (T(39), T(43), 96, 'maj', 'love'), (T(43), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
