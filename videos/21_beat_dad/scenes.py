# NeonFit 21 - What If You Trained in Secret for a Year to Beat Your Dad?
import os, sys, functools
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
from stairs import stairs
K.ANCH.update(props26='mid'); K.ANCH.update({k: 'mid' for k in 'm21act d21act d21bar aw21a aw21c m21more d21more props21 props21b rose22'.split()}); K.ANCH.update(h21act='feet', h21pull='mid', mom21='feet')
K.REFH.update(h21act=840, m21act=860, d21act=848, d21bar=753, aw21a=506, aw21c=545, mom21=840, m21more=850, d21more=850, props21=560, props21b=560, h21pull=896, rose22=755)
XM = (1.03, .95, .86); GAR = (.94, .92, .96); DRK = (.72, .74, .9); AMB = (1.02, .9, .76); SNOW = (.98, .97, 1.03); LAWN = (1.0, 1.0, .93)
SQ_ = (0, 7, 1, 6, 2, 3, 4, 3, 2, 6, 1, 7); PU = (0, 1, 2, 3, 4, 4, 3, 5, 6, 0)
def prop(c, i, x, y, h, n='props21', **k): c.shadow(x, y, h * 1.1); pic(c, n, i, x, y, h, **k)
def pull(c, x, y, h, fr):
    """hangs by the drawn branch: the branch stays still, the body moves"""
    f = sheet('h21pull').fr[fr]; o = f.ay; f.ay = int((f.mips[0][1][:int(f.h * .4), :, 3] > 200).sum(1).argmax()); s = h / 896; X0, Y0 = c.P(x - 1100, y + 6); X1, Y1 = c.P(x + 1100, y - 10); T_ = c.tint; cc = lambda v: tuple(int(min(255, a * b)) for a, b in zip(v, (T_[2], T_[1], T_[0])))
    cv2.line(c.cv, (int(X0), int(Y0)), (int(X1), int(Y1)), (20, 16, 20), int(38 * c.z), cv2.LINE_AA); cv2.line(c.cv, (int(X0), int(Y0)), (int(X1), int(Y1)), cc((58, 88, 126)), int(26 * c.z), cv2.LINE_AA); c.fr(f, x, y, s); f.ay = o
def aw(c, n, i, x=960, y=G, h=700, **k): c.shadow(x, y - 6, h * 1.5); c.spr(n, i, x, y, h, shadow=False, **k)
def splash(c, t0, x, y, n=16, col=(40, 74, 128), R=260, seed=4):
    k = (c.t - t0) / .9
    if not 0 <= k < 1: return
    r = random.Random(seed)
    for i in range(n): a = r.uniform(-2.7, -.45); v = r.uniform(.5, 1.2) * R * 2.2; q = c.t - t0; X, Y = c.P(x + math.cos(a) * v * q * 1.4, y + math.sin(a) * v * q * 1.6 + 900 * q * q); cv2.circle(c.cv, (int(X), int(Y)), int(r.uniform(8, 20) * c.z), (20, 30, 50), -1, cv2.LINE_AA); cv2.circle(c.cv, (int(X), int(Y)), int(r.uniform(6, 15) * c.z), col, -1, cv2.LINE_AA)
def potatoes(c, t0, t, rate=1.3, x0=700, x1=1220, y=716):
    r = random.Random(8)
    for i in range(9):
        a = t0 + i / rate; q = t - a
        if 0 < q < 1.6: x = lerp(x0, x1, r.random()) + 60 * q; Y = min(G - 12, y + 1500 * q * q); X_, Y_ = c.P(x, Y); cv2.ellipse(c.cv, (int(X_), int(Y_)), (int(30 * c.z), int(22 * c.z)), q * 300, 0, 360, (24, 44, 70), -1, cv2.LINE_AA); cv2.ellipse(c.cv, (int(X_), int(Y_)), (int(25 * c.z), int(17 * c.z)), q * 300, 0, 360, (92, 182, 232), -1, cv2.LINE_AA)
        else: r.random()
# ---------- MONTH / PULL-UPS ----------
MK = [(T(10), 'JANUARY', 3), (T(17), 'MARCH', 8), (T(23), 'JUNE', 14), (T(25), 'JULY', 16), (T(27), 'SEPTEMBER', 20), (T(34), 'OCTOBER', 23), (T(37), 'DECEMBER', 28)]
HON = [(T(10) + 1.9, T(14)), (T(17) + 1.8, T(19)), (T(23) + 1.8, T(24)), (T(26), T(27)), (T(35), T(37)), (T(37) + 1.8, T(38))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    m, n = [(m, n) for q, m, n in MK if t >= q][-1]; x = 1920 - 580; box(c, x, 36, 540, 150); label(c, m, x + 275, 84, 58, YEL); label(c, f'PULL-UPS {n}', x + 275, 146, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    a = at(0, 'to') - .1; c.move(U(t, 0, T(1)), (960, 560, 1.1), (960, 580, 1.2)); c.bg('garage21'); c.tint = GAR
    if t < a: c.act('h21act', [(0, 1), (at(0, 'secret') + .5, 4)], 960, G, 800); c.text('TOP SECRET', 1430, 230, 110, at(0, 'secret') - .1, at(0, 'one') - .1, col=RED, rot=-5, anim='slam'); c.text('1 YEAR', 1430, 230, 140, at(0, 'one') - .1, None, col=YEL)
    else: c.bg('dining21'); c.tint = XM; aw(c, 'aw21a', 1 + int(t * 8) % 2, 960, G, 640); c.text('1 MATCH', 960, 130, 130, a + .1, None, col=YEL)
sfx(at(0, 'secret'), 'slam', .8); sfx(at(0, 'one'), 'pop', .8); sfx(at(0, 'to'), 'whoosh', .8)
@scene(1, 2, 'cut')
def h1(c, t): c.move(U(t, T(1), T(2)), (960, 560, 1.15), (960, 440, 1.5)); c.bg('dining21'); c.tint = XM; c.spr('d21act', 0, 960, G, 860); c.text('DAD', 1480, 300, 190, T(1) + .15, None, col=YEL, anim='slam')
sfx(T(1) + .1, 'boom', 1.)
@scene(2, 3, 'cut')
def h2(c, t): q = at(2, 'fifteen') - .1; c.move(U(t, T(2), T(3)), (960, 580, 1.1), (960, 600, 1.25)); c.bg('dining21'); c.tint = XM; k = int((t - T(2)) / .55); aw(c, 'aw21a', 6 if (t - T(2)) % .55 > .3 else 1 + k % 3, h=720); n = 1 + int(14 * U(t, T(2) + .3, q + .3)); c.text(f'0 : {n}', 960, 150, 200, T(2) + .1, None, col=RED if n > 14 else WHT)
every(T(2) + .3, at(2, 'fifteen'), .55, 'thud', .8); sfx(at(2, 'fifteen'), 'slam', .9)
@scene(3, 4, 'cut')
def h3(c, t):
    a, b = at(3, 'you', 1) - .1, at(3, 'you', 2) - .1; c.move(U(t, T(3), T(4)), (960, 560, 1.1), (900, 540, 1.4)); c.bg('garage21'); c.tint = GAR; c.act('h21act', [(T(3), 7), (a, 5), (b, 1)], 840, G, 800); c.text('5:00 AM', 1400, 230, 140, at(3, 'five') - .1, a, col=YEL); c.text('HIDE', 1400, 230, 150, a, b); c.text('LIE', 1400, 230, 180, b, None, col=RED)
sfx(at(3, 'five'), 'alarm', .5); sfx(at(3, 'you', 1), 'clank', .8); sfx(at(3, 'you', 2), 'pop', .8)
@scene(4, 5, 'cut')
def h4(c, t): q = at(4, 'else') - .1; c.move(U(t, T(4), T(5)), (960, 560, 1.05), (960, 740, 1.6)); c.bg('door21'); c.glow(960, 800, 420, (255, 190, 110), .22 + .06 * math.sin(t * 5)); c.text('WHO?', 440, 240, 170, q, None, col=YEL)
sfx(at(4, 'somebody'), 'clank', .7); sfx(at(4, 'else') + .3, 'clank', .7); sfx(at(4, 'else'), 'low', .9)
# ================= CHRISTMAS 1 =================
card(T(5), 'CHRISTMAS', 'YEAR 15', 1.7)
@scene(5, 6, 'whip')
def a5(c, t): a, b = at(5, 'moves') - .1, at(5, "that's") - .1; c.move(U(t, T(5), T(6)), (960, 580, 1.05), (1060, 620, 1.25)); c.bg('dining21'); c.tint = XM; pic(c, 'props26', 7, 1560, G, 300); aw(c, 'aw21a', 0, h=640); u = U(t, a, a + .5); pic(c, 'props21b', 0, lerp(960, 1560, u), lerp(712, G - 285, u) - 90 * math.sin(3.14 * u), 150) if t < b + 9 else None; c.text('THE SIGN', 960, 130, 130, b, None, col=YEL)
sfx(at(5, 'moves'), 'clank', .7); sfx(at(5, 'elbow') + .2, 'thud', 1.); sfx(at(5, "that's"), 'low', .8)
@scene(6, 7, 'cut')
def a6(c, t):
    q = at(6, 'your') - .1
    def L(c): c.cam(960, 540, 1); c.bg('dining21', blur=4); c.tint = XM; c.spr('d21more', 0, 480, G + 40, 780)
    def R(c): c.cam(960, 540, 1); c.bg('dining21', blur=4, tint=(.8, .85, 1.1)); c.tint = (.95, .95, 1.02); c.spr('h21act', 0, 1430, G + 40, 800)
    split(c, L, R, lerp(2100, 960, out3(U(t, q, q + .3)))); c.text('TREE', 480, 110, 140, at(6, 'tree') - .15, None, col=YEL); c.text('STRING', 1430, 140, 130, at(6, 'tie') - .1, None)
sfx(at(6, 'tree') - .1, 'boom', .8); sfx(at(6, 'your'), 'whoosh', .7); sfx(at(6, 'tie'), 'pop', .8)
_bm = at(7, 'boom') - .05
@scene(7, 8, 'cut')
def a7(c, t):
    m = at(7, 'maybe') - .1; c.shake(_bm, 26, .45); c.move(U(t, T(7), T(8)), (960, 620, 1.1), (1000, 610, 1.25)); c.bg('dining21'); c.tint = XM; k = 1 + int((t - T(7)) / .12) % 5; aw(c, 'aw21a', k if t < _bm else 6 if t < m else 7, h=640, sy=1 + .06 * math.exp(-9 * max(0, t - _bm)) * (t > _bm)); (pic(c, 'props21b', 1, 960, 712 - 200 * math.sin(math.pi * U(t, _bm, _bm + .6)), 100, rot=60 * math.sin(math.pi * U(t, _bm, _bm + .6))) if t < m else None); splash(c, _bm + .1, 960, 660)
    c.text(str(max(1, 3 - int((t - T(7)) / max(.1, (_bm - T(7)) / 3)))), 960, 150, 200, T(7), _bm, col=YEL); c.text('BOOM', 960, 150, 220, _bm, m, col=RED, anim='slam'); say(c, 'MAYBE NEXT YEAR, CHAMP.', 700, 150, m, None, col=(176, 50, 50), size=72)
sfx(_bm, 'boom', 1.4); sfx(_bm + .15, 'splash', 1.); sfx(at(7, 'maybe'), 'pop', .6)
@scene(8, 9, 'cut')
def a8(c, t):
    q = at(8, 'and') - .1; b = at(8, 'cake') - .1
    if t < q: c.move(U(t, T(8), q), (960, 560, 1.15), (960, 420, 1.6)); c.bg('dining21'); c.tint = XM; c.spr('d21act', 6 if int(t * 5) % 2 else 1, 960, G, 860); c.text('EVERY.\nYEAR.', 1480, 280, 130, at(8, 'every') - .1, at(8, 'with') - .1, col=YEL)
    else: c.move(U(t, q, T(9)), (960, 620, 1.1), (960, 620, 1.2)); c.bg('dining21'); c.tint = XM; aw(c, 'aw21a', 8, h=640); (pic(c, 'props21', 0, 380, 560, 300 * back(U(t, b, b + .3)), rot=4 * math.sin(t * 3)), c.text('THE PRIZE', 420, 110, 96, at(8, 'prize') - .1, None, col=YEL)) if t > b else None
sfx(at(8, 'every'), 'pop', .7); sfx(at(8, 'cake') - .1, 'reveal', .7); sfx(at(8, 'prize'), 'pop', .8)
@scene(9, 10, 'cut')
def a9(c, t):
    q = at(9, 'and') - .1; n = at(9, 'three') - .1; b = at(9, 'one') - .1
    if t < q: c.move(U(t, T(9), q), (960, 600, 1.1), (960, 700, 1.5)); c.bg('kitchennight', blur=6); c.shadow(960, 850, 800); pic(c, 'props21', 1, 960, 860, 330)
    else: c.move(U(t, q, T(10)), (960, 560, 1.1), (960, 540, 1.25)); c.bg('kitchennight'); c.tint = AMB; c.act('h21act', [(q, 5), (n, 6)], 860, G, 800); d = int(365 * out3(U(t, n, at(9, 'days')))); c.text(f'{d} DAYS', 1400, 240, 140, n, b, col=YEL); (pic(c, 'props21', 0, 1330, 700, 300 * back(U(t, b, b + .3))), c.text('1 CAKE', 1430, 230, 140, b, None, col=YEL)) if t > b else None
sfx(at(9, 'decision'), 'low', .8); every(at(9, 'three'), at(9, 'days'), .06, 'click', .4); sfx(at(9, 'one'), 'slam', .8)
# ================= JANUARY =================
card(T(10), 'JANUARY', '5:00 AM', 1.6)
@scene(10, 11, 'whip')
def b10(c, t):
    q = at(10, 'every') - .1; c.cam(960, 560, 1.05); s = (t - T(10)) / 1.3; stairs(c, 2 * s, 900, 880, 170, 97, up=-1, tint=(.5, .52, .74)); c.tint = DRK; c.spr('h21act', 1, 900, 880 - 26 * abs(math.sin(s * 2 * math.pi)), 700, shadow=False, rot=2 * math.sin(s * 2 * math.pi)); k = int((t - q) / .65)
    if t > q: c.text(('CREAK!', 'CRRRK!', 'EEEK!')[k % 3], (1450, 420, 1400)[k % 3], (700, 400, 330)[k % 3], 110, q + k * .65, q + k * .65 + .6, col=YEL, rot=(-6, 5, 8)[k % 3])
every(T(10) + 1.6, at(10, 'every'), .65, 'step', .3); every(at(10, 'every'), T(11), .65, 'creak', .8)
@scene(11, 12, 'cut')
def b11(c, t):
    L_ = ((3, 'props21', 'dumbbell', 'ONE DUMBBELL', 480), (5, 'props21b', 'towel', 'ONE TOWEL', 960), (7, 'props21b', 'book', 'ONE BOOK', 1440)); c.cam(960, 560, lerp(1, 1.08, U(t, T(11), T(12)))); c.bg('garage21', blur=5)
    for i, n, w, s, x in L_: a = at(11, w) - .25; k = back(U(t, a, a + .3)); f = sheet(n).fr[i]; (c.shadow(x, 800, 380), pic(c, n, i, x, 800, sc=k * 360 / max(f.w, f.h * 1.1), rot=2 * math.sin(t * 2 + x))) if k > .02 else None; c.text(s, x, 890 if False else 330, 62, a, None, col=YEL)
words_sfx(11, ['dumbbell', 'towel', 'book'])
@scene(12, 13, 'cut')
def b12(c, t):
    q = [at(12, w) - .1 for w in ('hand', 'wrist', 'back')]; c.move(U(t, T(12), T(13)), (960, 560, 1.05), (900, 530, 1.2)); c.bg('garage21'); c.tint = GAR; c.spr('h21act', 6, 760, G, 820, **c.breathe()); c.text('NOT THE ARM', 1400, 340, 110, at(12, "isn't") - .1, at(12, "it's") - .1, col=RED)
    [c.text(s, 1400, 330 + i * 140, 120, a, None, col=GRN) for i, (s, a) in enumerate(zip(('HAND', 'WRIST', 'BACK'), q))]; [c.glow(x, y, 80, (90, 255, 130), .7) for (x, y), a in zip(((632, 215), (650, 285), (790, 440)), q) if t > a]
sfx(at(12, "isn't"), 'pop', .7); words_sfx(12, ['hand', 'wrist', 'back'])
_b3 = [T(13), at(13, 'you', 1) - .1, at(13, 'you', 2) - .1, T(14)]
@scene(13, 14, 'cut')
def b13(c, t):
    k = [i for i in range(3) if t >= _b3[i]][-1]; q = _b3[k]; c.move(U(t, q, _b3[k + 1]), (960, 560, 1.1), (960, 530, 1.3)); c.bg('garage21'); c.tint = GAR
    if k == 0: c.spr('h21act', 2, 960 + 3 * math.sin(t * 50), G, 800); sweat(c, 1040, 330, 100, 5); c.text('SQUEEZE', 430, 240, 120, q + .1, None, col=GRN)
    elif k == 1: pull(c, 960, 190, 860, 0 if (t * 1.6) % 1 < .5 else 6); c.text('HANG', 430, 260, 140, q + .1, None, col=GRN)
    else: c.spr('h21act', 4 if (t - q) % .8 > .4 else 3, 960, G, 800); c.text('CURL', 430, 240, 140, q + .1, at(13, 'two') - .3, col=GRN); c.text('FEELS LIKE x2', 480, 240, 100, at(13, 'two') - .3, None, col=YEL)
[sfx(x + .1, 'pop', .8) for x in _b3[:3]]; every(_b3[2] + .4, T(14), .8, 'clank', .5); sfx(_b3[0] + .3, 'creak', .5)
_bl = at(14, 'you') - .1
@scene(14, 15, 'cut')
def b14(c, t):
    b = at(14, 'and') - .1; c.shake(at(14, 'steps') - .1, 8, .2); c.shake(at(14, 'upstairs') - .1, 8, .2); c.move(U(t, T(14), T(15)), (960, 570, 1.08), (900, 600, 1.35)); c.bg('garage21'); c.tint = GAR; c.act('h21act', [(T(14), 3), (_bl, 5), (b, 1)], 760, G, 800); prop(c, 3, 1220, G, 170) if t < _bl + .3 else prop(c, 6, 1240, G + 10, 330, 'props21b'); c.text('6:00', 1450, 220, 160, T(14) + .1, _bl, col=RED); k = back(U(t, b + .5, b + .8)); (pic(c, 'props21', 6, 1330, 520, 300 * k, rot=8 * math.sin(t * 4)), c.text('?', 1680, 330, 170, b + .7, None, col=YEL)) if k > .02 else None
sfx(T(14) + .1, 'alarm', .5); [sfx(at(14, w), 'thud', .9) for w in ('steps', 'upstairs')]; sfx(_bl + .2, 'whoosh', 1.); sfx(_bl + .4, 'clank', 1.); sfx(at(14, 'screwdriver'), 'pop', .8)
@scene(15, 17, 'cut')
def b15(c, t):
    a, b = at(15, 'he') - .1, at(15, 'good') - .1; e = T(16); c.move(U(t, T(15), T(17)), (960, 570, 1.03), (960, 560, 1.12)); c.bg('garage21'); c.tint = GAR; prop(c, 6, 980, G + 10, 250, 'props21b'); c.act('h21act', [(T(15), 5), (e, 1)], 560, G, 790); c.act('d21act', [(T(15), 2), (b, 4)], 1390, G, 840); say(c, 'GOOD. I WAS ALSO LOOKING\nFOR A SCREWDRIVER.', 960, 110, b, e, col=(176, 50, 50), size=54); c.text('FOUND: 0', 960, 150, 120, e + .1, None, col=YEL)
sfx(T(15) + .3, 'creak', .9); sfx(at(15, 'surprised'), 'pop', .8); sfx(T(16) + .2, 'pop', .8)
# ================= MARCH =================
card(T(17), 'MARCH', 'IN THE WOODS', 1.6)
@scene(17, 18, 'whip')
def d17(c, t): c.move(U(t, T(17), T(18)), (960, 560, 1.05), (960, 540, 1.2)); c.bg('woods21'); c.tint = SNOW; pull(c, 960, 170, 880, PU[int(((t - T(17)) / .95 % 1) * 10)]); c.fall('snow', 60, .7); c.text('40 A DAY', 420, 240, 120, at(17, 'forty') - .1, None, col=YEL); c.text('SMALL SETS', 420, 370, 80, at(17, 'small') - .1, None); c.text('SHHH', 1500, 760, 110, at(17, 'nobody') - .1, None, col=YEL)
every(T(17) + .5, T(18), .95, 'creak', .35); sfx(at(17, 'forty'), 'pop', .8)
@scene(18, 19, 'cut')
def d18(c, t):
    q = at(18, 'somebody') - .1; c.move(U(t, T(18), T(19)), (960, 420, 1.2), (960, 330, 1.55)); c.bg('woods21'); c.tint = SNOW; X0, Y0 = c.P(-140, 300); X1, Y1 = c.P(2060, 280); cv2.line(c.cv, (int(X0), int(Y0)), (int(X1), int(Y1)), (20, 16, 20), int(58 * c.z), cv2.LINE_AA); cv2.line(c.cv, (int(X0), int(Y0)), (int(X1), int(Y1)), (58, 88, 126), int(44 * c.z), cv2.LINE_AA)
    for a, b in ((-140, 560), (1360, 2060)): xa, ya = c.P(a, 270); xb, yb = c.P(b, 262); cv2.line(c.cv, (int(xa), int(ya)), (int(xb), int(yb)), (200, 190, 184), int(42 * c.z), cv2.LINE_AA); cv2.line(c.cv, (int(xa), int(ya - 6 * c.z)), (int(xb), int(yb - 6 * c.z)), (255, 250, 246), int(32 * c.z), cv2.LINE_AA)
    c.fall('snow', 50, .6); c.text('CLEAN?', 960, 470, 130, at(18, 'clean') - .1, q, col=YEL); c.text('WHO DID THIS?', 960, 470, 120, q, None, col=YEL)
sfx(at(18, 'clean'), 'reveal', .7); sfx(at(18, 'somebody'), 'low', .9)
@scene(19, 20, 'cut')
def d19(c, t):
    q = at(19, 'then') - .1; c.bg('dining21' if False else 'kitchenday')
    if t < q: c.move(U(t, T(19), q), (960, 560, 1.1), (900, 540, 1.3)); c.bg('kitchenday'); c.tint = AMB; c.spr('h21act', 5, 800, G, 800); c.spr('mom21', 0, 1340, G - 10, 780, flip=True); c.text('NOT HUNGRY', 800, 80, 100, at(19, "you're") - .1, None)
    else: c.move(U(t, q, T(20)), (960, 560, 1.1), (900, 480, 1.4)); c.bg('kitchennight', tint=(.8, .8, 1.)); c.tint = DRK; c.spr('m21act', 6, 860, G, 830, **c.breathe(.02, 9)); n = min(6, 1 + int((t - q - .3) / .28)); c.text(f'EGGS: {max(1, n)}', 1400, 240, 140, q + .2, None, col=YEL)
sfx(at(19, 'then'), 'whoosh', .5); every(at(19, 'then') + .3, T(20), .28, 'pop', .7)
@scene(20, 21, 'cut')
def d20(c, t): q = at(20, 'your') - .1; b = at(20, 'even') - .1; c.move(U(t, T(20), T(21)), (960, 580, 1.1), (1000, 540, 1.4)); c.bg('kitchenday'); c.tint = AMB; prop(c, 2, 620, G - 20, 330); n = int(12 * U(t, T(20), q)); c.text(f'EATEN: {n}', 620, 500, 100, T(20) + .1, None, col=RED if n > 8 else YEL, world=True); c.spr('mom21', 1, 1230, G - 10, 800, **c.breathe()) if t > q else c.spr('h21act', 5, 1230, G, 780)
every(T(20) + .2, at(20, 'your'), .3, 'pop', .6); sfx(at(20, 'write'), 'scribble', 1.)
@scene(21, 23, 'cut')
def d21(c, t):
    q = T(22); b = at(22, 'no') - .1; c.move(U(t, T(21), T(23)), (960, 580, 1.0), (960, 570, 1.1)); c.bg('kitchenday'); c.tint = AMB; c.spr('mom21', 2, 960, G - 10, 790); c.spr('h21act', 5, 500, G, 780); c.act('d21act', [(T(21), 7), (b, 2)], 1430, G, 830); say(c, 'SOMETHING YOU TWO\nWANT TO TELL ME?', 960, 90, T(21) + .1, q, col=(196, 130, 30), size=54); c.text('NO.', 710, 330, 140, b, None, col=WHT, anim='slam'); c.text('NO.', 1170, 330, 140, b, None, col=WHT, anim='slam')
sfx(T(21) + .1, 'low', .6); sfx(at(22, 'no'), 'slam', 1.)
# ================= JUNE =================
card(T(23), 'JUNE', 'SUSPICIOUS', 1.6)
@scene(23, 24, 'whip')
def e23(c, t): q = at(23, 'you', 1) - .1; c.move(U(t, T(23), T(24)), (960, 570, 1.1), (900, 550, 1.35)); c.bg('kitchenday' if t < q else 'garden25'); c.tint = AMB if t < q else LAWN; c.act('m21act', [(T(23), 1), (q, 0)], 840 if t < q else 700 + 160 * U(t, q, T(24)), G, 830); c.text('EVERY JAR', 1400, 330, 110, at(23, 'every') - .1, q, col=YEL); c.text('ONE TRIP', 1400, 330, 130, at(23, 'one') - .1, None, col=GRN)
every(at(23, 'every'), at(23, 'you', 1) - .3, .4, 'pop', .8); sfx(at(23, 'one'), 'reveal', .7)
@scene(24, 25, 'cut')
def e24(c, t): q = at(24, 'he') - .1; x = lerp(1500, 860, U(t, T(24), q)); c.move(U(t, T(24), T(25)), (960, 570, 1.05), (900, 540, 1.3)); c.bg('kitchenday'); c.tint = AMB; c.spr('d21act', 3 if t < q else 1, x, G - (10 * abs(math.sin(t * 7)) if t < q else 0), 850); (prop(c, 6, -900, G, 10), None) if False else None; c.text('200 LB.\nALONE.', 420, 260, 110, at(24, 'alone') - .1, q, col=YEL); say(c, "DIDN'T LIKE WHERE IT WAS.", 1430, 330, q + .1, None, col=(176, 50, 50), size=50)
every(T(24) + .3, at(24, 'he'), .45, 'thud', .8); sfx(at(24, 'he'), 'pop', .7)
card(T(25), 'JULY', '95 DEGREES', 1.5)
@scene(25, 26, 'whip')
def e25(c, t): a, b = at(25, 'he') - .1, at(25, "it's") - .1; c.move(U(t, T(25), T(26)), (960, 570, 1.05), (960, 540, 1.25)); c.bg('garden25', tint=(1.12, 1.02, .82)); c.tint = (1.06, .98, .84); c.act('m21act', [(T(25), 2)], 620, G, 820); sweat(c, 680, 300, 120, 6); (c.act('d21more', [(a, 4)], 1260, G, 840), sweat(c, 1320, 300, 130, 7)) if t > a else None; c.glow(1700, 120, 420, (255, 230, 120), .6); c.text('95 F', 960, 190, 170, b, None, col=RED, anim='slam')
sfx(at(25, 'he'), 'pop', .7); sfx(at(25, 'ninety') - .2, 'slam', .8)
@scene(26, 27, 'cut')
def e26(c, t): q = at(26, 'you', 1) - .1; c.move(U(t, T(26), T(27)), (960, 580, 1.1), (900, 540, 1.3)); c.bg('kitchenday', blur=0 if t > q else 7); c.tint = AMB; (c.shadow(960, 850, 700), pic(c, 'props21', 4, 960, 850, 460, rot=3 * math.sin(t * 2)), c.text('CHALK?!', 960, 170, 140, at(26, 'chalk') - .1, None, col=YEL)) if t < q else (c.spr('m21act', 7, 820, G, 830), c.text('MY FAULT?', 1400, 330, 110, q + .1, None, col=YEL))
sfx(at(26, 'chalk'), 'clank', .9); sfx(at(26, 'you', 1), 'low', .6)
# ================= SEPTEMBER =================
card(T(27), 'SEPTEMBER', '4:00 AM', 1.7)
@scene(27, 28, 'whip')
def f27(c, t): c.cam(960, 560, 1.05); s = (t - T(27)) / 1.3; stairs(c, 2 * s, 900, 880, 170, 97, up=-1, tint=(.42, .44, .7)); c.tint = (.64, .67, .88); c.spr('m21act' if False else 'h21act', 1, 900, 880 - 26 * abs(math.sin(s * 2 * math.pi)), 710, shadow=False); c.text('5:00', 1450, 260, 130, at(27, 'you') - .1, at(27, 'at') - .1); c.text('4:00', 1450, 260, 160, at(27, 'four') - .1, None, col=YEL, anim='slam')
every(T(27) + .5, T(28), .65, 'step', .35); sfx(at(27, 'four'), 'clock', .9)
_ck = [at(28, 'clank', i) - .05 for i in range(3)]
@scene(28, 29, 'cut')
def f28(c, t):
    for x in _ck: c.shake(x, 10, .2)
    c.move(U(t, T(28), T(29)), (960, 560, 1.05), (960, 720, 1.6)); c.bg('door21'); c.glow(960, 800, 440, (255, 190, 110), .25 + .2 * max([0] + [math.exp(-6 * (t - x)) for x in _ck if t > x])); [c.text('CLANK', x, y, 110, q, q + .9, col=YEL, rot=r) for q, x, y, r in zip(_ck, (460, 1460, 560), (300, 420, 640), (-7, 6, 4))]
[sfx(x, 'clank', 1.4) for x in _ck]
@scene(29, 30, 'cut')
def f29(c, t): c.move(U(t, T(29), T(30)), (1000, 640, 1.3), (1080, 620, 1.8)); c.bg('door21'); c.tint = (.8, .7, .72); c.spr('m21act', 3, 960, G, 620)
sfx(at(29, 'keyhole'), 'low', .9)
def squat(c, t, t0, d, x=960, h=800): c.shadow(x, G, 520); c.spr('d21bar', SQ_[int(((t - t0) / d % 1) * 12)], x, G, h, shadow=False)
@functools.lru_cache(1)
def keymask():
    m = np.zeros((H, W), np.uint8); cv2.circle(m, (960, 430), 400, 255, -1); cv2.fillPoly(m, [np.array([[800, 700], [1120, 700], [1260, 1080], [660, 1080]], np.int32)], 255); return cv2.GaussianBlur(m, (0, 0), 14)
@scene(30, 31, 'cut')
def f30(c, t):
    a, b = at(30, "he's") - .1, at(30, 'and') - .1; op = U(t, T(30) + .9, T(30) + 1.5); c.move(U(t, T(30), T(31)), (960, 580, 1.0), (960, 520, 1.25)); c.bg('garage21', tint=(1.15, 1.08, 1.05)); c.tint = (1., .97, .95); squat(c, t, T(30), 2.4); c.glow(960, 200, 420, (255, 220, 150), .3); sweat(c, 1000, 330, 120, 4)
    if op < 1: cv2.multiply(c.cv, cv2.cvtColor(cv2.addWeighted(keymask(), 1 - op, np.full((H, W), 255, np.uint8), op, 0), cv2.COLOR_GRAY2BGR), dst=c.cv, scale=1 / 255)
    c.text('MORE THAN HE WEIGHS', 960, 110, 92, a, b, col=YEL); c.text('*whisper*', 1450, 480, 70, b, None, anim='fade')
sfx(T(30) + .1, 'reveal', 1.); every(T(30) + 1.2, T(31), 2.4, 'clank', .7)
@scene(31, 32, 'cut')
def f31(c, t):
    q = at(31, 'fifteen') - .15; b = at(31, "he's") - .1; d = at(31, 'one') - .1
    if t < q: c.move(U(t, T(31), q), (1000, 560, 1.2), (1050, 520, 1.45)); c.bg('door21'); c.tint = (.8, .7, .72); c.spr('m21act', 4, 900, G, 800)
    else: c.move(U(t, q, T(32)), (960, 540, 1.15), (960, 440, 1.6)); c.bg('garage21', tint=(1.15, 1.08, 1.05)); squat(c, t, T(30), 2.4); say(c, '15 IN A ROW.', 480, 200, q, b, col=(176, 50, 50), size=76); say(c, "HE'S GETTING STRONGER.", 560, 200, b, d, col=(176, 50, 50), size=70); say(c, 'ONE MORE.', 440, 200, d, at(31, 'one', 1) - .1, col=(176, 50, 50), size=90); say(c, 'ONE MORE.', 1480, 200, at(31, 'one', 1) - .1, None, col=(176, 50, 50), size=100)
sfx(at(31, 'fifteen'), 'low', .7); sfx(at(31, 'one'), 'clank', .9); sfx(at(31, 'one', 1), 'clank', 1.)
@scene(32, 33, 'cut')
def f32(c, t): a, b = at(32, 'or') - .1, at(32, 'scared') - .3; c.move(U(t, T(32), T(33)), (960, 540, 1.2), (940, 420, 1.65)); c.bg('door21'); c.tint = (.86, .78, .78); c.act('m21act', [(T(32), 4), (a, 2), (at(32, 'maybe', 1) - .1, 7)], 900, G, 830); c.text('HE KNEW!', 1420, 260, 120, T(32) + .1, a, col=YEL); c.text('OR... SCARED?', 1420, 260, 96, b, None, col=YEL)
sfx(T(32) + .1, 'slam', .7); sfx(at(32, 'scared'), 'pop', .8)
@scene(33, 34, 'cut')
def f33(c, t):
    q = at(33, 'and') - .1
    if t < q: c.cam(960, 560, 1.05); s = (t - T(33)) / 1.2; stairs(c, 2 * s, 900, 880, 160, 97, tint=(.42, .44, .7)); c.tint = (.64, .67, .88); c.spr('m21more', 1, 900, 880 - 24 * abs(math.sin(s * 2 * math.pi)), 760, shadow=False)
    else: c.move(U(t, q, T(34)), (960, 640, 1.15), (900, 700, 1.5)); c.bg('shelf25'); c.tint = (.8, .84, 1.); pic(c, 'm21more', 0, 960, G, 600); c.text('IDIOT :)', 1450, 260, 110, at(33, 'idiot') - .2, None, col=YEL)
every(T(33) + .3, at(33, 'and'), .6, 'step', .35); sfx(at(33, 'smiling'), 'reveal', .6)
@scene(34, 35, 'cut')
def f34(c, t): q = at(34, 'but') - .1; c.move(U(t, T(34), T(35)), (960, 570, 1.05), (960, 540, 1.25)); c.bg('kitchenday'); c.tint = AMB; c.spr('d21act', 0, 1330, G, 840); c.act('m21act', [(T(34), 2), (q, 5)], 640, G, 830); c.text('...', 980, 300, 170, T(34) + .4, q); c.text('GIFTS', 990, 110, 130, at(34, 'leave') - .1, None, col=GRN)
sfx(at(34, 'leave'), 'reveal', .6)
@scene(35, 36, 'cut')
def f35(c, t):
    q = at(35, 'the', 1) - .1; c.move(U(t, T(35), T(36)), (960, 570, 1.08), (960, 550, 1.3)); c.bg('garage21', tint=(1.1, 1.05, 1.02)); c.tint = GAR
    if t < q: f = at(35, 'forget') - .1; (c.spr('m21more', 2, 900, G, 820) if t < f else (prop(c, 4, 960, G, 330, 'props21b'), c.spr('m21more', 1, lerp(1100, 1700, U(t, f, q)), G, 800))); c.text('8 PLATES', 480, 240, 120, at(35, 'eight') - .1, f, col=YEL); c.text('"OOPS"', 480, 240, 120, f, None, col=YEL)
    else: b = at(35, 'in', 1) - .1; c.spr('m21more', 4, 860, G, 820, **c.breathe()); c.text('YOUR SIZE', 1400, 330, 120, b, None, col=GRN)
sfx(at(35, 'eight'), 'clank', 1.); sfx(at(35, 'forget'), 'thud', 1.); sfx(at(35, 'gloves'), 'reveal', .8)
@scene(36, 37, 'cut')
def f36(c, t):
    q = at(36, 'he') - .1
    if t < q: c.move(U(t, T(36), q), (960, 570, 1.1), (960, 550, 1.25)); c.bg('kitchenday'); c.tint = AMB; c.spr('m21more', 6, 860, G, 820); c.text('+12', 1400, 340, 170, T(36) + .5, None, col=YEL)
    else: c.move(U(t, q, T(37)), (960, 560, 1.08), (900, 540, 1.25)); c.bg('woods21', tint=(1.05, .95, .85)); c.tint = WARM; X0, Y0 = c.P(980, 430); X1, Y1 = c.P(2060, 400); [cv2.line(c.cv, (int(X0), int(Y0)), (int(X1), int(Y1)), col, int(w * c.z), cv2.LINE_AA) for col, w in (((20, 16, 20), 58), ((58, 88, 126), 44))]; c.spr('d21more', 5, 800, G, 860); c.text('BRANCH: FIXED', 1380, 660, 92, q + .4, None, col=GRN)
sfx(T(36) + .5, 'pop', .8); every(at(36, 'he') + .2, T(37), .45, 'knock', 1.)
# ================= DECEMBER =================
card(T(37), 'DECEMBER', '+30 POUNDS', 1.7)
@scene(37, 38, 'whip')
def g37(c, t):
    a, b = at(37, 'you', 1) - .1, at(37, "you've") - .1
    if t < a: c.move(U(t, T(37), a), (960, 560, 1.1), (900, 540, 1.2)); c.bg('garage21', tint=(1.1, 1.05, 1.02)); c.tint = GAR; c.spr('m21more', 3, 860, G, 840, **c.breathe()); c.text('+30 LB', 1400, 340, 150, at(37, 'thirty') - .1, None, col=GRN, anim='slam')
    elif t < b: c.move(U(t, a, b), (960, 560, 1.05), (960, 520, 1.2)); c.bg('woods21'); c.tint = SNOW; pull(c, 960, 170, 880, 7); c.fall('snow', 60, .7); c.text('ONE HAND', 430, 330, 130, at(37, 'one') - .1, None, col=YEL)
    else: c.move(U(t, b, T(38)), (960, 640, 1.15), (900, 700, 1.4)); c.bg('shelf25'); c.tint = (.8, .84, 1.); pic(c, 'm21more', 0, 960, G, 600); [c.text('Z', 1100 + 130 * ((t * .5 + i / 3) % 1), 560 - 260 * ((t * .5 + i / 3) % 1), 90, alpha=math.sin(((t * .5 + i / 3) % 1) * 3.14), world=True) for i in range(3)]
sfx(at(37, 'thirty'), 'slam', .9); sfx(at(37, 'one'), 'creak', .6)
def guests(c, t, fork=None, x=0):
    c.spr('mom21', 3, 330 + x, G - 90, 720); c.spr('rose22', 3 if fork is None or t < fork else 6, 1640, G - 80, 620, flip=True)
card(T(38), 'CHRISTMAS', 'THE REMATCH', 1.8)
@scene(38, 39, 'whip')
def k38(c, t): a = at(38, 'he') - .1; c.move(U(t, T(38), T(39)), (960, 580, 1.0), (960, 600, 1.15)); c.bg('dining21'); c.tint = XM; guests(c, t); aw(c, 'aw21a', 0, h=640); u = U(t, a, a + .5); pic(c, 'props21b', 0, lerp(960, 1130, u), 712 - 90 * math.sin(3.14 * u), 140); c.text('...', 960, 170, 200, at(38, 'everybody') - .1, None, col=YEL)
sfx(at(38, 'moves'), 'clank', .8); sfx(at(38, 'stops'), 'low', 1.)
@scene(39, 40, 'cut')
def k39(c, t):
    a, b = at(39, 'and') - .1, at(39, 'and', 1) - .1; fk = at(39, 'drops') - .1
    if t < a: c.shake(at(39, 'elbow') + .1, 14, .3); c.move(U(t, T(39), a), (1100, 620, 1.35), (1160, 600, 1.55)); c.bg('dining21'); c.tint = XM; aw(c, 'aw21a', 0, h=660)
    elif t < b: c.move(U(t, a, b), (960, 560, 1.1), (930, 540, 1.22)); c.bg('dining21'); c.tint = XM; c.spr('d21more', 0, 900, G, 860); c.radial(900, 420, .25); c.text('WHAT?!', 1430, 260, 150, a + .5, None, col=YEL, anim='slam')
    else: c.move(U(t, b, T(40)), (960, 560, 1.2), (960, 580, 1.4)); c.bg('dining21'); c.tint = XM; c.spr('rose22', 6 if False else 5, 860, G, 800); u = U(t, fk, fk + .35); pic(c, 'props21b', 2, 1200, lerp(520, G, u * u), 220, rot=500 * u); c.text('CLING!', 1430, 640, 110, fk + .35, None, col=YEL, rot=-6)
sfx(at(39, 'elbow') + .1, 'thud', 1.3); sfx(at(39, 'rolls'), 'whoosh', .7); sfx(at(39, 'sleeve') - .1, 'boom', 1.); sfx(at(39, 'drops') + .25, 'clank', 1.3)
@scene(40, 41, 'cut')
def k40(c, t):
    q = at(40, 'and') - .1
    if t < q: c.move(U(t, T(40), q), (960, 560, 1.1), (930, 540, 1.22)); c.bg('dining21'); c.tint = XM; c.spr('m21more', 3, 900, G, 850); c.radial(900, 420, .3); c.text('YOUR TURN', 1430, 260, 110, T(40) + .4, None, col=GRN, anim='slam')
    else: c.move(U(t, q, T(41)), (960, 560, 1.15), (960, 540, 1.3)); c.bg('dining21'); c.tint = XM; c.spr('mom21', 3, 960, G, 820); c.text('SAVE THE\nGLASSES', 1430, 260, 104, q + .2, None, col=YEL)
sfx(T(40) + .4, 'boom', 1.); sfx(at(40, 'glasses') - .1, 'clank', .7)
@scene(41, 42, 'cut')
def k41(c, t):
    q = [T(41), at(41, 'two') - .08, at(41, 'one') - .08]; k = [i for i in range(3) if t >= q[i]][-1]; c.cam(960, (640, 640, 640)[k], (1.08, 1.2, 1.34)[k] + .05 * U(t, q[k], q[k] + .6)); c.bg('dining21'); c.tint = XM; aw(c, 'aw21c', 0, h=660); c.text(str(3 - k), 960, 160, 230, q[k] + .02, None, col=YEL, anim='slam')
[sfx(x, 'slam', 1.) for x in (T(41) + .05, at(41, 'two'), at(41, 'one'))]
def clash(c, t, fr, h=660, amp=3): c.tremble(amp); aw(c, 'aw21c', fr, 960 + 2 * math.sin(t * 57), G, h, rot=.35 * math.sin(t * 41))
@scene(42, 43, 'cut')
def k42(c, t): b = at(42, 'the') - .1; c.move(U(t, T(42), T(43)), (960, 600, 1.05), (960, 620, 1.25)); c.bg('dining21'); c.tint = XM; guests(c, t); clash(c, t, 1 if t < b else 3); s = 1 + int(19 * U(t, T(42) + .4, at(42, 'twenty') + .1)); c.text(f'{s} SEC', 960, 160, 170, T(42) + .1, b, col=YEL); c.text('CREEEAK', 960, 160, 150, b, None, col=RED, rot=3 * math.sin(t * 22))
sfx(T(42), 'boom', 1.); every(T(42) + .5, at(42, 'twenty'), .5, 'heart', .9); sfx(at(42, 'table'), 'creak', 1.7)
@scene(43, 44, 'cut')
def k43(c, t): a, b, d = at(43, 'his') - .1, at(43, 'your') - .1, at(43, 'the') - .1; c.move(U(t, T(43), T(44)), (960, 620, 1.12), (960, 640, 1.28)); c.bg('dining21', tint=(1.1, .85, .8)); c.tint = (1.06, .9, .84); clash(c, t, 2 if t < b else 4, amp=5); potatoes(c, d, t); sweat(c, 800, 420, 100, 5); sweat(c, 1130, 400, 100, 5); c.text('1:00', 960, 150, 200, T(43) + .1, d, col=YEL); c.text('POTATO DOWN', 960, 150, 100, d + .2, None)
sfx(T(43) + .1, 'slam', .7); every(T(43) + .4, T(44), .45, 'heart', 1.); every(at(43, 'the') + .45, T(44), .77, 'thud', .5); sfx(at(43, 'red'), 'creak', 1.)
@scene(44, 45, 'cut')
def k44(c, t): q = at(44, 'one') - .1; b = at(44, 'after') - .1; c.move(U(t, T(44), T(45)), (960, 620, 1.2), (980, 620, 1.42)); c.bg('dining21', tint=(1.1, .85, .8)); c.tint = (1.06, .9, .84); clash(c, t, 5, amp=6); c.text('1 INCH', 960, 150, 170, q, at(44, "he's") - .1, col=YEL, anim='slam'); c.text("HE'S GOING DOWN!", 960, 150, 110, at(44, "he's") - .1, b, col=GRN); c.text('AFTER 15 YEARS', 960, 150, 110, b, None, col=YEL)
sfx(at(44, 'one'), 'slam', .9); every(T(44), T(45), .38, 'heart', 1.2); sfx(at(44, "he's"), 'riser', .8)
@scene(45, 46, 'cut')
def k45(c, t): q = at(45, "he's") - .1; c.move(U(t, T(45), T(46)), (1130, 540, 1.6), (1150, 510, 2.3)); c.bg('dining21'); c.tint = XM; aw(c, 'aw21c', 6, h=660); c.glow(1150, 500, 240, (255, 220, 140), .35 * U(t, q, q + .5)); c.text('SO PROUD', 480, 220, 130, at(45, 'proud') - .1, None, col=YEL)
sfx(at(45, "he's"), 'low', .5); sfx(at(45, 'proud'), 'reveal', .7)
_br = at(46, 'boom') - .06
@scene(46, 48, 'cut')
def k46(c, t):
    c.shake(_br, 40, .7); b = T(47); d = at(47, 'both') - .1; c.move(U(t, T(46), T(48)), (960, 630, 1.25), (960, 600, 1.05)); c.bg('dining21'); c.tint = XM; guests(c, t, 0); aw(c, 'aw21c', 7, h=660); splash(c, _br, 960, 690, 26, R=360); splash(c, _br + .05, 960, 690, 14, (92, 182, 232), R=330, seed=9); c.dust(_br, 960, G - 60, 26, 110, 1.); c.flash(_br, .25, a=.9)
    c.text('CRASH!', 960, 150, 240, _br, b, col=RED, anim='slam', rot=-3); c.text('NOT HIM. NOT YOU.', 960, 130, 110, at(47, 'not') - .1, d, col=YEL); c.text('HANDS: STILL UP', 960, 130, 110, d, None, col=GRN)
sfx(_br, 'boom', 1.7); sfx(_br + .03, 'snap', 1.4); sfx(_br + .1, 'clank', 1.2); sfx(_br + .2, 'splash', 1.); words_sfx(47, ['not', 'both'])
@scene(48, 50, 'cut')
def k48(c, t):
    a = at(48, 'then') - .1; g = at(48, 'nine') - .15; h_ = T(49); s = at(49, 'i') - .1; lau = a < t < g; c.move(U(t, T(48), T(50)), (960, 640, 1.05), (960, 640, 1.2)); c.bg('dining21'); c.tint = XM; prop(c, 3, 960, G + 20, 210, 'props21b', rot=2); pic(c, 'props21b', 1, 1010, G - 4, 90, rot=-70)
    c.act('aw21c', [(T(48), 8)], 520, G, 700, amp=.02 if lau else .006, sp=16 if lau else 2.2); (c.spr('d21more', 7, 1400, G, 780, sy=1 + (.02 * math.sin(t * 17) if lau else 0)) if t > a else c.spr('aw21c', 9, 1400, G, 700)); c.text('HA HA HA', 960, 200, 150, a + .2, g, col=YEL, rot=2 * math.sin(t * 9)); say(c, 'NINE MONTHS, CHAMP.', 1150, 170, g, at(48, 'heard') - .25, col=(176, 50, 50), size=74); say(c, 'I HEARD YOU ON THE STAIRS\nSINCE JANUARY.', 1150, 190, at(48, 'heard') - .25, h_, col=(176, 50, 50), size=62); say(c, 'I HEARD YOU SINCE SEPTEMBER.', 820, 170, s, None, size=68)
sfx(at(48, 'then'), 'crowd:3', .8); sfx(at(48, 'nine'), 'pop', .7); sfx(at(49, 'i'), 'pop', .8)
@scene(50, 51, 'cut')
def k50(c, t): q = at(50, 'and') - .1; f = at(50, 'forty') - .15; c.move(U(t, T(50), T(51)), (960, 560, 1.1), (900, 500, 1.4)); c.bg('dining21'); c.tint = XM; c.spr('mom21', 4, 960, G, 840, **c.breathe(.015, 6)); c.text('LAST PIECE', 1430, 260, 110, at(50, 'one') - .1, q, col=YEL); c.text('NOM', 1430, 330, 150, q + .3, f, col=YEL, rot=-6); say(c, '40 EGGS A WEEK.', 1480, 560, f, at(50, 'this') - .1, col=(196, 130, 30), size=78); say(c, 'THIS ONE IS MINE.', 1480, 560, at(50, 'this') - .1, None, col=(196, 130, 30), size=78)
sfx(at(50, 'one'), 'reveal', .6); sfx(at(50, 'and') + .3, 'pop', .9); sfx(at(50, 'this'), 'slam', .7)
@scene(51, 52, 'cut')
def k51(c, t): q = at(51, 'every') - .15; a = at(51, 'and') - .1; c.move(U(t, T(51), T(52)), (960, 570, 1.05), (1100, 530, 1.3)); c.bg('dining21', tint=(.72, .66, .8)); c.tint = (.86, .78, .82); c.spr('m21more', 5, 560, G, 820); c.spr('d21more', 2, 1240, G, 840, **c.breathe(.006, 2)); say(c, "EVERY YEAR I WAS AFRAID\nYOU'D STOP ASKING.", 560, 180, q, None, col=(176, 50, 50), size=60)
every(T(51) + .3, at(51, 'and'), .7, 'scribble', .35); sfx(at(51, 'every'), 'low', .5)
@scene(52, 53, 'whip')
def k52(c, t):
    a, b = at(52, 'two') - .1, at(52, 'and', 1) - .1; c.move(U(t, T(52), T(53)), (960, 580, 1.05), (960, 600, 1.3)); c.bg('garage21', tint=(1.3, 1.18, 1.05)); c.tint = AMB; c.spr('m21act', 5, 480, G, 800) if t > a else c.spr('h21act', 7, 480, G, 790); (c.spr('d21more', 3, 1460, G, 840) if t > b else None); (prop(c, 3, 800, 900, 180), prop(c, 3, 1120, 900, 180)) if t > a else None; (pic(c, 'props21', 7, 960, 890, 210 * back(U(t, b, b + .3))) if t > b else None); c.text('5:00 AM', 960, 180, 130, at(52, 'five') - .1, a, col=YEL); c.text('x2', 960, 200, 200, a, None, col=GRN, anim='slam')
sfx(at(52, 'five'), 'alarm', .4); sfx(at(52, 'two'), 'clank', 1.); sfx(at(52, 'and', 1), 'reveal', .8)
# ================= HONEST =================
@scene(53, 54, 'whip')
def z53(c, t):
    a, b = at(53, 'you') - .1, at(53, 'the') - .1; c.move(U(t, T(53), T(54)), (960, 560, 1.08), (920, 540, 1.25)); c.bg('garage21', tint=(1.3, 1.18, 1.05)); c.tint = AMB; c.spr('m21act', 5 if t < a else 2, 640, G, 820); (c.spr('d21act', 1, 1100, G, 830) if t > at(53, 'another') - .1 else None); [c.text(s, x, 270, z, q, e, col=col) for s, x, z, q, e, col in (('HONEST\nPART', 1390, 140, at(53, 'honest') - .05, a, YEL), ('NO SECRETS\nNEEDED', 1390, 110, a, b, WHT), ('BEST PLAN:\nA PARTNER', 1540, 84, b, None, GRN))]
sfx(at(53, 'honest'), 'pop', .9); words_sfx(53, ['you', 'the'])
_z4 = [T(54), at(54, 'hang') - .1, at(54, 'carry') - .1, at(54, 'squeeze') - .1, at(54, 'two') - .1, T(55)]
@scene(54, 55, 'cut')
def z54(c, t):
    k = [i for i in range(5) if t >= _z4[i]][-1]; q = _z4[k]; c.move(U(t, q, _z4[k + 1]), (960, 560, 1.06), (960, 540, 1.2))
    if k == 1: c.bg('woods21'); c.tint = SNOW; pull(c, 960, 170, 880, 0)
    elif k == 2: c.bg('garden25'); c.tint = LAWN; c.spr('m21act', 0, 960, G, 830)
    elif k == 3: c.bg('garage21', tint=(1.2, 1.1, 1.02)); c.tint = GAR; c.spr('h21act', 2, 960 + 3 * math.sin(t * 50), G, 800)
    else: c.bg('garage21', tint=(1.2, 1.1, 1.02)); c.tint = GAR; c.spr('m21more', 3, 960, G, 830, **c.breathe())
    c.text(('STRONG GRIP', '1. HANG', '2. CARRY', '3. SQUEEZE', '2-3x A WEEK')[k], 450, 240, 96, q + .05, None, col=(YEL, GRN, GRN, GRN, YEL)[k])
[sfx(x + .05, 'pop', .8) for x in _z4[:5]]
@scene(55, 56, 'cut')
def z55(c, t):
    a, b, d = at(55, 'keep') - .1, at(55, 'and', 1) - .1, at(55, 'arms') - .1; c.move(U(t, T(55), T(56)), (960, 600, 1.05), (960, 600, 1.2)); c.bg('dining21', blur=2); c.tint = XM; aw(c, 'aw21c', 0, 960, G, 680); c.text('CAREFUL!', 960, 150, 130, T(55) + .2, a, col=RED); c.text('SHOULDER BEHIND HAND', 960, 150, 96, a, at(55, 'stop') - .1, col=GRN); c.text('TWIST = STOP', 960, 150, 120, at(55, 'stop') - .1, d, col=YEL); c.text('ARMS DO BREAK', 960, 150, 110, d, None, col=RED); (c.glow(790, 560, 130, (90, 255, 130), .6) if a < t < at(55, 'stop') - .1 else c.glow(860, 520, 130, (255, 50, 40), .6 + .25 * math.sin(t * 9)) if t > at(55, 'twist') - .2 else None)
sfx(T(55) + .2, 'low', .8); words_sfx(55, ['keep', 'stop']); sfx(at(55, 'break'), 'snap', 1.2)
@scene(56, 57, 'cut')
def z56(c, t):
    q = at(56, 'half') - .1; b = at(56, 'thirty') - .1; c.move(U(t, T(56), T(57)), (960, 570, 1.08), (920, 550, 1.25)); c.bg('kitchenday'); c.tint = AMB; c.act('m21act', [(T(56), 6), (b, 2)], 700, G, 830); c.text('1/2 LB\nA WEEK', 1390, 260, 130, q, b, col=GRN); c.text('+30 LB?\nMOVIES', 1390, 260, 130, b, None, col=YEL)
words_sfx(56, ['half', 'thirty'])
@scene(57, 58, 'cut')
def z57(c, t): q = at(57, 'almost') - .1; c.move(U(t, T(57), T(58)), (960, 580, 1.0), (960, 590, 1.1)); c.bg('garage21', tint=(1.3, 1.18, 1.05)); c.tint = AMB; c.spr('m21act', 2 if t < q else 5, 620, G, 820); c.spr('d21act' if t < q else 'd21more', 0 if t < q else 3, 1300, G, 840); c.text('THE DAY AFTER', 960, 90, 100, at(57, 'day', 1) - .1, None, col=YEL)
sfx(at(57, 'day', 1), 'reveal', .7)
@scene(58, 59, 'whip')
def z58(c, t):
    a, b = at(58, 'send') - .1, at(58, 'and') - .1; c.move(U(t, T(58), DUR), (960, 600, 1.05), (960, 580, 1.14)); c.bg('dining21'); c.tint = XM; aw(c, 'aw21a', 7 if t > E_(58) + 1.5 else 0, 640, G, 660); c.text('WHO DO YOU\nWANT TO BEAT?', 1460, 220, 92, at(58, 'who') - .1, a, col=YEL); c.text('SEND IT TO THEM', 1460, 180, 84, a, None, col=YEL); c.text('SUBSCRIBE', 1470, 340, 112, at(58, 'subscribe') - .1, None, box=(225, 30, 40))
sfx(at(58, 'who'), 'pop', .9); sfx(at(58, 'send'), 'pop', .8); sfx(at(58, 'subscribe'), 'pop', 1.)
MUSIC = [(0, T(4), 122, 'am', 'build'), (T(4), T(5), 86, 'am', 'mystery'), (T(5), T(7), 116, 'maj', 'warm'), (_br * 0 + _bm + .3, T(9), 118, 'maj', 'warm'), (T(9), T(10), 96, 'am', 'build'), (T(10), T(14), 104, 'am', 'mystery'), (T(14), T(15), 128, 'am', 'build'), (T(15), T(23), 118, 'maj', 'warm'), (T(23), T(27), 128, 'maj', 'up'), (T(27), T(30), 84, 'am', 'mystery'), (T(30), T(34), 76, 'maj', 'love'),
         (T(34), T(38), 124, 'maj', 'up'), (T(38), T(41), 92, 'am', 'mystery'), (T(42), T(45), 138, 'am', 'build'), (T(45), T(46), 72, 'maj', 'love'), (at(48, 'then'), T(51), 122, 'maj', 'epic'), (T(51), T(52), 72, 'maj', 'love'), (T(52), DUR - 2.4, 122, 'maj', 'up')]
if __name__ == '__main__': main()
