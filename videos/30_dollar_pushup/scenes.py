# NeonFit 30 - What If You Got $1 for Every Push-Up for One Year?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(p30push='right', b30push='right', b30bench='right', p30act='mid', b30act='feet', people30='feet', doc30='feet', props30='mid', mom21='feet', people22='feet')
NC = (.5, .54, .82); MORN = (1.03, .99, .92)
BEN = (0, 5, 1, 7, 3, 7, 1, 5)
def push(c, n, x, y, w, t0, d=.8, seq=(0, 1, 2, 3, 4, 5, 6, 7), f=None): f = sheet(n).fr[cyc8(c.t, t0, d, seq) if f is None else f]; c.shadow(x - w * .15, y, w * .8); c.fr(f, x + w * .03, y, w / 1050.)
def reps(t0, t1, d=.8, g=.5): every(t0 + d * .5, t1, d, 'thud', g * .6)
def pk(c, blur=0, dark=0.): c.bg('park30', blur=blur, dark=dark); c.tint = WARM
def pn(c, blur=0): c.bg('park30', tint=(.34, .38, .62), blur=blur); c.tint = NC
def mach(c, x=1480, y=G - 40, h=440, on=True): c.shadow(x, y, 380); pic(c, 'props30', 0, x, y, h); (c.glow(x, y - h * .5, 260, (255, 210, 80), .3 + .1 * math.sin(c.t * 4)) if on else None)
def plus(c, t0, x=1480, y=520, s='+$1', col=GRN):
    k = (c.t - t0) / .8
    if 0 <= k < 1: c.fr(text_fr(s, 110, col, 6, F_TITLE, None), x, y + 80 - 120 * out3(k), pop(c.t, t0, .18), alpha=1 - max(0, k - .6) / .4)
def pluses(c, t0, t1, d, x=1480, y=520, s='+$1'):
    if t0 <= c.t < t1 + .5: k = int((min(c.t, t1) - t0 - d * .75) / d); [plus(c, t0 + d * (j + .75), x + 50 * (j % 3 - 1), y, s) for j in (k - 1, k) if j >= 0]
def coins(t0, t1, d, g=.55): every(t0 + d * .75, t1, d, 'coin', g)
def bills(c, n, x=960, y=G - 20):   # flying dollar bills
    f = sheet('props30').fr[1]; r = random.Random(5)
    for i in range(n): q = (c.t * r.uniform(.12, .25) + r.random()) % 1; c.fr(f, r.uniform(0, W) + 60 * math.sin(c.t * 2 + i), -80 + 1240 * q, r.uniform(.14, .24), rot=40 * math.sin(c.t * 1.6 + i * 2), world=False)
def couch(c): c.bg('living20'); c.tint = WARM
# ---------- DAY / $ ----------
YK = [(T(6), 1, 1), (at(7, 'pling'), 1, 2), (T(8), 1, 30), (T(9), 10, 700), (T(12), 14, 1500), (T(14), 40, 11000), (T(17), 40, 11300), (at(17, 'three', 1), 40, 11302), (T(20), 45, 11302), (T(21), 80, 11302), (T(26), 100, 11302), (T(31), 130, 14400), (T(33), 200, 21000), (T(37), 365, 31000)]
HON = [(T(6), T(9)), (T(9) + 1.8, T(12)), (T(14) + 1.8, T(18)), (T(26) + 1.8, T(28)), (T(31), T(33)), (T(33) + 1.8, T(34)), (T(37) + 1.8, T(38))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    d, n = [(d, n) for q, d, n in YK if t >= q][-1]; x = 1920 - 540; box(c, x, 36, 500, 150); label(c, f'DAY {d}', x + 255, 84, 62, YEL); label(c, f'${n:,}', x + 255, 146, 58, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t): c.move(U(t, 0, T(1)), (960, 600, 1.05), (1000, 660, 1.25)); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, 0, .62); pluses(c, 0, T(1), .62); c.text('$1 PER PUSH-UP', 900, 190, 140, at(0, 'one') - .1, None, col=YEL, anim='slam'); c.text('1 YEAR', 900, 340, 110, at(0, 'for', 1) - .1, None)
coins(0, T(1), .62); sfx(at(0, 'one'), 'slam', 1.); sfx(at(0, 'for', 1), 'slam', .8)
@scene(1, 2, 'cut')
def h1(c, t):
    q = [T(1) + .05, at(1, 'no') - .1, at(1, 'no', 1) - .1, at(1, 'one') - .1]; k = max([i for i in range(4) if t >= q[i]], default=0); c.move(U(t, T(1), T(2)), (960, 540, 1.1), (960, 540, 1.3)); pk(c, 6, .1); bills(c, 14)
    if k < 3: pic(c, 'props30', 3, 960, 800, 420 + 14 * math.sin(t * 5), world=False); c.text(('CASH', 'NO LIMIT', 'NO TAXES')[k], 960, 230, 170, q[k], None, col=(GRN, YEL, WHT)[k], anim='slam')
    else: pic(c, 'props30', 1, 960, 760, 460, rot=6 * math.sin(t * 5), world=False); c.text('1 = $1', 960, 220, 190, q[3], None, col=YEL, anim='slam')
[sfx(at(1, w, n) - .05, 'coin', .9) for w, n in (('cash', 0), ('no', 0), ('no', 1), ('one', 0))]
@scene(2, 3, 'cut')
def h2(c, t): a, b = at(2, 'a') - .1, at(2, 'three') - .1; c.move(U(t, T(2), T(3)), (900, 560, 1.15), (900, 520, 1.35)); pk(c, 2); c.spr('p30act', 2, 640, G - 10, 850, **c.breathe()); c.text('1,000 / DAY', 1400, 240, 100, a, None); c.text(f'${int(365000 * out3(U(t, b, b + 1.3))):,}', 1370, 420, 150, b, None, col=GRN, anim='slam')
sfx(at(2, 'a'), 'scribble', .8); every(at(2, 'three'), at(2, 'three') + 1.3, .08, 'click', .5); sfx(at(2, 'three') + 1.3, 'ding', .8)
@scene(3, 4, 'cut')
def h3(c, t):
    q = at(3, 'and') - .1; c.move(U(t, T(3), T(4)), (960, 600, 1.15), (960, 640, 1.45)); couch(c); c.spr('p30act', 1 if t < q else 3, 760, G - 10, 850 if t < q else 850, **c.breathe(.01, 5)); c.text('DAY 40', 1400, 190, 110, T(3) + .05, q, col=YEL); c.text('$11,000', 1400, 340, 130, at(3, 'eleven') - .1, q, col=GRN)
    if t > q: u = min(1.4, max(0, t - at(3, 'spoon') + .1)); spoon(c, 1330, 420 + 900 * u * u, 40 + 420 * u); c.glow(690, 560, 130, (255, 60, 50), .6 + .2 * math.sin(t * 9))
def spoon(c, x, y, rot, s=1.):   # a simple spoon
    a = math.radians(rot); P = lambda u, v: tuple(int(k) for k in c.P(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))); cv2.line(c.cv, P(0, 0), P(0, 230), (24, 18, 20), int(34 * c.z), cv2.LINE_AA); cv2.ellipse(c.cv, P(0, -40), (int(58 * c.z), int(80 * c.z)), rot, 0, 360, (24, 18, 20), -1, cv2.LINE_AA); cv2.line(c.cv, P(0, 0), P(0, 228), (215, 210, 200), int(20 * c.z), cv2.LINE_AA); cv2.ellipse(c.cv, P(0, -40), (int(50 * c.z), int(72 * c.z)), rot, 0, 360, (225, 220, 212), -1, cv2.LINE_AA); cv2.ellipse(c.cv, P(6, -46), (int(28 * c.z), int(46 * c.z)), rot, 0, 360, (185, 178, 168), -1, cv2.LINE_AA)
sfx(at(3, 'eleven'), 'coin', 1.); sfx(at(3, 'and'), 'low', .9); sfx(at(3, 'spoon') + .75, 'clank', 1.)
@scene(4, 5, 'cut')
def h4(c, t): q = at(4, 'for') - .1; c.move(U(t, T(4), T(5)), (960, 640, 1.1), (900, 700, 1.5)); pn(c); mach(c, on=False); push(c, 'p30push', 760, G - 20, 1050, T(4), 1.6); c.glow(760, 760, 420, (170, 190, 255), .25); c.text('DAY 365', 430, 190, 120, T(4) + .1, q); c.text('FREE.', 470, 220, 190, q, None, col=YEL)
sfx(T(4), 'mystery', .7); sfx(at(4, 'free'), 'reveal', .8)
# ================= DAY 1 =================
card(T(5), 'DAY 1', 'THE MACHINE', 1.7)
@scene(5, 6, 'whip')
def a5(c, t):
    a, b, d = at(5, 'you') - .1, at(5, 'go') - .1, at(5, 'and') - .1
    if t < a: c.move(U(t, T(5), a), (960, 560, 1.0), (1200, 660, 1.5)); pk(c); mach(c, 1240); c.spr('p30act', 6, 560, G - 10, 560); c.text('?', 1240, 330, 200, at(5, 'nobody') - .1, None, col=YEL)
    else: c.move(U(t, a, T(6)), (960, 640, 1.15), (960, 700, 1.4)); pk(c); mach(c); f = 0 if t < b else min(4, int((t - b) / .12)) if t < d else [4, 5, 6, 7][min(3, int((t - d) / .13))]; push(c, 'p30push', 760, G - 20, 1050, 0, f=f)
sfx(at(5, 'yellow'), 'reveal', .7); sfx(at(5, 'nobody'), 'mystery', .7); sfx(at(5, 'go'), 'whoosh', .5); sfx(at(5, 'push'), 'thud', .7)
@scene(6, 7, 'cut')
def a6(c, t): c.move(U(t, T(6), T(7)), (1300, 640, 1.5), (1300, 600, 1.7)); pk(c); mach(c, 1300); q = U(t, T(6) + .05, T(6) + .5); c.fr(sheet('props30').fr[1], 1300, lerp(700, 470, back(q)), .5, rot=lerp(-30, 6, q)); c.text('PLING!', 420, 260, 170, T(6) + .02, None, col=YEL, anim='slam')
sfx(T(6) + .08, 'coin', 1.4); sfx(T(6) + .12, 'ding', 1.)
@scene(7, 8, 'cut')
def a7(c, t):
    q = at(7, 'you', 1) - .1
    if t < q: c.move(U(t, T(7), q), (960, 560, 1.2), (960, 540, 1.3)); pk(c); mach(c); c.spr('p30act', 6, 900, G - 10, 560, flip=int((t - T(7)) / .35) % 2 == 1)
    else: c.cam(960, 660, 1.2); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, q, at(7, 'pling') - q); plus(c, at(7, 'pling') - .05)
sfx(at(7, 'pling') - .03, 'coin', 1.2)
_a8 = at(8, "you're") - .15
@scene(8, 9, 'cut')
def a8(c, t):
    if t < _a8: d = (_a8 - T(8)) / 6; c.cam(960, 660, 1.15); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(8), d); pluses(c, T(8), _a8, d); c.text(str(min(30, int(30 * (t - T(8)) / (_a8 - T(8))) + 1)), 420, 230, 240, None, None, col=YEL)
    else: c.move(U(t, _a8, T(9)), (900, 780, 1.3), (900, 700, 1.75)); pk(c); c.spr('p30act', 0, 900, c.cy + 560 / c.z, 560, shadow=False, **c.breathe(.02, 5)); c.text('RICH: YES', 1420, 330, 92, at(8, 'rich') - .1, None, col=GRN); c.text('TIRED: YES', 1420, 450, 92, at(8, 'tired') - .1, None, col=YEL)
every(T(8), _a8, .2, 'coin', .5); sfx(_a8 + .05, 'thud', .8); words_sfx(8, ['rich', 'tired'])
# ================= WEEK 2 =================
card(T(9), 'WEEK 2', 'A NEW JOB', 1.6)
@scene(9, 10, 'whip')
def b9(c, t): q = at(9, 'you', 2) - .1; c.move(U(t, T(9), T(10)), (960, 600, 1.1), (960, 660, 1.25)); pk(c); mach(c); (c.spr('p30act', 1, 760, G - 10, 830, **c.breathe()) if t < q else push(c, 'p30push', 760, G - 20, 1050, q, .55)); pluses(c, q, T(10), .55); c.text('BYE, PIZZA', 420, 210, 100, at(9, 'pizza') - .1, None, col=YEL)
sfx(at(9, 'quit'), 'paper', .9); coins(at(9, 'you', 2) - .1, T(10), .55)
_b10 = [T(10), at(10, 'then') - .1, at(10, 'then', 1) - .1, at(10, 'you', 1) - .1]
@scene(10, 11, 'cut')
def b10(c, t):
    k = max(i for i in range(4) if t >= _b10[i])
    if k < 3: c.cam(960, 660, 1.12); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(10), (.45, .6, .85)[k]); pluses(c, T(10), _b10[3], .55); c.text(('20', '15', '12')[k], 420, 240, 260, _b10[k], None, col=(GRN, YEL, WHT)[k], anim='slam')
    else: c.move(U(t, _b10[3], T(11)), (960, 540, 1.1), (960, 540, 1.2)); pk(c, 6, .2); [(cv2.rectangle(c.cv, (560 + 420 * i, int(800 - h * out3(U(t, q, q + .5)))), (800 + 420 * i, 800), col, -1), label(c, s, 680 + 420 * i, 850, 62)) for i, (h, col, s, q) in enumerate(((90, (90, 235, 100), 'No. 3', at(10, 'three') - .1), (430, (60, 60, 235), 'No. 30', at(10, 'thirty') - .1))) if t > q]; c.text('PAIN', 960, 200, 120, _b10[3] + .1, at(10, 'and') - .1, col=YEL); c.text('SAME PRICE: $1', 720, 200, 110, at(10, 'and') - .1, None, col=GRN)
[sfx(q, 'slam', .7) for q in _b10[:3]]; coins(T(10), _b10[3], .55, .4); sfx(at(10, 'thirty'), 'thud', .9); sfx(at(10, 'three'), 'pop', .7); sfx(at(10, 'same'), 'coin', .9)
@scene(11, 12, 'cut')
def b11(c, t):
    a, b, d = at(11, 'half') - .1, at(11, 'the') - .1, at(11, 'then') - .1; c.move(U(t, T(11), T(12)), (900, 640, 1.15), (1000, 660, 1.3)); pk(c); mach(c, on=t < b); push(c, 'p30push', 760, G - 20, 1050, 0, f=(0, 1, 0, 7)[int((t - T(11)) / .16) % 4]); c.text('1 INCH', 420, 230, 150, a, b, col=YEL); c.text('...', 1480, 380, 170, b, d, col=WHT, anim='fade')
    if t > d: plus(c, d + .3, s='-$1', col=RED); c.text('-$1', 420, 230, 210, d + .3, None, col=WHT, box=(200, 30, 45), anim='slam'); c.fr(sheet('props30').fr[1], 1480, lerp(400, 800, in2(U(t, d, d + .5))), .4 * (1 - .8 * U(t, d + .3, d + .5)))
every(T(11), at(11, 'the'), .16, 'tick', .5); sfx(at(11, 'the'), 'low', .7); sfx(at(11, 'then') + .2, 'alarm', .6); sfx(at(11, 'back'), 'thud', .8)
@scene(12, 13, 'cut')
def b12(c, t): c.move(U(t, T(12), T(13)), (900, 720, 1.4), (980, 760, 1.6)); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(12), T(13) - T(12)); c.text('CHEST TO THE PLATE', 960, 190, 100, T(12) + .05, None, col=GRN)
sfx(T(12) + .8, 'thud', .9); sfx(T(13) - .25, 'coin', .9)
@scene(13, 14, 'cut')
def b13(c, t):
    a, b = at(13, 'you') - .1, at(13, 'do') - .25; k = [T(13), at(13, 'two') - .1, at(13, 'three') - .1]
    if t < a: q = max(x for x in k if t >= x); c.cam(960, 660, 1.12); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(13), .5); pluses(c, T(13), a, .5); c.text(('100', '200', '300')[k.index(q)] + '/DAY', 460, 220, 150, q, None, col=YEL, anim='slam')
    elif t < b: c.move(U(t, a, b), (960, 600, 1.1), (1020, 580, 1.35)); c.bg('kitchenday'); c.tint = WARM; c.shadow(700, G - 20, 420); pic(c, 'props30', 4, 700, G - 20, 520); c.spr('mom21', 2, 1180, G - 20, 780, flip=True, **c.breathe()); c.text('FOR MOM', 430, 200, 110, at(13, 'mom') - .1, None, col=GRN)
    else: c.cam(960, 680, 1.25); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, b, .3); pluses(c, b, T(14), .3); c.text('+40', 460, 220, 170, b, None, col=YEL)
coins(T(13), at(13, 'you'), .5); [sfx(at(13, w) - .05, 'slam', .7) for w in ('two', 'three')]; sfx(at(13, 'cries'), 'love', .7); coins(at(13, 'do'), T(14), .3)
# ================= DAY 40 =================
card(T(14), 'DAY 40', '500 A DAY', 1.7)
@scene(14, 15, 'whip')
def d14(c, t): q = at(14, 'a', 1) - .1; c.move(U(t, T(14), T(15)), (960, 640, 1.1), (900, 680, 1.35)); pk(c, dark=.12); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(14), .5); pluses(c, T(14), T(15), .5); c.text('DAYS OFF: 0', 440, 330, 92, at(14, "don't") - .1, q, col=YEL); c.text('DAY OFF\n= -$500', 420, 330, 110, q, None, col=YEL)
coins(T(14), T(15), .5, .4); sfx(at(14, 'costs'), 'low', .9)
@scene(15, 16, 'cut')
def d15(c, t): a, b, d = at(15, "it's") - .1, at(15, 'you', 1) - .1, at(15, 'you', 2) - .1; c.move(U(t, T(15), T(16)), (960, 560, 1.15), (900, 480, 1.5)); pk(c, 1, .05); c.spr('p30act', 5, 860, G - 10, 840, **c.breathe()); c.text('HIS BIRTHDAY', 1400, 330, 90, a, b, col=GRN); c.text('= 200 PUSH-UPS', 1400, 330, 88, b, d, col=YEL); say(c, "I'M BUSY.", 1400, 340, d, None, size=110, col=(200, 140, 20))
sfx(T(15) + .05, 'bell', .5); sfx(at(15, 'birthday'), 'pop', .7); sfx(at(15, 'two'), 'coin', .7); sfx(at(15, 'busy'), 'low', .8)
@scene(16, 17, 'cut')
def d16(c, t):
    q = at(16, 'you', 1) - .1
    if t < q: c.move(U(t, T(16), q), (900, 560, 1.4), (820, 500, 2.0)); pk(c, 2, .1); c.shake(at(16, 'sound'), 8, .4); c.spr('p30act', 3, 860, G - 10, 850); c.glow(800, 610, 130, (255, 60, 50), .7 + .2 * math.sin(t * 9)); c.text('CREEEAK', 1450, 330, 120, at(16, 'sound'), None, col=YEL, rot=-6)
    else: c.move(U(t, q, T(17)), (960, 560, 1.1), (960, 560, 1.25)); pk(c, 6, .2); pic(c, 'props30', 5, 960, 800, 460, rot=6 * math.sin(t * 3)); c.text('$4', 1450, 340, 150, at(16, 'bandage') - .1, None, col=GRN)
sfx(at(16, 'sound'), 'creak', 1.4); sfx(at(16, 'like'), 'creak', 1.1); sfx(at(16, 'bandage'), 'pop', .8)
@scene(17, 18, 'cut')
def d17(c, t): b = at(17, 'three', 1) - .1; c.move(U(t, T(17), T(18)), (960, 660, 1.2), (980, 700, 1.4)); c.tremble(3); pk(c, dark=.15); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(17) if t < b else b, 1.25); plus(c, b - .15); c.glow(1010, 850, 120, (255, 60, 50), .7); sweat(c, 1080, 620); c.text('301' if t < b else '302', 430, 240, 220, T(17) if t < b else b, None, col=YEL)
sfx(T(17) + .1, 'strain', .6); sfx(at(17, 'one') + .2, 'coin', .7); sfx(at(17, 'two') + .1, 'creak', .8)
@scene(18, 19, 'cut')
def d18(c, t): k = U(t, T(18), T(18) + .3); c.shake(T(18) + .28, 18, .4); c.move(U(t, T(18), T(19)), (960, 740, 1.2), (980, 760, 1.6)); pk(c, dark=.35); mach(c, on=False); push(c, 'p30push', 760, G - 20, 1050, 0, f=int(4 * k)); c.speed(.0, 1) if False else None; c.glow(1010, 880, 150, (255, 40, 40), .8); c.text('ARM: OFFLINE', 480, 230, 110, at(18, "it's") - .1, None, col=YEL)
sfx(T(18) + .25, 'drop', 1.); sfx(T(18) + .1, 'snap', 1.3); sfx(at(18, "it's"), 'low', .9)
@scene(19, 20, 'cut')
def d19(c, t):
    a, b, d, e = at(19, 'two') - .1, at(19, 'six') - .1, at(19, 'not') - .1, at(19, 'do', 1) - .1; c.move(U(t, T(19), T(20)), (960, 560, 1.1), (1000, 500, 1.45)); c.bg('hospital25', blur=1); c.tint = NOON; c.act('doc30', [(T(19), 0), (a, 2), (b, 1), (e, 2)], 1120, G - 10, 830); (pic(c, 'props30', 11, 520, 800, 560) if t < b else c.spr('p30act', 4, 520, G - 10, 560)); 
    c.text('2 ANGRY TENDONS', 960, 130, 80, a, b, col=YEL); c.text('6 WEEKS', 480, 220, 140, b, d, col=YEL, anim='slam'); c.text('0 PUSH-UPS', 480, 220, 120, d, e, col=WHT, box=(200, 30, 45)); say(c, 'DO YOU WANT\nTO KEEP THE ARM?', 520, 230, e, None, size=70)
sfx(at(19, 'two'), 'pop', .8); sfx(at(19, 'six'), 'slam', .8); sfx(at(19, 'not'), 'thud', .9); sfx(at(19, 'do', 1), 'low', .8)
@scene(20, 21, 'cut')
def d20(c, t): a, b = at(20, 'twenty') - .1, at(20, "you're") - .1; c.move(U(t, T(20), T(21)), (960, 600, 1.1), (900, 660, 1.4)); couch(c); c.spr('p30act', 4, 760, G - 10, 600, **c.breathe()); c.text(f'-${int(21000 * U(t, a, a + .9)):,}', 1390, 240, 170, a, b, col=YEL); c.text(f'-${0.35 * max(0, t - b) * 10:.2f}', 1390, 240, 150, b, None, col=YEL)
every(at(20, 'twenty'), at(20, 'twenty') + .9, .09, 'click', .5); every(at(20, "you're"), T(21), .5, 'clock', .8)
# ================= DAY 80 =================
card(T(21), 'DAY 80', 'THE LINE', 1.6)
LINE = ((0, 420, 720), (1, 700, 760), (2, 960, 690), (7, 1220, 760), (6, 1460, 660))
def line_(c, fr=None, dx=0): [c.spr('people30', n, x + dx, G - 40, h) for n, x, h in LINE]
@scene(21, 23, 'whip')
def e21(c, t):
    e = T(22); a, b, d = at(22, 'teacher') - .15, at(22, 'mailman') - .15, at(22, "nobody's") - .1; pk(c)
    if t < e: c.move(U(t, T(21), e), (960, 560, 1.0), (960, 580, 1.12)); pk(c); mach(c, 1740, G - 60, 380); line_(c, dx=-40); c.spr('p30act', 4, -500, G, 10, shadow=False)
    elif t < a: c.cam(960, 600, 1.12); pk(c); line_(c, dx=-40)
    elif t < b: c.move(U(t, a, b), (460, 560, 1.5), (440, 520, 1.6)); pk(c); line_(c)
    elif t < d: c.move(U(t, b, d), (740, 560, 1.5), (720, 520, 1.6)); pk(c); line_(c)
    else: c.move(U(t, d, T(23)), (960, 560, 1.2), (960, 560, 1.1)); pk(c); line_(c); c.text('...', 960, 170, 190, d, None, col=WHT, anim='fade')
sfx(at(21, 'and'), 'reveal', .7); sfx(at(22, 'teacher'), 'pop', .6); sfx(at(22, 'mailman'), 'pop', .6); sfx(at(22, "nobody's"), 'clock', .7)
@scene(23, 24, 'cut')
def e23(c, t):
    a, b, d, e = at(23, 'mister') - .1, at(23, 'he') - .1, at(23, 'he', 1) - .1, at(23, 'he', 3) - .1; c.move(U(t, T(23), T(24)), (960, 580, 1.15), (960, 660, 1.4)); pk(c); c.spr('people30', 6, 420, G - 40, 660); c.spr('people30', 7, 180, G - 40, 740); mach(c, 1560); c.act('b30act', [(T(23), 0), (a, 2), (d, 1)], 1000, G - 10, 800, amp=.008); c.text('MR BELL', 1330, 300, 110, a, b, col=YEL); c.text("DOESN'T COME UP", 960, 150, 90, e, None, col=YEL)
sfx(at(23, 'mister'), 'pop', .9); sfx(at(23, 'knees'), 'thud', .7); sfx(at(23, 'tries'), 'strain', .5); sfx(at(23, 'he', 3), 'low', .8)
@scene(24, 25, 'cut')
def e24(c, t):
    a, b = at(24, 'he', 1) - .1, at(24, 'for') - .1
    if t < b: c.move(U(t, T(24), b), (960, 580, 1.2), (960, 540, 1.35)); pk(c, 1); c.act('b30act', [(T(24), 1), (a, 2)], 900, G - 10, 820); c.text('$400', 1440, 240, 190, at(24, 'four') - .1, None, col=GRN, anim='slam')
    else: c.move(U(t, b, T(25)), (960, 540, 1.1), (960, 540, 1.25)); pk(c, 6, .15); pic(c, 'props30', 7, 960, 830, 560, rot=5 * math.sin(t * 2.5)); c.text('HEARING AID', 960, 170, 110, b + .1, None, col=YEL)
sfx(at(24, 'four'), 'slam', .8); sfx(at(24, 'for'), 'reveal', .7)
@scene(25, 26, 'cut')
def e25(c, t): c.move(U(t, T(25), T(26)), (700, 540, 1.3), (1180, 540, 1.3)); pk(c); line_(c)
every(T(25), T(26), .5, 'clock', .9)
# ================= DAY 100 =================
card(T(26), 'DAY 100', '10 A DAY', 1.7)
@scene(26, 27, 'whip')
def f26(c, t): q = at(26, 'so') - .1; c.move(U(t, T(26), T(27)), (960, 620, 1.1), (900, 600, 1.3)); pk(c); mach(c); (push(c, 'p30push', 760, G - 20, 1050, T(26), .8) if t < q else c.spr('p30act', 6, 800, G - 10, 560, **c.breathe())); pluses(c, T(26), q, .8); c.text('10. THAT\'S IT.', 440, 220, 100, at(26, 'ten') - .1, q, col=YEL); c.text('FREE TIME: A LOT', 470, 220, 84, q + .2, None, col=GRN)
coins(T(26), at(26, 'so'), .8, .4); sfx(at(26, 'so'), 'pop', .7)
def bell(c, x, w, t0, d, f=None): f = sheet('b30bench').fr[BEN[int(((c.t - t0) / d % 1) * 8)] if f is None else f]; c.shadow(x, G - 20, w * .9); c.fr(f, x - 23 * w / 560, G - 20, w / 560.)
@scene(27, 28, 'cut')
def f27(c, t):
    a, b, d = at(27, 'you', 1) - .1, at(27, 'hands') - .1, at(27, 'not') - .1
    if t < a: c.move(U(t, T(27), a), (960, 600, 1.1), (960, 620, 1.25)); pk(c); pic(c, 'props30', 2, lerp(500, 900, out3(U(t, T(27), T(27) + .6))), G - 20, 330); c.spr('p30act', 7 if False else 1, 1340, G - 10, 830) if False else c.spr('p30act', 6, 1350, G - 10, 560, flip=True); c.text('A BENCH', 440, 220, 120, at(27, 'bench') - .1, None, col=YEL)
    else: c.move(U(t, a, T(28)), (960, 640, 1.15), (960, 660, 1.3)); pk(c); bell(c, 900, 960, a, 2.4); c.spr('p30act', 6, 330, G - 10, 540); c.text('HANDS HIGH = EASY', 700, 170, 92, b, d, col=GRN); c.text('NOT ON THE FLOOR', 700, 170, 92, d, None, col=YEL)
sfx(at(27, 'bench'), 'thud', .8); sfx(at(27, 'hands'), 'ding', .7); sfx(at(27, 'not'), 'pop', .7)
@scene(28, 29, 'cut')
def f28(c, t): q = at(28, 'the') - .1; c.move(U(t, T(28), T(29)), (900, 640, 1.2), (1240, 640, 1.35)); pk(c); mach(c, 1640, on=False); bell(c, 820, 900, T(28), 1.5); c.text('NO PLING', 960, 170, 120, T(28) + .05, q, col=YEL); c.text('$0', 1500, 220, 190, q + .2, None, col=WHT)
sfx(T(28) + .9, 'thud', .5); sfx(at(28, 'pay'), 'low', .7)
_f29 = [at(29, 'five') - .1, at(29, 'six') - .1, at(29, 'you') - .1]
@scene(29, 30, 'cut')
def f29(c, t):
    c.move(U(t, T(29), T(30)), (960, 640, 1.12), (900, 640, 1.28)); pk(c); bell(c, 960, 960, T(29), 1.0); c.spr('p30act', 7 if t > _f29[2] else 6, 380, G - 10, 720 if t > _f29[2] else 540, **c.breathe(.014, 6)); k = max([i for i in range(3) if t >= _f29[i]], default=-1)
    if k >= 0: c.text(('5', '6', 'COUNTING. LOUD!')[k], 1000, 190, 220 if k < 2 else 100, _f29[k], None, col=(GRN, GRN, YEL)[k], anim='slam')
sfx(_f29[0], 'slam', .7); sfx(_f29[1], 'slam', .8); every(_f29[2], T(30), 1., 'clap', .6)
@scene(30, 31, 'cut')
def f30(c, t):
    a, b = at(30, 'the', 1) - .1, at(30, 'he', 1) - .1; c.move(U(t, T(30), T(31)), (900, 640, 1.12), (1040, 620, 1.28)); pk(c)
    x0, y0 = 1120, G - 20; P = lambda u, v: tuple(int(k) for k in c.P(u, v)); [(cv2.rectangle(c.cv, P(x0 + 120 * i - 6, y0 - 90 * (i + 1) - 6), P(x0 + 600, y0), (40, 46, 56), -1), cv2.rectangle(c.cv, P(x0 + 120 * i, y0 - 90 * (i + 1)), P(x0 + 600, y0), (120 + 34 * i, 134 + 34 * i, 146 + 34 * i), -1)) for i in range(3)]
    f = sheet('b30push').fr[cyc8(t, T(30), 1.1)]; c.fr(f, x0 - 200, y0 - 88, .92, rot=6); c.spr('people30', 1, 1560 if False else 330, G - 30, 780, rot=0); (c.text('ONE! TWO!', 480, 170, 100, b, None, col=GRN) if t > b else c.text('LOWER.', 960, 170, 120, at(30, 'lowest') - .1, a, col=YEL))
sfx(at(30, 'lowest'), 'pop', .8); sfx(at(30, 'he', 1), 'clap', .8); sfx(at(30, 'he', 1) + .9, 'clap', .8)
@scene(31, 32, 'cut')
def f31(c, t): a, b = at(31, 'then') - .1, at(31, 'two') - .1; c.move(U(t, T(31), T(32)), (960, 640, 1.1), (960, 620, 1.2)); pk(c, dark=.1 if t > b else 0); mach(c, on=t < b); (push(c, 'p30push', 760, G - 20, 1050, T(31), .9) if t < a else c.spr('p30act', 6, 800, G - 10, 560) if t < b else None); c.text('100 GOOD ONES', 520, 220, 100, T(31) + .1, a, col=GRN); c.text('STOP.', 460, 220, 150, a, b, col=YEL); [c.text(d, 230 + 210 * i, 420, 74, b, None, col=YEL if i in (2, 6) else GRN) for i, d in enumerate(('MO', 'TU', 'OFF', 'TH', 'FR', 'SA', 'OFF'))]
coins(T(31), at(31, 'then'), .9); sfx(at(31, 'stop'), 'slam', .7); sfx(at(31, 'two'), 'reveal', .7)
@scene(32, 33, 'cut')
def f32(c, t): q = at(32, 'they') - .1; c.move(U(t, T(32), T(33)), (900, 540, 1.2), (860, 480, 1.45)); pk(c, 2); c.spr('p30act', 1, 800, G - 10, 850, **c.breathe()); c.glow(800, 500, 260, (90, 255, 130), .3 + .15 * math.sin(t * 4)); c.text('MUSCLES = BANK', 1400, 330, 84, at(32, 'like') - .1, q, col=YEL); c.text('REST = PAYDAY', 1400, 330, 88, q, None, col=GRN)
sfx(at(32, 'bank'), 'pop', .8); sfx(at(32, 'pay'), 'coin', 1.)
# ================= DAY 200 =================
card(T(33), 'DAY 200', 'MR BELL', 1.7)
def crowd2(c): [c.spr('people30', n, x, G - 110, h) for n, x, h in ((0, 180, 680), (1, 420, 720), (2, 700, 650), (4, 1000, 730), (5, 1260, 690), (7, 1700, 720))]
_dn, _up = at(34, 'he') - .1, T(35) - .2
@scene(33, 34, 'whip')
def g33(c, t): a, b = at(33, 'on', 1) - .1, at(33, "he's") - .1; c.move(U(t, T(33), T(34)), (960, 640, 1.08), (980, 700, 1.3)); pk(c); crowd2(c); mach(c, 1560); push(c, 'b30push', 820, G - 10, 1080, 0, f=0); c.text('ON HIS TOES', 480, 200, 100, a, b, col=GRN); c.text('74 YEARS OLD', 480, 200, 110, b, None, col=YEL, anim='slam')
sfx(at(33, 'toes'), 'pop', .8); sfx(at(33, "he's"), 'slam', .9)
@scene(34, 35, 'cut')
def g34(c, t):
    a, b = at(34, 'one') - .1, at(34, 'two') - .1; c.move(U(t, T(34), T(35)), (960, 680, 1.2), (980, 740, 1.6)); pk(c, dark=.12); crowd2(c); mach(c, 1560); f = 0 if t < _dn else min(4, int((t - _dn) / .2)) if t < _up else (5, 6)[min(1, int((t - _up) / .1))]; c.tremble(2 if t > a else 0); push(c, 'b30push', 820, G - 10, 1080, 0, f=f); c.text('1' if t < b else '2', 420, 260, 260, a if t < b else b, None, col=YEL, anim='slam') if t > a else None
sfx(T(34), 'low', .8); sfx(_dn, 'riser', .7); sfx(at(34, 'one'), 'heart', 1.2); sfx(at(34, 'two'), 'heart', 1.4)
@scene(35, 36, 'cut')
def g35(c, t): c.cam(1000, 660, 1.25); pk(c); crowd2(c); mach(c, 1560); push(c, 'b30push', 820, G - 10, 1080, 0, f=7); plus(c, T(35) + .02, 1560, 480); c.flash(T(35), .25); c.text('PLING!', 960, 220, 220, T(35), None, col=YEL, anim='slam')
sfx(T(35) + .02, 'coin', 1.6); sfx(T(35) + .05, 'gong', .7)
@scene(36, 37, 'cut')
def g36(c, t): q = at(36, 'without') - .1; a = at(36, 'he') - .1; c.move(U(t, T(36), T(37)), (960, 600, 1.0), (960, 520, 1.3)); pk(c); [c.spr('people22', n, x, G - 60 - 40 * abs(math.sin(t * 6 + x)), h) for n, x, h in ((0, 220, 740), (2, 480, 660), (3, 1420, 660), (5, 1700, 740))]; c.spr('p30act', 7, 660, G - 30, 800, **c.breathe(.02, 9)); c.act('b30act', [(T(36), 3), (a, 0), (q, 5)], 1040, G - 10, 800, amp=.014, sp=7); confetti(c, T(36)); c.text('200 PEOPLE', 960, 140, 110, at(36, 'two') - .1, a, col=YEL); c.text('HE HEARS IT', 960, 140, 120, a, None, col=GRN, anim='slam')
sfx(T(36), 'clap', 1.); sfx(T(36) + .5, 'clap', .9); sfx(T(36) + 1., 'whistle', .5); sfx(at(36, 'he'), 'love', .9)
# ================= DAY 365 =================
card(T(37), 'DAY 365', 'THE LAST DAY', 1.7)
@scene(37, 38, 'whip')
def i37(c, t):
    a, b, d = at(37, "it's") - .1, at(37, 'a', 1) - .1, at(37, 'and') - .1; c.move(U(t, T(37), T(38)), (960, 560, 1.05), (960, 540, 1.2)); pk(c, 4, .1)
    if t < a: c.spr('p30act', 1, 700, G - 10, 850, **c.breathe()); c.text('$31,000', 1370, 380, 170, at(37, 'thirty') - .1, None, col=GRN, anim='slam')
    else:
        pic(c, 'props30', 4, 480, 860, 480); (door_(c, 960, 860), None) if t > b else None; pic(c, 'props30', 7, 1450, 830, 380) if t > d else None; [c.text(s, x, 260, 66, q, None, col=YEL) for s, x, q in (('WASHING\nMACHINE', 480, a), ('PIZZA\nDOOR', 960, b + .2), ('HEARING\nAID', 1450, d))]
def door_(c, x, y): P = lambda u, v: tuple(int(k) for k in c.P(u, v)); [cv2.rectangle(c.cv, P(x - 130 - e, y - 500 - e), P(x + 130 + e, y), col, -1) for e, col in ((10, (24, 30, 46)), (0, (60, 70, 190)))]; cv2.rectangle(c.cv, P(x - 80, y - 440), P(x + 80, y - 250), (230, 220, 190), -1); cv2.circle(c.cv, P(x + 95, y - 220), int(14 * c.z), (80, 210, 240), -1, cv2.LINE_AA)
sfx(at(37, 'thirty'), 'slam', .9); sfx(at(37, "it's"), 'pop', .8); sfx(at(37, 'a', 1), 'knock', .8); sfx(at(37, 'and'), 'ding', .7)
_off = at(38, 'off') - .05
@scene(38, 39, 'cut')
def i38(c, t): c.move(U(t, T(38), T(39)), (1100, 620, 1.2), (1300, 700, 1.6)); pn(c); mach(c, 1400, on=t < _off); c.text('12:00 AM', 420, 200, 120, T(38) + .1, _off, col=YEL); c.fade(.35 * U(t, _off, _off + .4)) if t > _off else None
sfx(T(38) + .1, 'gong', .6); sfx(_off, 'click', 1.4); sfx(_off + .1, 'low', 1.)
@scene(39, 40, 'cut')
def i39(c, t): a = at(39, 'the') - .1; c.move(U(t, T(39), T(40)), (960, 580, 1.05), (960, 560, 1.25)); pn(c); [c.spr('people30', n, x, G - 60, h) for n, x, h in ((0, 260, 700), (1, 520, 740), (4, 1360, 750), (7, 1640, 740))]; c.spr('b30act', 0 if False else 7, 940, G - 20, 780, **c.breathe())
sfx(at(39, 'teacher'), 'pop', .5); sfx(at(39, 'mister'), 'pop', .5)
_i = [T(40), at(40, 'you', 1) - .1, at(40, 'you', 2) - .1]
@scene(40, 42, 'cut')
def i40(c, t):
    e = T(41); a, b = at(41, 'no') - .1, at(41, 'no', 1) - .1; c.move(U(t, T(40), T(42)), (960, 660, 1.15), (960, 740, 1.6)); pn(c); mach(c, on=False); f = 0 if t < _i[1] else min(4, int((t - _i[1]) / .13)) if t < _i[2] else [4, 5, 6, 7][min(3, int((t - _i[2]) / .13))]; push(c, 'p30push', 760, G - 20, 1050, 0, f=f); c.glow(760, 760, 420, (170, 190, 255), .22); c.text('NO SOUND' if t < b else 'NO DOLLAR', 480, 240, 100, a if t < b else b, None, col=WHT) if t > a else None
sfx(_i[1], 'whoosh', .4); sfx(_i[2] + .1, 'thud', .6); sfx(T(41) + .1, 'low', .7)
_one = at(42, 'one', -1) - .08
@scene(42, 43, 'cut')
def i42(c, t):
    c.move(U(t, T(42), T(43)), (1100, 580, 1.2), (1180, 520, 1.5)); pn(c); push(c, 'p30push', 560, G - 20, 1000, 0, f=7); c.spr('b30act', 0 if t < _one else 6, 1260, G - 20, 800, **c.breathe()); (c.shake(_one, 10, .4), c.radial(1260, 400, .35), c.text('ONE!', 560, 240, 260, _one, None, col=YEL, anim='slam')) if t > _one else None
sfx(_one, 'boom', .9); sfx(_one + .05, 'love', 1.)
@scene(43, 44, 'cut')
def i43(c, t): c.move(U(t, T(43), T(44)), (960, 640, 1.05), (960, 620, 1.2)); pn(c); push(c, 'p30push', 560, G - 40, 820, T(43), .9); push(c, 'b30push', 1360, G - 20, 860, T(43) + .15, .9); [c.spr('people30', n, x, G - 190, h) for n, x, h in ()]; c.text('1 HOUR. $0.', 960, 190, 130, T(43) + .1, None, col=GRN)
reps(T(43), T(44), .9)
# ================= HONEST =================
card(T(44), 'HONEST', 'PART', 1.3)
@scene(44, 45, 'whip')
def z44(c, t): c.move(U(t, T(44), T(45)), (960, 600, 1.1), (1100, 620, 1.3)); pk(c); al = 1 - U(t, at(44, 'no') + .1, at(44, 'no') + .9); pic(c, 'props30', 0, 1400, G - 40, 440, alpha=al); c.spr('p30act', 6, 760, G - 10, 560, **c.breathe()); c.text('NO MACHINE', 960, 170, 110, at(44, 'no') - .1, None, col=YEL)
sfx(at(44, 'no'), 'magic', .6)
@scene(45, 46, 'cut')
def z45(c, t):
    a, b = at(45, 'tendons') - .1, at(45, 'if') - .1; c.move(U(t, T(45), T(46)), (960, 540, 1.1), (960, 540, 1.2)); pk(c, 6, .2)
    if t < b:
        box(c, 460, 250, 1000, 620, .8); u = U(t, a, a + 2.2); n = 40; [cv2.polylines(c.cv, [np.array([[520 + int(880 * k / n * 1.0), int(800 - h * (k / n) ** p)] for k in range(int(n * u) + 1)], np.int32)], False, col, 16, cv2.LINE_AA) for h, p, col in ((470, .6, (90, 235, 100)), (190, 1.1, (60, 150, 255)))] if u > 0 else None; label(c, 'MUSCLE', 1180, 330, 60, GRN); label(c, 'TENDON', 1240, 730, 60, YEL)
        if t < a: c.spr('p30act', 3, 960, G + 60, 850)
    else: c.text('30', 640, 440, 260, b, None, col=GRN); c.text('500', 1260, 440, 280, at(45, 'five') - .1, None, col=YEL, anim='slam'); cv2.arrowedLine(c.cv, (800, 440), (980, 440), (255, 255, 255), 18, cv2.LINE_AA, tipLength=.35); c.text('IN 1 MONTH = OUCH', 960, 700, 90, at(45, 'something') - .1, None, col=WHT, box=(200, 30, 45))
sfx(at(45, 'tendons'), 'riser', .4); sfx(at(45, 'five'), 'slam', .9); sfx(at(45, 'complain'), 'creak', 1.2)
@scene(46, 47, 'cut')
def z46(c, t): a, b = at(46, 'take') - .1, at(46, 'the') - .1; c.move(U(t, T(46), T(47)), (960, 560, 1.1), (960, 540, 1.25)); pk(c, 2); (push(c, 'p30push', 900, G - 20, 1100, T(46), 1.1) if t < a else c.spr('p30act', 6, 700, G - 10, 580, **c.breathe())); c.text('+ A LITTLE', 960, 180, 120, T(46) + .1, a, col=GRN); c.text('2-3 DAYS OFF', 1330, 330, 110, a, None, col=YEL); c.text('= GROWING', 1330, 470, 110, b, None, col=GRN)
words_sfx(46, ['little', 'two', 'growing'])
@scene(47, 48, 'cut')
def z47(c, t): a, b = at(47, 'start') - .1, at(47, 'then') - .1; c.move(U(t, T(47), T(48)), (960, 640, 1.12), (960, 660, 1.25)); pk(c); (bell(c, 960, 1000, T(47), 1.8) if t < b else push(c, 'b30push', 900, G - 20, 1080, b, 1.2)); c.text('1. BENCH OR WALL', 960, 170, 100, a, b, col=YEL); c.text('2. LOWER', 960, 170, 120, b, None, col=GRN)
sfx(at(47, 'start'), 'pop', .8); sfx(at(47, 'then'), 'ding', .8)
@scene(48, 49, 'cut')
def z48(c, t): a = at(48, 'when') - .1; b = at(48, 'it') - .1; c.move(U(t, T(48), T(49)), (960, 580, 1.1), (900, 540, 1.3)); pk(c, 2, .1 if t > b else 0); c.spr('p30act', 1 if t < b else 3, 700, G - 10, 840, **c.breathe()); bills(c, 8); c.text('FUN + $', 1380, 300, 140, a, None, col=GRN); c.text('= WORK', 1380, 460, 140, b, None, col=YEL)
sfx(at(48, 'paid'), 'coin', .9); sfx(at(48, 'it'), 'low', .7)
@scene(49, 50, 'cut')
def z49(c, t): a, b = at(49, 'zero') - .1, at(49, "that's") - .1; c.move(U(t, T(49), T(50)), (960, 640, 1.08), (960, 620, 1.2)); pk(c, 0); c.tint = SUNSET; push(c, 'p30push', 560, G - 40, 820, T(49), .9); push(c, 'b30push', 1380, G - 20, 860, T(49) + .15, .9); c.text('$0', 960, 210, 230, a, b, col=YEL, anim='slam'); c.text('10 YEARS LATER: STILL HERE', 960, 180, 84, at(49, 'ten') - .1, None, col=GRN)
sfx(at(49, 'zero'), 'slam', .8); sfx(at(49, 'ten'), 'ding', .7); reps(T(49), T(50), .9)
_z5 = at(50, "that") - .1
@scene(50, NP, 'cut')
def z50(c, t):
    a = at(50, 'write') - .1; q = at(50, "that") - .1; c.move(U(t, T(50), DUR), (960, 640, 1.08), (960, 660, 1.2)); pk(c); mach(c); push(c, 'p30push', 760, G - 20, 1050, T(50), .8); pluses(c, T(50), q, .8); c.text('HOW MANY TODAY?', 800, 180, 110, T(50) + .3, a, col=YEL); c.text('COMMENT + SUBSCRIBE', 800, 180, 92, a, q, col=GRN); c.text("THAT ONE'S FREE", 800, 180, 110, q, None, col=YEL)
coins(T(50), _z5, .8, .45); sfx(at(50, 'subscribe'), 'ding', .8); sfx(_z5, 'reveal', .7)
MUSIC = [(0, T(5), 126, 'maj', 'up'), (T(5), T(9), 110, 'maj', 'warm'), (T(9), T(14), 128, 'maj', 'up'), (T(14), T(18), 124, 'am', 'build'), (T(18), T(21), 82, 'am', 'sad'), (T(21), T(26), 88, 'am', 'mystery'), (T(26), T(33), 116, 'maj', 'warm'), (T(33), T(35), 104, 'am', 'build'), (T(36), T(38), 128, 'maj', 'epic'), (T(38), T(42), 74, 'am', 'sad'), (T(42) + 2, T(44), 92, 'maj', 'love'), (T(44), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
