# NeonFit 36 - What If You Had to Push Your Car to Work Every Day for a Year?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(p36act='mid', boss36='feet', old36='mid', props36='mid', people22='feet', mom21='feet', doc30='feet', people28='feet', people30='feet')
K.REFH.update(p36act=800, boss36=790, old36=790, p36push=770, push36=770)
MORN = (1.04, .96, .88); NT = (.58, .62, .92); SN = (.66, .7, .96)
GY = G - 22
def town(c, tint=None, dark=0., blur=0): c.bg('sidetown', tint=tint, dark=dark, blur=blur); c.tint = MORN
def snowy(c, dark=0.): c.bg('sidesnow', tint=(.62, .66, .95), dark=dark); c.tint = SN
def me(c, i, x, h=790, y=G - 10, **k): c.spr('p36act', i, x, y, h, **{**c.breathe(), **k})
def boss(c, i, x, h=780, y=G - 10, **k): c.spr('boss36', i, x, y, h, **{**c.breathe(), **k})
def old(c, i, x, h=780, y=G - 10, **k): c.spr('old36', i, x, y, h, **{**c.breathe(), **k})
def car(c, x, w=1120, y=GY, i=0, jit=1., dog=False, tint=None):   # x = the back bumper
    f = sheet('props36').fr[i]; k = w / f.w; b = jit * 2.5 * math.sin(c.t * 23); c.shadow(x + w / 2, y + 4, w * 1.05)
    if dog: g = sheet('props36').fr[4]; c.fr(g, x + w * .60, y - f.h * k * .43 + b, w * .26 / g.w, tint=tint)
    c.fr(f, x + w / 2, y + b, k, tint=tint)
def pu(c, n, i, X, h, y=GY, **k):   # the hands touch X
    s = sheet(n); f = s.fr[i % len(s.fr)]; q = h / s.ref; ww = f.mips[0][1].shape[1] if False else f.w; c.shadow(X - ww * q * .55, y, h * .6); c.fr(f, X - (ww - f.ax) * q + 14, y, q, **k)
def push(c, X, h=600, cy=1.3, **k): f = int((c.t / cy % 1) * 8); pu(c, 'p36push', f, X, h, GY - 4 * abs(math.sin(c.t * 2 * math.pi / cy)), **k)
def strain(c, X, h=600): f = sheet('p36act').fr[0]; q = h / 800; c.shadow(X - f.w * q * .5, GY, h * .6); c.fr(f, X - f.w * q * .5 + 14, GY, q, flip=True, rot=.8 * math.sin(c.t * 40))
def tilt(c, a, z=1.2, y=60): M = cv2.getRotationMatrix2D((960, 540), a, z); M[1, 2] += y; c.cv[:] = cv2.warpAffine(c.cv, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def crowd(c, X, L, h=560, cy=1.3, gap=120):   # people push shoulder to shoulder behind X
    for j, n in reversed(list(enumerate(L))): b = 5 * abs(math.sin(c.t * 2 * math.pi / cy + j)); pu(c, 'push36', n, X - gap * j - (30 if j % 2 else 0), h * (.78 if n == 2 else .88 if n == 3 else 1), GY - (26 if j % 2 else 0) - b, rot=1.5 * math.sin(c.t * 2 * math.pi / cy + j))
def blz(c, n=130): c.fall('snow', 110, 2.); rain(c, n, .05, 16, -36, 560, (255, 250, 245))
def stars(c, x, y, r=150): [c.fr(text_fr('*', int(110 * c.z), YEL, 4, F_TITLE, None), *c.P(x + r * math.cos(c.t * 4 + k * 1.57), y + .35 * r * math.sin(c.t * 4 + k * 1.57)), 1, world=False) for k in range(4)]
def siren(c, x, y): on = int(c.t * 5) % 2; c.glow(x, y, 330, (255, 60, 60) if on else (70, 120, 255), .6)
# ---------- MONTH / TIME ----------
YK = [(T(13), 'WEEK 3', '2:00'), (T(14), 'WEEK 3', '1:10'), (T(17), 'MONTH 3', '1:10'), (T(19), 'MONTH 3', '0:50'), (at(19, 'then') - .1, 'MONTH 3', '0:40'), (T(22), 'MONTH 6', '0:35'), (T(27), 'MONTH 9', '0:30')]
HON = [(T(13) + 1.8, T(16)), (T(17) + 1.8, T(20)), (T(22) + 1.8, T(24)), (T(27) + 1.8, T(28))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    m, s = [(m, s) for q, m, s in YK if t >= q][-1]; x = 1920 - 540; box(c, x, 36, 500, 150); label(c, m, x + 252, 84, 62, YEL); label(c, f'TO WORK: {s}', x + 252, 146, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
_p0 = at(0, 'pushed') - .1
@scene(0, 1)
def h0(c, t):
    q = at(0, 'every') - .1
    if t < _p0: c.move(U(t, 0, _p0), (960, 640, 1.05), (960, 660, 1.2)); town(c); car(c, 420, 1120, jit=0); me(c, 7, 280, 640, flip=True); c.text('CLICK.', 960, 220, 170, at(0, 'died') - .15, None, col=WHT)
    else: c.pan = 150 * (t - _p0); c.cam(960, 640, lerp(1.05, 1.15, U(t, _p0, T(1)))); town(c); car(c, 720, 1050); push(c, 740); c.text('PUSH IT', 960, 200, 180, _p0, q, col=YEL, anim='slam'); c.text('EVERY DAY. 1 YEAR.', 960, 130, 120, q, None, col=YEL)
sfx(at(0, 'died'), 'click', 1.2); sfx(_p0, 'slam', .9); sfx(at(0, 'every'), 'slam', .7); steps(_p0, T(1), .65)
@scene(1, 2, 'cut', walk=(1.3, 150))
def h1(c, t): q = [at(1, 'two') - .1, at(1, 'three') - .1, at(1, 'one') - .1]; c.cam(960, 660, lerp(1.1, 1.2, U(t, T(1), T(2)))); town(c, (1.05, .92, .82)); car(c, 720, 1050); push(c, 740); [c.text(s, x, 130, 92, q[i], None, col=(YEL, WHT, GRN)[i]) for i, (s, x) in enumerate((('2 MILES', 360), ('3,000 LB', 940), ('1 BAD IDEA', 1540)))]
[sfx(at(1, w), 'pop', .9) for w in ('two', 'three', 'one')]; steps(T(1), T(2), .65)
_2 = [T(2), at(2, 'then') - .1, at(2, 'then', 1) - .1]
@scene(2, 3, 'cut', walk=(1.3, 150))
def h2(c, t):
    k = max(i for i in range(3) if t >= _2[i]); c.cam(960, 650, 1.05); town(c)
    if k < 2: [c.spr('people22', n, x - 150 * (t - T(2)) * 1.0, G - 130, h) for n, x, h in ((0, 1250, 600), (2, 1500, 520), (3, 1750, 500))]
    car(c, 800, 1020); (crowd(c, 820, (0, 7, 5, 1)) if k == 2 else push(c, 820)); c.text(('HA HA HA', 'REC', 'HELP')[k], 960, 200, 150, _2[k], None, col=(WHT, WHT, GRN)[k]); (cv2.circle(c.cv, (740, 200), 30, (50, 50, 235), -1, cv2.LINE_AA) if k == 1 and int(t * 3) % 2 else None)
sfx(T(2), 'pop', .7); sfx(_2[1], 'click', 1.); sfx(_2[2], 'reveal', .8); steps(T(2), T(3), .65)
@scene(3, 4, 'whip')
def h3(c, t): q = at(3, 'and', 1) - .1; c.cam(960, 640, lerp(1.0, 1.12, U(t, T(3), T(4)))); snowy(c, .1); car(c, 520 + (150 * (t - q) * 0), 980, i=1, jit=t < q); siren(c, 1290, 560) if t < q else None; tilt(c, 9); blz(c); c.text('IT STOPS.', 960, 210, 150, q, None, col=YEL)
sfx(T(3), 'alarm', .5); sfx(T(3) + .6, 'alarm', .5); sfx(at(3, 'stops'), 'creak', .8); sfx(at(3, 'and', 1), 'low', 1.); sfx(T(3), 'rain:8', .4)
@scene(4, 5, 'cut')
def h4(c, t): c.move(U(t, T(4), T(5)), (960, 560, 1.1), (960, 480, 1.5)); c.bg('hill36'); c.tint = SN; me(c, 7, 960, 820); blz(c, 80)
sfx(at(4, 'knows'), 'reveal', .7)
# ================= MONDAY =================
card(T(5), 'BRENDA', 'MONDAY MORNING', 1.7)
@scene(5, 6, 'whip')
def a5(c, t): a, b, d = at(5, "she's") - .1, at(5, "she's", 1) - .1, at(5, 'click') - .1; c.move(U(t, T(5), T(6)), (960, 620, 1.0), (960, 660, 1.15)); town(c); car(c, 400, 1200, jit=0); c.text('BROWN', 960, 230, 120, a, b, col=(200, 140, 80)); c.text('OLDER THAN YOU', 960, 230, 110, b, d, col=YEL); c.text('CLICK.', 960, 230, 170, d, None, col=WHT, anim='slam')
sfx(a_ := at(5, "she's") - .1, 'pop', .6); sfx(at(5, "she's", 1), 'pop', .6); sfx(at(5, 'click'), 'click', 1.5)
@scene(6, 7, 'cut')
def a6(c, t):
    q = at(6, 'eighteen') - .1; b = at(6, 'and') - .1; c.move(U(t, T(6), T(7)), (960, 600, 1.1), (960, 580, 1.25)); c.bg('garage21', blur=0 if t < q else 4); c.tint = WARM
    if t < q: c.spr('people30', 7, 620, G - 20, 820, **c.breathe()); c.shadow(1260, G - 10, 560); pic(c, 'props36', 8, 1260, G - 10, 420); [c.fr(sheet('props36').fr[8], 0, 0, .001) for _ in ()]; c.text('...', 960, 230, 190, b, None, col=WHT, anim='fade')
    else: pic(c, 'props36', 8, 960, 900, 420); c.text('$1,800', 960, 280, 260, q, None, col=YEL, anim='slam')
sfx(at(6, 'opens'), 'creak', .8); sfx(at(6, 'closes') + .2, 'thud', .5); sfx(at(6, 'eighteen'), 'boom', .9)
@scene(7, 8, 'cut')
def a7(c, t): q = at(7, 'and') - .1; b = at(7, 'one') - .1; d = at(7, 'and', 1) - .1; c.move(U(t, T(7), T(8)), (960, 560, 1.1), (960, 540, 1.3)); (town(c, blur=2), me(c, 1, 760)) if t < q else (c.bg('office29', blur=1), setattr(c, 'tint', NOON), boss(c, 1, 760)); c.text('$60', 1400, 280, 200, at(7, 'sixty') - .15, q, col=YEL); say(c, '1 MORE TIME LATE...', 1380, 260, b, d, size=66); say(c, "YOU'RE OUT.", 1380, 260, d, None, size=96)
sfx(at(7, 'sixty'), 'coin', .8); sfx(at(7, 'one'), 'pop', .7); sfx(at(7, 'and', 1), 'thud', .9)
@scene(8, 9, 'cut')
def a8(c, t): a, b = at(8, 'but') - .1, at(8, 'and') - .1; c.move(U(t, T(8), T(9)), (960, 620, 1.05), (900, 640, 1.2)); town(c); car(c, 620, 1100, jit=0); me(c, 7 if t < a else 1, 330, 640); [c.text(s, 960, 210 + 0 * i, 96, q, e, col=(GRN, YEL, WHT)[i]) for i, (s, q, e) in enumerate((('WALK?', T(8) + .2, a), ('EMPTY PARKING = $$$', a, b), ('ALL YOUR TOOLS: TRUNK', b, None)))]
sfx(T(8) + .2, 'pop', .7); sfx(at(8, 'but'), 'coin', .7); sfx(at(8, 'and'), 'clank', .7)
@scene(9, 10, 'cut')
def a9(c, t): q = at(9, 'and') - .1; c.move(U(t, T(9), T(10)), (700, 640, 1.3), (760, 660, 1.5)); town(c); car(c, 760, 1100, jit=0); pu(c, 'p36push', 0, 780, 620) if t < q else strain(c, 780, 620)
sfx(at(9, 'hands'), 'thud', .7); sfx(at(9, 'push'), 'strain', .7)
_m = at(10, 'and') - .1
@scene(10, 11, 'cut')
def a10(c, t):
    a, b = at(10, 'nothing', 1) - .1, at(10, 'you') - .1; x = 700 + 60 * max(0, t - at(10, 'brenda') + .2); c.move(U(t, T(10), T(11)), (860, 640, 1.2), (900, 640, 1.05)); c.tremble(3 if t < _m else 0); town(c); car(c, x, 1100, jit=t > _m); strain(c, x + 20, 620) if t < at(10, 'brenda') - .2 else push(c, x + 20, 620, 2.); stars(c, 520, 330) if b < t < _m else None; c.text('NOTHING.', 1250, 230, 130, T(10), a, col=WHT); c.text('NOTHING.', 1250, 230, 150, a, b, col=WHT); c.text('SHE MOVES!', 1200, 200, 150, at(10, 'brenda') - .1, None, col=GRN, anim='slam')
sfx(T(10), 'strain', .7); sfx(at(10, 'nothing', 1), 'strain', .8); sfx(at(10, 'stars'), 'magic', .5); sfx(_m, 'riser', .4); sfx(at(10, 'brenda'), 'creak', 1.); sfx(at(10, 'brenda') + .1, 'reveal', .9)
@scene(11, 12, 'cut', walk=(1.3, 160))
def a11(c, t):
    a, b = at(11, 'starting') - .1, at(11, 'when') - .1; c.cam(960, 640, 1.05); town(c); car(c, 720, 1050); push(c, 740)
    if t > a: x0 = 1150; box(c, 860, 110, 940, 250, .75); [(label(c, s, 1010, 180 + 100 * i, 54), cv2.rectangle(c.cv, (1160, 155 + 100 * i), (int(1160 + w * out3(U(t, q, q + .5))), 205 + 100 * i), col, -1)) for i, (s, w, q, col) in enumerate((('START', 580, a, (60, 60, 235)), ('ROLL', 190, b, (90, 235, 100)))) if t > q]
sfx(at(11, 'starting'), 'thud', .8); sfx(at(11, 'when'), 'ding', .8); steps(T(11), T(12), .65)
@scene(12, 13, 'cut')
def a12(c, t): q = at(12, 'your', 1) - .1; b = at(12, 'and') - .1; c.move(U(t, T(12), T(13)), (900, 620, 1.05), (900, 600, 1.2)); (town(c, (1.05, .9, .8)), car(c, 900, 1050, jit=0), me(c, 2, 560, 640)) if t < q else (c.bg('office29'), setattr(c, 'tint', NOON), boss(c, 1 if t < b else 0, 900)); c.text('2 HOURS', 960, 200, 150, T(12) + .05, q, col=YEL, anim='slam')
sfx(T(12) + .05, 'slam', .8); sfx(at(12, 'knees'), 'thud', .8); sfx(at(12, 'sandwich') + .2, 'splash', .3); sfx(at(12, 'drops'), 'pop', .8)
# ================= WEEK 3 =================
card(T(13), 'WEEK 3', 'THE TECHNIQUE', 1.6)
_13 = [at(13, 'you', 1) - .1, at(13, 'straight') - .1, at(13, 'small') - .1, at(13, 'you', 2) - .1]
@scene(13, 14, 'whip', walk=(1.1, 200))
def b13(c, t): c.cam(960, 640, 1.05); town(c); car(c, 900, 1000); push(c, 920, 660, 1.1); a = at(13, 'arms') - .1; c.text('ARMS = STEERING', 960, 330, 92, at(13, 'arms', 1) - .1, _13[0], col=WHT); [c.text(s, 1440, 330 + 110 * i, 76, q, None, col=(YEL, WHT, GRN, YEL)[i]) for i, (s, q) in enumerate(zip(('LEAN', 'STRAIGHT BACK', 'SMALL STEPS', 'PUSH THE ROAD'), _13))]; c.glow(640, 820, 210, (90, 255, 130), .45) if t > _13[3] else None
[sfx(q, 'pop', .8) for q in _13]; steps(T(13), T(14), .55)
@scene(14, 15, 'cut', walk=(1.05, 220))
def b14(c, t): q = at(14, 'become') - .1; c.cam(960, 640, 1.08); town(c); car(c, 720, 1050); push(c, 740, 600, 1.05); c.text('2:00' if t < q else '1:10', 1180, 250, 220, T(14) if t < q else q, None, col=WHT if t < q else GRN, anim='slam')
sfx(at(14, 'become'), 'slam', .8); steps(T(14), T(15), .52)
@scene(15, 16, 'cut')
def b15(c, t): q = at(15, 'you', 1) - .1; b = at(15, 'you', 1) - .1; n = [w for w in PW[15] if _nm2(w[0]) == 'you']; b = n[-1][1] - .1; c.pan = 60 * (t - T(15)); c.cam(960, 640, 1.0); town(c); car(c, 720, 950); push(c, 740, 560, 1.8); tilt(c, 12 * U(t, T(15) + .3, b + .2), 1.0 + .24 * U(t, T(15) + .3, b + .2)); c.text('1 HILL', 480, 230, 130, T(15) + .1, b, col=YEL); c.text('YOU NOTICE.', 480, 230, 120, b, None, col=WHT)
def _nm2(s): return re.sub(r"[^a-z']", '', s.lower())
sfx(T(15) + .1, 'low', .8); sfx(at(15, 'notice', 1), 'strain', .6)
def hillpush(c, t, t0, snow=0, i=0, w=950):   # wood, breathe, three steps
    c.pan = 0; k = ((t - t0) / 2.4) % 1; n = int((t - t0) / 2.4); go = clamp((k - .5) / .5); c.pan = 110 * (n + ease(go)); c.cam(960, 640, 1.); (snowy(c) if snow else town(c, (1.03, .92, .84))); car(c, 720, w, i=i, jit=go > 0)
    if k < .5: pic(c, 'props36', 2, 700 + w * (.17 if i == 0 else .2), GY + 6, 62)
    return k, go
_16 = [at(16, 'on') - .1, at(16, 'wood') - .1]
@scene(16, 17, 'cut')
def b16(c, t):
    q = at(16, 'wood', 1) - .1; k, go = hillpush(c, t, q - 2.4 * 5); (push(c, 740, 560, .9) if go > 0 else pu(c, 'p36push', 0, 740, 560)); tilt(c, 12, 1.24); c.text('HEAVY', 480, 230, 130, at(16, 'heavy') - .1, at(16, 'you') - .1, col=YEL)
    if t > at(16, 'you') - .1: a = [at(16, 'you') - .1 if t < q else q, at(16, 'breathe') - .1 if t < q else at(16, 'breathe', 1) - .1, at(16, 'do') - .1 if t < q else at(16, 'three', 1) - .1]; j = max(i for i in range(3) if t >= a[i]) if t >= a[0] else 0; c.text(('WOOD', 'BREATHE', '3 STEPS')[j], 480, 230, 140, a[j], None, col=(YEL, (150, 220, 255), GRN)[j])
sfx(at(16, 'heavy'), 'thud', .8); [sfx(at(16, 'wood', n), 'knock', 1.) for n in (0, 1)]; [every(at(16, w, n), at(16, w, n) + .9, .3, 'step', .8) for w, n in (('three', 0), ('three', 1))]
# ================= MONTH 3 =================
card(T(17), 'MONTH 3', 'NEW LEGS', 1.6)
@scene(17, 18, 'whip')
def d17(c, t): c.move(U(t, T(17), T(18)), (960, 760, 1.4), (960, 800, 1.8)); town(c, blur=1); me(c, 7, 960, 830); c.glow(960, 850, 280, (90, 255, 130), .45 + .12 * math.sin(t * 6)); c.text('WHOSE LEGS?', 480, 330, 100, at(17, 'somebody') - .2, None, col=YEL)
sfx(at(17, 'legs'), 'magic', .7); sfx(at(17, 'somebody'), 'pop', .7)
@scene(18, 19, 'cut', walk=(1., 240))
def d18(c, t): q = at(18, 'a') - .1; c.cam(960 if t < q else 1250, 640 if t < q else 600, 1.08 if t < q else 1.4); town(c); car(c, 820, 1050, dog=t > q); push(c, 840, 600, 1.); pu(c, 'push36', 2, 640, 430, GY - 5 * abs(math.sin(t * 6))); pu(c, 'push36', 3, 440, 500, GY - 5 * abs(math.sin(t * 6 + 1))); c.text('THE DRIVER', 1200, 330, 100, q + .3, None, col=YEL)
sfx(at(18, 'kids'), 'pop', .7); sfx(at(18, 'a') + .1, 'bark', .9); sfx(at(18, 'seat'), 'bark', .7); steps(T(18), T(19), .5)
@scene(19, 20, 'cut', walk=(.85, 330))
def d19(c, t): q = at(19, 'then') - .1; c.cam(960, 640, 1.08); town(c); car(c, 760, 1050, dog=True); push(c, 780, 600, .85); c.speed(.25, 18); c.text('50' if t < q else '40', 420, 270, 260, T(19) if t < q else q, None, col=YEL if t < q else GRN, anim='slam')
sfx(T(19) + .02, 'slam', .7); sfx(at(19, 'then'), 'slam', .8); steps(T(19), T(20), .42)
@scene(20, 21, 'cut')
def d20(c, t): q = at(20, "it's") - .1; c.move(U(t, T(20), T(21)), (960, 560, 1.05), (960, 560, 1.2)); town(c, blur=5, dark=.1); pic(c, 'props36', 6, 960, 860, 480 + 10 * math.sin(t * 4)); c.text('$1,800', 960, 230, 190, at(20, 'eighteen') - .1, q, col=GRN, anim='slam'); c.text('IN THE GLOVE BOX', 960, 230, 110, q, None, col=YEL)
sfx(at(20, 'eighteen'), 'coin', 1.); sfx(at(20, "it's"), 'click', .9)
@scene(21, 22, 'cut')
def d21(c, t): q = at(21, 'and', 1) - .1; c.move(U(t, T(21), T(22)), (900, 600, 1.1), (780, 640, 1.35)); town(c, (1.06, .92, .8)); car(c, 760, 1100, jit=0, dog=True); (me(c, 1, 420, 640) if t < q else pu(c, 'p36push', 0, 780, 620)); say(c, 'TODAY I CALL THE MECHANIC.', 960, 170, at(21, 'today') - .1, q, size=66, col=(200, 140, 20)); c.text('...', 960, 170, 180, q, None, col=WHT, anim='fade')
sfx(at(21, 'today'), 'pop', .6); sfx(at(21, 'hands'), 'thud', .7); sfx(at(21, 'hands') + .1, 'warm', .8)
# ================= MONTH 6 =================
card(T(22), 'MONTH 6', 'THINGS YOU SEE', 1.6)
@scene(22, 23, 'whip', walk=(1.05, 220))
def e22(c, t): c.cam(960, 640, lerp(1.05, 1.2, U(t, T(22), T(23)))); town(c, (.95, .82, .85)); c.tint = (1., .9, .88); car(c, 760, 1050, dog=True); push(c, 780, 600, 1.05)
steps(T(22), T(23), .52); sfx(at(22, 'see'), 'mystery', .6)
@scene(23, 24, 'cut')
def e23(c, t): q = at(23, 'the', 1) - .1; c.move(U(t, T(23), q) if t < q else U(t, q, T(24)), (960, 560, 1.1), (960, 520, 1.35)); (c.bg('cafe29', tint=(.9, .8, .7)), c.spr('push36', 0, -900, G, 10, shadow=False), c.glow(960, 330, 420, (255, 200, 110), .3)) if t < q else (c.bg('town', tint=(.6, .62, .82)), window(c, t)); c.text('5:00 AM', 960, 330, 150, at(23, 'five') - .1, q, col=YEL); c.text('No. 12', 480, 250, 120, at(23, 'number') - .1, None, col=WHT) if t > q else None; c.text('SINCE TUESDAY', 480, 390, 84, at(23, 'since') - .1, None, col=YEL)
def window(c, t): P = lambda a, b: tuple(int(v) for v in c.P(a, b)); [cv2.rectangle(c.cv, P(1000 - e, 260 - e), P(1500 + e, 820 + e), col, -1) for e, col in ((26, (28, 34, 50)), (14, (120, 160, 200)), (0, (70, 86, 130)))]; [cv2.line(c.cv, P(1000 + 42 * k, 262), P(1000 + 42 * k + 6, 818), (52, 64, 104), max(2, int(8 * c.z)), cv2.LINE_AA) for k in range(12)]; cv2.line(c.cv, P(1250, 260), P(1250, 820), (34, 42, 70), int(10 * c.z)); cv2.line(c.cv, P(960, 850), P(1540, 850), (90, 120, 150), int(30 * c.z))
sfx(at(23, 'light'), 'click', .9); sfx(at(23, 'the', 1), 'low', .7); sfx(at(23, 'since'), 'low', .9)
_24 = [T(24), at(24, 'you', 1) - .1, at(24, "he's") - .1]
@scene(24, 25, 'cut')
def e24(c, t):
    b = at(24, "he's", 1) - .1
    if t < _24[2]: c.move(U(t, T(24), _24[2]), (1000, 580, 1.15), (1040, 520, 1.4)); c.bg('town', tint=(.7, .7, .86)); c.tint = (.86, .84, .94); door(c, 1360); me(c, 7 if t < _24[1] else 3, 1000, 790, rot=0 if t < _24[1] else 1.2 * math.sin(t * 30))
    else: c.move(U(t, _24[2], T(25)), (900, 640, 1.1), (860, 720, 1.4)); c.bg('kitchenday', tint=(.7, .7, .85)); c.tint = (.86, .84, .95); old(c, 0, 1040, 790); me(c, 4, 460, 790) if t > b - .6 else None; c.text('SINCE TUESDAY', 960, 180, 100, b, None, col=YEL)
def door(c, x): P = lambda a, b: tuple(int(v) for v in c.P(x + a, G - 10 + b)); [cv2.rectangle(c.cv, P(-160 - e, -760 - e), P(160 + e, 0), col, -1) for e, col in ((20, (26, 34, 46)), (0, (58, 96, 60)))]; [cv2.rectangle(c.cv, P(-120, a), P(120, b), (44, 74, 46), -1) for a, b in ((-700, -420), (-370, -60))]; cv2.circle(c.cv, P(-120, -390), int(16 * c.z), (80, 200, 230), -1, cv2.LINE_AA); c.fr(text_fr('12', int(80 * c.z), WHT, 4, F_TITLE, None), *c.P(x, G - 570), 1, world=False)
[sfx(at(24, 'knock') + .22 * k, 'knock', 1.1) for k in range(3)]; sfx(_24[2], 'low', 1.); sfx(at(24, "he's", 1), 'heart', 1.)
@scene(25, 26, 'cut')
def e25(c, t): q = at(25, 'one') - .1; c.move(U(t, T(25), T(26)), (960, 580, 1.1), (960, 560, 1.3)); c.bg('hospital25'); c.tint = NOON; c.spr('doc30', 2, 1240, G - 20, 800, flip=True, **c.breathe()); old(c, 1, 640, 520); say(c, '1 MORE DAY...', 640, 200, q, None, size=84)
sfx(at(25, 'one'), 'low', .8)
@scene(26, 27, 'cut')
def e26(c, t): q = at(26, 'forty') - .1; c.pan = 2600 * (t - T(26)); c.cam(960, 640, 1.05); town(c, blur=0); c.cv[:] = cv2.blur(c.cv, (91, 1)); car(c, 420, 1080); c.speed(.6, 46); c.text('4 YEARS', 960, 210, 150, at(26, 'four') - .1, q, col=WHT); c.text('40 MPH', 960, 210, 190, q, None, col=YEL, anim='slam')
sfx(T(26), 'engine', .9); sfx(T(26) + .2, 'whoosh', .9); sfx(at(26, 'forty'), 'slam', .8)
# ================= MONTH 9 =================
card(T(27), 'MONTH 9', 'THE PUSH', 1.6)
@scene(27, 28, 'whip', walk=(1.0, 240))
def f27(c, t): a, b = at(27, 'sometimes') - .1, at(27, 'sometimes', 1) - .1; c.cam(960, 640, 1.0); town(c, (1.05, .92, .84)); L = (0, 7, 2, 5, 3) if t < b else (0, 7, 5, 6, 3, 4, 2, 7, 5, 0); car(c, 1100, 980, dog=True); [crowd(c, 960, L[1:], 540, 1., 120 if t < b else 104)]; push(c, 1120, 590, 1.); c.text('6:00 AM', 480, 200, 110, at(27, 'every') - .1, a, col=YEL); c.text('5', 480, 220, 220, a, b, col=YEL, anim='slam'); c.text('20', 480, 220, 230, b, None, col=GRN, anim='slam')
steps(T(27), T(28), .5, .6); sfx(a__ := at(27, 'sometimes') - .1, 'pop', .8); sfx(at(27, 'sometimes', 1), 'slam', .8)
_28 = [T(28), at(28, 'he') - .1, at(28, 'and') - .1, at(28, 'on', 1) - .1]
@scene(28, 29, 'cut')
def f28(c, t):
    k = max(i for i in range(4) if t >= _28[i])
    if k == 2: c.move(U(t, _28[2], _28[3]), (960, 580, 1.15), (960, 560, 1.3)); town(c); boss(c, 3, 960, 800)
    else: c.pan = 200 * t; c.cam(960, 640, 1.05); town(c); car(c, 900, 1000, dog=True); pu(c, 'boss36', 2, 920, 610, GY - 5 * abs(math.sin(t * 5))); push(c, 700, 600, 1.1)
    c.text(('WEDNESDAY', '1 BLOCK', 'BLEH.', 'THURSDAY')[k], 480, 220, 110, _28[k], None, col=(YEL, WHT, GRN, YEL)[k])
sfx(T(28) + .1, 'pop', .7); sfx(at(28, 'throws'), 'cough', 1.2); sfx(at(28, 'throws') + .3, 'splash', .5); sfx(_28[3], 'reveal', .8)
# ================= DECEMBER =================
card(T(29), 'DECEMBER', '11:00 PM', 1.7)
@scene(29, 30, 'whip')
def g29(c, t): a, b = at(29, 'a') - .1, at(29, 'and') - .1; c.move(U(t, T(29), T(30)), (960, 560, 1.05), (960, 460, 1.4)); c.bg('hill36'); c.tint = SN; me(c, 7, 700, 760); siren(c, 1000, 330) if a < t < b else None; blz(c); c.text('...', 1300, 260, 200, b + .5, None, col=WHT, anim='fade')
sfx(T(29), f'rain:{T(41) - T(29):.0f}', .4); [sfx(at(29, 'siren') + .5 * k, 'alarm', .35) for k in range(-1, 2)]; sfx(at(29, 'stops'), 'low', 1.)
@scene(30, 31, 'cut')
def g30(c, t): b = at(30, "nobody's") - .1; c.cam(960, 640, lerp(1.0, 1.12, U(t, T(30), T(31)))); snowy(c, .05); car(c, 520, 980, i=1, jit=2.); siren(c, 1290, 560); c.dust(T(30) + .3 + .5 * int((t - T(30)) / .5), 760, GY, 12, 90, .5, (235, 235, 245)); tilt(c, 9); blz(c); c.text('NOBODY IS COMING', 960, 190, 110, b, None, col=YEL)
every(T(30) + .6, T(31), .9, 'engine', .5); sfx(at(30, "nobody's"), 'low', .9)
@scene(31, 32, 'cut')
def g31(c, t):
    a, b, d = at(31, "she's") - .1, at(31, 'right') - .1, at(31, "something's") - .1; c.move(U(t, T(31), T(32)), (960, 580, 1.1), (900, 480, 1.6)); snowy(c); c.shadow(1300, GY, 900); f = sheet('props36').fr[1]; c.fr(f, 2050, GY + 120, 3.4); c.spr('p36act', 5, 760, G - 10, 790, **c.breathe()); c.glow(1100, 480, 330, (255, 235, 170), .5); siren(c, 1500, 150); blz(c, 80)
    c.text('A BABY', 380, 250, 130, a, b, col=YEL); c.text('NOW', 380, 250, 170, b, d, col=YEL, anim='slam'); c.text('WRONG.', 380, 250, 130, d, None, col=WHT, box=(200, 30, 45))
sfx(at(31, 'baby'), 'pop', .8); sfx(at(31, 'right'), 'slam', .9); sfx(at(31, "something's"), 'heart', 1.3); sfx(at(31, "something's") + .8, 'heart', 1.3)
@scene(32, 33, 'cut')
def g32(c, t): q = at(32, 'uphill') - .1; c.move(U(t, T(32), T(33)), (960, 560, 1.0), (960, 400, 1.35)); c.bg('hill36'); blz(c); c.text('1/2 MILE', 960, 620, 150, at(32, 'half') - .1, q, col=YEL); c.text('UPHILL.', 960, 620, 190, q, None, col=WHT, anim='slam')
sfx(at(32, 'half'), 'pop', .7); sfx(at(32, 'uphill'), 'boom', .9)
@scene(33, 35, 'cut')
def g33(c, t):
    a, b, e = at(33, "it's") - .1, at(33, "it's", 1) - .1, T(34); c.cam(960, 640, lerp(1.0, 1.15, U(t, T(33), T(35)))); c.tremble(4 if t > e else 0); snowy(c, .05); car(c, 720, 1000, i=1, jit=0); siren(c, 1500, 540); (pu(c, 'p36push', 0, 740, 600) if t < e else strain(c, 740, 600)); stars(c, 500, 370) if t > at(34, 'little') - .1 else None; tilt(c, 9); blz(c); c.text('10,000 LB', 560, 200, 130, a, b, col=YEL, anim='slam'); c.text('= 3 BRENDAS', 560, 200, 120, b, e, col=YEL); c.text('NOTHING.', 560, 200, 130, e, at(34, 'nothing', 1) - .1, col=WHT); c.text('NOTHING.', 560, 200, 150, at(34, 'nothing', 1) - .1, None, col=WHT)
sfx(at(33, "it's"), 'boom', .8); sfx(at(33, "it's", 1), 'pop', .8); sfx(T(34), 'strain', .8); sfx(at(34, 'nothing', 1), 'strain', .9); sfx(at(34, 'little'), 'magic', .5)
_35 = [at(35, "there's") - .1, at(35, 'then', 1) - .1, at(35, 'then', 2) - .1, at(35, 'then', 3) - .1]; _bk = at(35, "it's") - .1
@scene(35, 37, 'cut')
def g35(c, t):
    e = T(36); L = [0] if t > _35[0] else []
    if t > _35[2]: L += [2, 3]
    if t > _35[3]: L += [4]
    if t > e: L += [5, 7, 6]
    c.cam(960 if t > _35[1] else 700, 640, lerp(1.35, 1.0, ease(U(t, _35[1] - .3, _35[3])))); snowy(c, .05); car(c, 860, 1000, i=1, jit=0); siren(c, 1640, 540); crowd(c, 700, L[1:] , 540, 2.2, 112) if len(L) > 1 else None; (pu(c, 'boss36', 2, 800, 590, GY - 20) if t > _35[1] else None); pu(c, 'push36', 0, 850, 590, GY - 30) if L else None; pu(c, 'p36push', 0, 885, 600); tilt(c, 9); blz(c)
    c.text('THE BAKER', 560, 180, 110, _bk, _35[1], col=YEL); c.text('THE BOSS', 560, 180, 110, _35[1], _35[2], col=YEL); c.text('THE KIDS', 560, 180, 110, _35[2], _35[3], col=YEL); c.text('No. 12. IN SLIPPERS.', 640, 180, 96, _35[3], e, col=GRN); say(c, "LEAN. SMALL STEPS.", 700, 170, at(36, 'lean') - .1, at(36, 'on') - .1, size=80, col=(200, 140, 20)); say(c, 'ON THREE.', 700, 170, at(36, 'on') - .1, None, size=100, col=(200, 140, 20)); c.text('NOBODY CALLED THEM', 700, 170, 92, e, at(36, "don't") - .1, col=WHT)
sfx(_35[0], 'thud', .9); [sfx(q, 'thud', .8) for q in _35[1:]]; sfx(_35[0] + .1, 'love', .8); sfx(at(36, 'on'), 'reveal', .6)
ALL = (4, 5, 2, 3, 7, 6)
def big(c, t, roll=False, cy=2.2): car(c, 860, 1000, i=1, jit=2. if roll else 0); siren(c, 1640, 540); crowd(c, 700, ALL, 540, cy, 112); pu(c, 'boss36', 2, 800, 590, GY - 20 - (5 * abs(math.sin(t * 4)) if roll else 0)); pu(c, 'push36', 0, 850, 590, GY - 30); (push(c, 885, 600, cy) if roll else pu(c, 'p36push', 0, 885, 600))
@scene(37, 39, 'cut')
def g37(c, t): q, e = at(37, 'two') - .1, T(38); u = max(0, t - e); c.pan = 90 * u; c.cam(960, 640, 1.0 + .06 * U(t, T(37), e) - .06 * U(t, e, e + .4)); c.shake(e, 16, .4); snowy(c, .05); big(c, t, t > e, 1.6); tilt(c, 9); blz(c); c.text('1', 620, 230, 280, T(37), q, col=YEL, anim='slam'); c.text('2', 620, 230, 280, q, e, col=YEL, anim='slam'); c.text('SHE ROLLS!', 660, 200, 180, e, None, col=GRN, anim='slam')
sfx(T(37) + .02, 'heart', 1.4); sfx(at(37, 'two'), 'heart', 1.4); sfx(T(38), 'boom', 1.1); sfx(T(38) + .05, 'creak', 1.)
_39 = [(at(39, w, n) - .1, i) for n in (0, 1) for i, w in enumerate(('wood', 'breathe', 'three'))]; _39e = at(39, 'forty') - .1
@scene(39, 40, 'whip')
def g39(c, t):
    b = at(39, 'just') - .1
    if t < b: k = [(q, i) for q, i in _39 if t >= q] or [(T(39), 0)]; q, i = k[-1]; go = t >= _39e or i == 2; c.pan = 100 * sum(max(0, min(t, e) - s) for s, e in ((_39[2][0], _39[3][0]), (_39[5][0], b))); c.cam(960, 640, 1.); snowy(c, .05); big(c, t, go, 1.4); (pic(c, 'props36', 2, 860 + 1000 * .2, GY + 6, 70) if not go else None); tilt(c, 9); blz(c); c.text(('WOOD', 'BREATHE', '3 STEPS')[i], 620, 200, 150, q, _39e, col=(YEL, (150, 220, 255), GRN)[i]); c.text('40 PEOPLE', 640, 200, 150, _39e, None, col=YEL)
    else: c.pan = 100 * (t - b); c.move(U(t, b, T(40)), (620, 860, 1.7), (560, 860, 1.9)); snowy(c, .05); big(c, t, True, 1.4); blz(c, 160)
[sfx(q, 'knock', 1.1) for q, i in _39 if i == 0]; [every(q, q + .8, .27, 'snowstep', 1.) for q, i in _39 if i == 2]; every(_39e, T(40), .35, 'snowstep', .9)
@scene(40, 41, 'cut')
def g40(c, t):
    a, b = at(40, 'the') - .1, at(40, 'and') - .1; c.move(U(t, T(40), T(41)), (960, 580, 1.0), (960, 600, 1.12)); c.bg('hill36' if t < a else 'hospital25'); c.bg('hill36', dark=.0); c.tint = SN
    (c.glow(960, 300, 500, (255, 235, 180), .5 * U(t, a, a + .5)) if t > a else None); (car(c, 1000, 800, i=1, jit=0, y=GY - 60) if t < b else None); 
    if t > b: me(c, 6, 960, 760); old(c, 1, 420, 500); boss(c, 4, 1420, 700); c.fr(sheet('p36act').fr[2], -900, 0, 1)
    blz(c, 80); c.text(f'{int(11 * out3(U(t, T(40), T(40) + .9)))} MIN', 960, 200, 170, T(40) + .02, a, col=YEL); c.text('OPEN.', 960, 180, 150, a, b, col=GRN)
sfx(T(40) + .05, 'slam', .8); sfx(at(40, 'the'), 'reveal', .9); sfx(at(40, 'fall'), 'thud', 1.1); sfx(at(40, 'fall') + .1, 'love', .8)
# ================= MORNING =================
card(T(41), '6:00 AM', 'THE NURSE', 1.6)
@scene(41, 42, 'whip')
def i41(c, t): a, b, d, e = at(41, "she's") - .1, at(41, "it's") - .1, at(41, "they're") - .1, at(41, 'they') - .1; e = at(41, 'want') - .35; c.move(U(t, T(41), T(42)), (960, 580, 1.08), (1000, 540, 1.3)); c.bg('hospital25'); c.tint = (1.05, .95, .86); c.spr('doc30', 7 if t < b else 6, 1180, G - 20, 820, **c.breathe()); me(c, 7, 560, 660) if t > b - .5 else None; say(c, "IT'S A GIRL.", 620, 130, b, d, size=90); say(c, "THEY'RE FINE.", 620, 130, d, e, size=90); say(c, 'WHAT IS YOUR NAME?', 620, 130, e, None, size=78)
sfx(b_ if False else at(41, "it's"), 'love', 1.); sfx(at(41, 'want'), 'pop', .6)
@scene(42, 43, 'cut')
def i42(c, t):
    q = at(42, 'and') - .1
    if t < q: c.move(U(t, T(42), q), (960, 580, 1.05), (960, 580, 1.15)); c.bg('hill36', tint=(1.25, 1.1, 1.0)); c.tint = (1., .92, .9); [c.spr('people28', n, x, G - 60, h) for n, x, h in ((3, 180, 640), (5, 1740, 620), (7, 1540, 720))]; boss(c, 4, 1200, 740); old(c, 5, 760, 760); c.spr('push36', 2, 460, G - 20, 560); me(c, 6, 980, 700) if False else None
    else: c.move(U(t, q, T(43)), (960, 640, 1.1), (1060, 600, 1.4)); c.bg('sidesnow', tint=(1.1, 1.02, .95)); c.tint = (1.05, .96, .9); car(c, 420, 1120, jit=0, dog=True); c.fall('snow', 40)
sfx(at(42, 'forty'), 'warm', .8); sfx(at(42, 'dog'), 'bark', .9)
@scene(43, 44, 'cut')
def i43(c, t): q = at(43, 'brenda') - .1; c.move(U(t, T(43), T(44)), (960, 560, 1.1), (960, 560, 1.3)); c.bg('hospital25', blur=4); c.tint = (1.05, .95, .9); c.glow(960, 560, 480, (255, 220, 150), .45); pic(c, 'props36', 10, 960, 860, 540 + 6 * math.sin(t * 2), rot=1.5 * math.sin(t * 1.4)); c.text('BRENDA', 960, 190, 190, q, None, col=YEL, anim='slam')
sfx(at(43, 'brenda'), 'love', 1.1); sfx(at(43, 'brenda'), 'slam', .6)
# ================= JANUARY =================
card(T(44), 'JANUARY', '$1,800 LATER', 1.6)
@scene(44, 45, 'whip')
def j44(c, t): q = at(44, 'she') - .1; c.move(U(t, T(44), T(45)), (960, 620, 1.05), (960, 640, 1.2)); c.bg('garage21'); c.tint = WARM; car(c, 380, 1160, jit=2.5 if t > q + .2 else 0, dog=True); c.text('VROOM!', 960, 200, 170, q + .2, None, col=GRN, anim='slam')
sfx(at(44, 'eighteen'), 'coin', .9); sfx(at(44, 'she') + .1, 'engine', 1.2)
@scene(45, 46, 'cut')
def j45(c, t): a, b = at(45, 'it') - .1, at(45, "don't") - .2; c.pan = 2400 * (t - T(45)); c.cam(960, 640, 1.05); town(c, (.92, .92, .98)); c.cv[:] = cv2.blur(c.cv, (91, 1)); car(c, 420, 1080, dog=True); c.speed(.5, 40); c.text('4 MINUTES', 960, 210, 140, a, b, col=YEL, anim='slam'); c.text('SEEN: NOBODY', 960, 210, 130, b, None, col=WHT)
sfx(T(45), 'engine', .9); sfx(at(45, 'four'), 'slam', .7); sfx(at(45, "don't"), 'low', .9)
@scene(46, 47, 'cut')
def j46(c, t): q = at(46, 'you') - .1; c.pan = 220 * max(0, t - q); c.cam(960, 640, lerp(1.15, 1.0, U(t, T(46), T(47)))); town(c, (1.06, .92, .82)); car(c, 1000, 1000, jit=t > q, dog=True); (crowd(c, 860, (0, 5, 4, 2, 3, 7, 6), 540, 1.1, 112), pu(c, 'boss36', 2, 950, 590, GY - 20 - 5 * abs(math.sin(t * 5))), push(c, 1020, 600, 1.1)) if t > q else pu(c, 'p36push', 0, 1020, 600); c.text('6:00 AM', 520, 200, 120, at(46, 'six') - .1, q, col=YEL); c.text('NEUTRAL.', 520, 200, 150, at(46, 'neutral') - .1, None, col=GRN)
sfx(at(46, 'neutral'), 'click', 1.2); sfx(at(46, 'neutral') + .1, 'love', .9)
# ================= HONEST =================
card(T(47), 'HONEST', 'PART', 1.4)
@scene(47, 48, 'whip')
def z47(c, t): a, b = at(47, "can't") - .2, at(47, 'and') - .1; c.move(U(t, T(47), T(48)), (960, 560, 1.1), (960, 540, 1.25)); town(c, blur=1); me(c, 7, 640, 800); c.text("DON'T. ON A ROAD.", 1350, 260, 82, at(47, "don't") - .1, None, col=WHT, box=(200, 30, 45), anim='slam'); c.text('NO BRAKES', 1350, 430, 100, a, None, col=YEL); c.text('IT ROLLS BACK', 1350, 560, 90, b, None, col=YEL)
sfx(at(47, "don't"), 'slam', .9); sfx(at(47, "can't"), 'low', .8); sfx(at(47, 'and'), 'low', .8)
@scene(48, 49, 'cut')
def z48(c, t): a, b = at(48, 'forty') - .1, at(48, "it's") - .1; c.pan = 160 * t if t < b else 0; c.cam(960, 640, 1.05 if t < b else 1.0); town(c); car(c, 720, 1050 if t < b else 950); push(c, 740, 600, 1.2) if t < b else strain(c, 740, 560); (tilt(c, 12 * U(t, b, b + .4), 1 + .24 * U(t, b, b + .4)) if t > b else None); c.text('FLAT: 40-50 LB', 960, 200, 130, a, b, col=GRN); c.text('START + HILL = HARD', 960, 200, 110, b, None, col=YEL)
sfx(at(48, 'forty'), 'ding', .8); sfx(at(48, "it's"), 'thud', .9)
def sled(c, x, y=GY, s=1.):   # gym sled with plates
    P = lambda a, b: tuple(int(v) for v in c.P(x + a * s, y + b * s))
    for e, col in ((7, (18, 16, 20)), (0, (70, 66, 64))): [cv2.rectangle(c.cv, P(a - e, b - e), P(d + e, f + e), col, -1) for a, b, d, f in ((0, -34, 460, 0), (10, -440, 44, -20), (110, -440, 144, -20))]; [cv2.rectangle(c.cv, P(250 + 34 * k - e, -300 - e), P(276 + 34 * k + e, -36), (18, 16, 20) if e else ((60, 60, 210), (200, 130, 50))[k % 2], -1) for k in range(4)]
_49 = [at(49, 'legs') - .1, at(49, 'lungs') - .1, at(49, 'core') - .1]
@scene(49, 50, 'cut')
def z49(c, t): c.pan = 0; c.move(U(t, T(49), T(50)), (960, 620, 1.05), (960, 620, 1.12)); c.bg('gym33'); c.tint = NOON; x = lerp(520, 900, U(t, T(49), T(50))); sled(c, x + 6); push(c, x + 16, 620, 1.0); c.text('THE SLED', 960, 180, 140, at(49, 'sled') - .1, _49[0], col=YEL, anim='slam'); [c.text(s, 480 + 480 * i, 180, 110, q, None, col=(GRN, YEL, WHT)[i]) for i, (s, q) in enumerate(zip(('LEGS', 'LUNGS', 'CORE'), _49))]
sfx(at(49, 'sled'), 'slam', .8); [sfx(q, 'pop', .8) for q in _49]; steps(T(49), T(50), .5)
_50 = [at(50, 'fast') - .1, at(50, 'lean') - .1, at(50, 'small') - .15, at(50, 'rest') - .1, at(50, 'six') - .1]
@scene(50, 51, 'cut')
def z50(c, t): c.pan = 380 * (t - T(50)); c.cyc = .8; c.cam(960, 640, 1.0); town(c); c.walk('w31walk', 760, GY, 600); tilt(c, 11, 1.2, 0); [c.text(s, 1400, 190 + 118 * i, 82, q, None, col=(YEL, WHT, GRN, WHT, YEL)[i]) for i, (s, q) in enumerate(zip(('HILL. FAST.', 'LEAN', 'SMALL STEPS', 'REST DOWN', 'x 6'), _50))]
[sfx(q, 'pop', .8) for q in _50]; steps(T(50), T(51), .4)
@scene(51, 52, 'cut', walk=(1.3, 180))
def z51(c, t): q = at(51, "you'll") - .1; c.cam(960, 620, 1.05); town(c, (1.06, .95, .84)); [c.spr(n, i, x - 180 * (t - q) * .9, G - 90, h) for n, i, x, h in (('old36', 4, 1500, 640), ('people30', 2, 1850, 600), ('people22', 2, 2200, 520))] if t > q else None; c.walk('w31walk', 620, GY, 680); c.text('GO SLOWLY', 960, 120, 130, at(51, 'slowly') - .1, q, col=GRN); c.text('WHO LIVES THERE?', 960, 110, 100, q, None, col=YEL)
sfx(at(51, 'slowly'), 'ding', .7); sfx(at(51, "you'll"), 'reveal', .7); steps(T(51), T(52), .65)
_ze = at(52, 'we') - .1
@scene(52, NP, 'cut', walk=(1.2, 180))
def z52(c, t): a = at(52, 'write') - .1; c.cam(960, 640, 1.0); town(c, (1.05, .94, .84)); car(c, 1000, 1000, dog=True); (crowd(c, 860, (0, 5, 4, 2, 3, 7, 6), 540, 1.2, 112), pu(c, 'boss36', 2, 950, 590, GY - 20)) if t > _ze else None; push(c, 1020, 600, 1.2); c.text("YOUR CAR'S NAME?", 900, 190, 120, T(52) + .3, a, col=YEL); c.text('COMMENT + SUBSCRIBE', 900, 190, 104, a, _ze, col=GRN); c.text('WE PUSH AT SIX.', 900, 190, 130, _ze, None, col=YEL)
sfx(at(52, 'subscribe'), 'ding', .8); sfx(_ze, 'reveal', .8); steps(T(52), DUR - .5, .6)
K.ANCH.update(w31walk='torso')
MUSIC = [(0, T(3), 124, 'maj', 'up'), (T(3), T(5), 104, 'am', 'mystery'), (T(5), T(9), 112, 'maj', 'warm'), (T(9), T(11), 118, 'am', 'build'), (T(11), T(17), 122, 'maj', 'up'), (T(17), T(22), 120, 'maj', 'warm'), (T(22), T(24), 96, 'am', 'mystery'), (T(24), T(27), 80, 'am', 'sad'), (T(27), T(29), 128, 'maj', 'up'), (T(29), T(33), 90, 'am', 'mystery'), (T(33), T(35), 118, 'am', 'build'), (T(35), T(37), 96, 'maj', 'warm'), (T(38), T(41), 134, 'maj', 'epic'), (T(41), T(47), 92, 'maj', 'love'), (T(47), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
