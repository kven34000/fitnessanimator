# NeonFit 37 - What If You Failed the Firefighter Test 9 Times?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
from stairs import *
import kit
K.ANCH.update(f37act='mid', f37b='mid', f37stair='torso', f37drag='mid', f37res='mid', stone37='mid', fire37='mid', props37='mid', kidfire37='mid', mom21='feet', people28='feet', people30='feet')
K.REFH.update(f37act=800, f37b=830, f37drag=800, f37res=715, stone37=815, fire37=830, kidfire37=640)
MORN = (1.03, .98, .92); FIRE = (1.06, .82, .66); NT = (.62, .64, .9)
def aca(c, tint=None, blur=0, dark=0.): c.bg('academy37', tint=tint, blur=blur, dark=dark); c.tint = MORN
def a1(c, i, x, h=780, y=G - 10, **k): c.spr('f37act', i, x, y, h, **{**c.breathe(), **k})
def a2(c, i, x, h=800, y=G - 10, **k): c.spr('f37b', i, x, y, h, **{**c.breathe(), **k})
def stone(c, i, x, h=820, y=G - 20, **k): c.spr('stone37', i, x, y, h, **{**c.breathe(), **k})
def ff(c, i, x, h=880, y=G - 10, **k): c.spr('fire37', i, x, y, h, **{**c.breathe(), **k})
def pr(c, i, x, y, h, **k): pic(c, 'props37', i, x, y, h, **k)
def ember(c, n=46):
    r = random.Random(7)
    for i in range(n): v = r.uniform(120, 330); q = (r.uniform(0, 1200) + c.t * v) % 1200; x = r.uniform(0, W) + 40 * math.sin(c.t * 2 + i); y = H + 40 - q; s = r.uniform(2, 7); cv2.circle(c.cv, (int(x), int(y)), int(s), (90, 190, 255) if i % 3 else (150, 230, 255), -1, cv2.LINE_AA)
_sm = [None]
def smoke(c, a=.6, low=.5):   # dark smoke that hangs under the ceiling
    if _sm[0] is None: r = np.random.default_rng(3); n = cv2.GaussianBlur(cv2.resize(r.random((9, 32), np.float32), (W * 2, H), interpolation=cv2.INTER_CUBIC), (0, 0), 24); _sm[0] = (n - n.min()) / (n.max() - n.min())
    o = int(c.t * 60) % W; n = _sm[0][:, o:o + W]; g = np.clip(1.25 - np.linspace(0, 1, H)[:, None] / low, 0, 1); m = cv2.resize((np.clip(g * (.45 + .8 * n), 0, 1) * a * 255).astype(np.uint8), (W, H)); D = np.full((H, W, 3), (26, 24, 26), np.uint8); q = m[..., None].astype(np.float32) / 255; c.cv[:] = (c.cv * (1 - q) + D * q).astype(np.uint8)
def flick(c, x=130, y=820, r=620): c.glow(x, y, r, (255, 130, 40), .22 + .09 * math.sin(c.t * 11) + .05 * math.sin(c.t * 23))
def ins(c, dark=0., blur=0): c.bg('inside37', dark=dark, blur=blur); c.tint = FIRE
def lockers(c, tint=1.):
    P = lambda a, b: tuple(int(v) for v in c.P(a, b)); q = lambda *k: tuple(int(v * tint) for v in k); c.cv[:] = q(52, 44, 44); cv2.rectangle(c.cv, P(-600, 900), P(2600, 1500), q(92, 86, 84), -1); cv2.line(c.cv, P(-600, 900), P(2600, 900), q(30, 26, 28), max(2, int(8 * c.z)))
    for k in range(-2, 13):
        x = k * 178; cv2.rectangle(c.cv, P(x, 130), P(x + 170, 880), q(24, 20, 24), -1); cv2.rectangle(c.cv, P(x + 7, 138), P(x + 163, 872), q(132, 96, 62) if k % 2 else q(122, 88, 56), -1); [cv2.line(c.cv, P(x + 45, 190 + 22 * j), P(x + 125, 190 + 22 * j), q(70, 50, 34), max(1, int(7 * c.z))) for j in range(4)]; cv2.rectangle(c.cv, P(x + 134, 480), P(x + 148, 560), q(200, 200, 205), -1)
    c.tint = (.92, .9, .95)
def book(c, lines, title=''):   # open black book, written by hand
    x0, y0, w, h = 330, 90, 1260, 760; cv2.rectangle(c.cv, (x0 - 26, y0 - 24), (x0 + w + 26, y0 + h + 24), (26, 22, 24), -1); cv2.rectangle(c.cv, (x0, y0), (x0 + w, y0 + h), (206, 230, 242), -1); [cv2.line(c.cv, (x0 + 30, y0 + 130 + 88 * k), (x0 + w - 30, y0 + 130 + 88 * k), (188, 186, 162), 3) for k in range(8)]
    for i, (s, q) in enumerate(lines):
        if c.t < q: continue
        n = min(len(s), int((c.t - q) / .035) + 1); f = text_fr(s[:n], 76, (70, 36, 30), 0, F_HAND, None); c.fr(f, x0 + 50 + f.w / 2, y0 + 100 + 88 * i, 1, world=False)
def line_(c, x=1500): P = lambda a, b: tuple(int(v) for v in c.P(a, b)); [cv2.fillPoly(c.cv, [np.array([P(x - 26 + j, 940), P(x + 26 + j, 940), P(x + 60 + j, 1070), P(x - 60 + j, 1070)], np.int32)], (60, 220, 255), cv2.LINE_AA) for j in (0,)]
def drag(c, n, x, h, cy=1.2): f = sheet(n).fr[int((c.t / cy % 1) * 8)]; q = h / K.REFH[n]; c.shadow(x, G - 10, h * 1.0); c.fr(f, x, G - 10 - 5 * abs(math.sin(c.t * 2 * math.pi / cy)), q)
def meter(c, v, m=70, x=510, y=110, lab=''):   # feet meter
    box(c, x - 470, y - 70, 940, 140, .78); cv2.rectangle(c.cv, (x - 420, y + 14), (x + 420, y + 44), (70, 60, 62), -1); cv2.rectangle(c.cv, (x - 420, y + 14), (int(x - 420 + 840 * min(1, v / m)), y + 44), (90, 235, 100) if v >= m else (64, 214, 255), -1); label(c, f'{int(v)} / {m} FT {lab}', x, y - 26, 58, WHT)
def click(c, t0, big='CLICK.', col=WHT): c.text(big, 1450, 300, 150, t0, None, col=col, anim='slam')
# ---------- TEST ----------
YK = [(T(8), 1, 1), (T(12), 2, 1), (T(13), 2, 2), (T(15), 3, 4), (T(16), 4, 5), (T(19), 5, 6), (at(19, 'six') - .1, 6, 6), (T(20), 7, 7), (T(22), 8, 7), (T(25), 9, 7), (T(26), 9, 8)]
HON = [(T(8) + .1, T(11)), (T(12), T(14)), (T(15), T(17)), (T(19), T(20)), (T(20) + 1.8, T(24)), (T(25) + 1.8, T(28))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    n, s = [(n, s) for q, n, s in YK if t >= q][-1]; x = 1920 - 500; box(c, x, 36, 460, 150); label(c, f'TEST {n}', x + 232, 84, 66, YEL); label(c, f'STATION {s}/8', x + 232, 146, 50, WHT)
kit.OVER.append(hud)
def nxt(c, q): stone(c, 0, 1340, 690, flip=True); say(c, 'NEXT.', 1010, 330, q, None, size=110)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t): q = at(0, 'and') - .1; c.move(U(t, 0, T(1)), (960, 580, 1.05), (960, 540, 1.3)); aca(c); a1(c, 0, 960, 780) if t < q else a2(c, 7, 960, 840); c.text('FAILED: 9x', 960, 170, 150, at(0, 'nine') - .1, q, col=WHT, box=(200, 30, 45), anim='slam'); c.text('TEST 10', 480, 230, 150, at(0, 'tenth') - .1, None, col=YEL, anim='slam')
sfx(at(0, 'nine'), 'slam', 1.); sfx(q0_ := at(0, 'and') - .1, 'whoosh', .6); sfx(at(0, 'tenth'), 'boom', .9)
_1 = [at(1, 'eight') - .1, at(1, 'ten') - .1, at(1, 'fifty') - .1]
@scene(1, 2, 'cut')
def h1(c, t): climb(c, 'f37stair', 720, .8, X=760, t0=T(1), tint=(1., .93, .88)); [c.text(s, 1450, 250 + 150 * i, 110, q, None, col=(YEL, WHT, GRN)[i]) for i, (s, q) in enumerate(zip(('8 STATIONS', '10:20', '50 LB VEST'), _1))]
stepsfx(T(1), T(2), .8); [sfx(q, 'pop', .9) for q in _1]
@scene(2, 3, 'cut')
def h2(c, t): q = at(2, 'and') - .1; c.move(U(t, T(2), T(3)), (960, 560, 1.15), (960, 460, 1.55)); aca(c, blur=1); stone(c, 0 if t < q else 2, 960, 840, rot=1.2 * math.sin(t * 9) if t > q else 0); c.text('NO.', 1450, 300, 190, q + .2, None, col=WHT)
sfx(at(2, 'watch'), 'click', 1.2); sfx(at(2, 'shakes'), 'low', .8)
@scene(3, 4, 'whip')
def h3(c, t): q = at(3, 'alarm') - .1; c.move(U(t, T(3), T(4)), (960, 560, 1.0), (960, 520, 1.25)); c.bg('warehouse37'); flick(c, 960, 450, 700); ember(c); c.text('ALARM: REAL', 960, 190, 140, q, None, col=WHT, box=(200, 30, 45), anim='slam')
[sfx(T(3) + .3 + .5 * k, 'alarm', .8) for k in range(4)]; sfx(at(3, 'real'), 'boom', 1.1)
@scene(4, 5, 'cut')
def h4(c, t): c.move(U(t, T(4), T(5)), (960, 640, 1.1), (960, 740, 1.5)); ins(c); stone(c, 3, 960, 820); flick(c); smoke(c, .75, .6); ember(c)
sfx(T(4), 'low', 1.1); sfx(at(4, 'inside'), 'heart', 1.2)
# ================= AGE 8 =================
card(T(5), 'AGE 8', 'THE KITCHEN', 1.6)
_5 = [T(5), at(5, 'you', 1) - .1, at(5, 'you', 2) - .1, at(5, 'picked') - .1]
def burn(c): c.bg('kitchennight', tint=(1.25, .72, .42)); c.tint = FIRE
@scene(5, 6, 'whip')
def a5(c, t):
    k = max(i for i in range(4) if t >= _5[i]); c.move(U(t, T(5), T(6)), (960, 600, 1.08), (960, 580, 1.3)); burn(c); flick(c, 300, 800, 600); flick(c, 1700, 700, 600)
    (c.spr('kidfire37', 0 if k == 1 else 1, 960, G - 10, 470, **c.breathe(.02, 6)) if k < 2 else (c.spr('kidfire37', 2, 760, G - 10, 560), ff(c, 2, 1280, 900)) if k == 2 else ff(c, 0, 960, 920)); smoke(c, .8, .55); ember(c)
sfx(T(5) + .2, 'crash', .6); sfx(_5[1], 'cough', 1.); sfx(_5[2], 'mystery', .7); sfx(_5[3], 'love', .8)
@scene(6, 7, 'cut')
def a6(c, t): a, b = at(6, "i've") - .1, at(6, 'you', 2) - .1; b = at(6, 'close') - .35; c.move(U(t, T(6), T(7)), (960, 560, 1.15), (960, 460, 1.6)); burn(c); flick(c, 300, 800, 600); ff(c, 3 if t < a else 0, 900, 920); smoke(c, .7, .5); ember(c); say(c, "I'VE GOT YOU.", 1400, 260, a, b, size=88); say(c, 'YOU CAN CLOSE\nYOUR EYES.', 1400, 280, b, None, size=74)
sfx(at(6, "i've"), 'love', .9)
# ================= AGE 19 =================
card(T(7), 'AGE 19', '130 POUNDS', 1.7)
@scene(7, 8, 'whip')
def b7(c, t): c.move(U(t, T(7), T(8)), (960, 580, 1.05), (960, 560, 1.3)); aca(c); a1(c, 7, 960, 800); c.text('130 LB', 1440, 260, 140, at(7, 'hundred') - .2, at(7, 'with') - .1, col=YEL); c.text('WITH SHORTS', 1440, 260, 96, at(7, 'with') - .1, None, col=WHT)
sfx(at(7, 'hundred'), 'pop', .8); sfx(at(7, 'with'), 'pop', .8)
@scene(8, 9, 'cut')
def b8(c, t): a, b = at(8, 'he') - .1, at(8, 'you', 1) - .1; c.shake(b, 12, .3); c.move(U(t, T(8), T(9)), (960, 580, 1.08), (900, 600, 1.25)); aca(c); stone(c, 2, 1330, 700, flip=True); a1(c, 7 if t < a else 1 if t < b else 0, 640, 780 if t < b else 760); c.text('CAPTAIN STONE', 900, 150, 96, at(8, 'stone') - .1, a, col=YEL); c.text('+50 LB', 980, 330, 130, a, b, col=WHT, anim='slam')
sfx(at(8, 'stone'), 'low', .8); sfx(a8_ := at(8, 'he') - .1, 'clank', .9); sfx(at(8, 'you', 1), 'drop', .9)
_10 = at(10, 'captain') - .1
@scene(9, 10, 'cut')
def b9(c, t): climb(c, 'f37stair', 720, 1.1, X=760, t0=T(9), tint=(1., .93, .88)); c.text('3:00', 1450, 320, 170, at(9, 'three') - .1, at(9, 'with') - .1, col=YEL); c.text('+25 LB', 1450, 320, 160, at(9, 'with') - .1, None, col=WHT, anim='slam'); sweat(c, 780, 300)
stepsfx(T(9), T(10), 1.1); sfx(at(9, 'three'), 'pop', .8); sfx(at(9, 'with'), 'thud', .9)
@scene(10, 11, 'cut')
def b10(c, t):
    if t < _10: climb(c, 'f37stair', 720, 1.6, X=760, t0=T(10), tint=(1., .93, .88)); c.text(f'0:{int(40 * U(t, T(10), _10)):02d}', 1450, 330, 190, None, None, col=YEL)
    else: c.move(U(t, _10, T(11)), (960, 580, 1.08), (1000, 560, 1.25)); aca(c); a1(c, 0, 560, 760); nxt(c, at(10, 'next') - .1)
sfx(at(10, 'clicks'), 'click', 1.5); sfx(at(10, 'next'), 'thud', .8); stepsfx(T(10), _10, 1.6)
@scene(11, 12, 'cut')
def b11(c, t):
    q = at(11, 'you', 2) - .1
    if t < q: c.move(U(t, T(11), q), (960, 560, 1.1), (960, 540, 1.3)); c.bg('street_pm'); c.tint = (1., .86, .84); a1(c, 1, 860, 790); c.text('+ BACKPACK\n+ SAND', 1420, 260, 100, at(11, 'backpack') - .1, None, col=YEL)
    else: climb(c, 'f37stair', 720, .8, X=760, t0=q, tint=(.8, .8, 1.05)); c.text('200 STEPS', 1430, 330, 120, at(11, 'two') - .1, None, col=YEL)
words_sfx(11, ['backpack', 'two']); stepsfx(at(11, 'you', 2), T(12), .8)
@scene(12, 13, 'cut')
def b12(c, t): climb(c, 'f37stair', 720, .7, X=760, t0=T(12), tint=(1., .93, .88)); c.text('STAIRS: OK', 1430, 330, 120, at(12, 'finish') - .1, None, col=GRN, anim='slam')
sfx(at(12, 'finish'), 'ding', .9); stepsfx(T(12), T(13), .7)
@scene(13, 14, 'cut')
def b13(c, t):
    q = at(13, 'click') - .1
    if t < q: c.move(U(t, T(13), q), (960, 620, 1.1), (980, 640, 1.25)); c.tremble(2); aca(c); a1(c, 2, lerp(900, 1040, U(t, T(13), q)), 790, rot=3 * math.sin(t * 5)); c.text('100 FT', 460, 230, 130, at(13, 'hundred') - .1, None, col=YEL)
    else: c.move(U(t, q, T(14)), (960, 580, 1.08), (1000, 560, 1.2)); aca(c); a1(c, 6, 560, 780); nxt(c, at(13, 'next') - .1)
sfx(at(13, 'snake'), 'strain', .6); sfx(at(13, 'click'), 'click', 1.5); sfx(at(13, 'next'), 'thud', .8)
@scene(14, 15, 'cut')
def b14(c, t): x = lerp(900, 1500, U(t, T(14), T(15))); c.move(U(t, T(14), T(15)), (960, 620, 1.05), (1000, 640, 1.15)); c.bg('track27'); c.tint = WARM; c.shadow(x - 640, G - 10, 360); pr(c, 3, x - 640, G - 10, 300, rot=2 * math.sin(t * 6)); rp(c, x - 520, 860, x - 30, 700); c.spr('f37b', 5, -900, 0, 10, shadow=False); c.spr('p36push', int((t / 1.2 % 1) * 8), -900, G, 10, shadow=False); a1(c, 2, x, 780, rot=2 * math.sin(t * 5)) if False else c.spr('r28walk', int((t / 1.1 % 1) * 8), x, G - 10, 790, rot=10) if False else walk2(c, x)
def rp(c, x0, y0, x1, y1): [cv2.line(c.cv, tuple(int(v) for v in c.P(x0, y0)), tuple(int(v) for v in c.P(x1, y1)), col, max(2, int(w * c.z)), cv2.LINE_AA) for col, w in (((24, 34, 50), 16), ((110, 160, 205), 9))]
def walk2(c, x): f = sheet('f37stair').fr[(0, 1, 7, 3, 4, 5, 6, 7)[int((c.t / 1.2 % 1) * 8)]]; q = 780 / 800; c.shadow(x, G - 10, 340); c.fr(f, x, G - 10 - 8 * abs(math.sin(c.t * 5)), q, rot=9)
steps(T(14), T(15), .6); every(T(14) + .2, T(15), .9, 'strain', .3)
_15 = [T(15), at(15, 'hose') - .1, at(15, 'ladder') - .1, at(15, 'you') - .1, at(15, 'click') - .1]
@scene(15, 16, 'cut')
def b15(c, t):
    k = max(i for i in range(5) if t >= _15[i])
    if k == 0: climb(c, 'f37stair', 720, .6, X=760, t0=T(15), tint=(1., .93, .88))
    else: c.cam(960, 600, 1.12); c.shake(_15[3] + .5, 14, .3); aca(c); a1(c, 2, 900, 790) if k == 1 else a2(c, 2, 900, 800) if k == 2 else a1(c, 5 if t < _15[3] + .5 else 4, 900, 790) if k == 3 else nxt(c, 9999)
    c.text(('STAIRS: OK', 'HOSE: OK', 'LADDER: OK', 'OUCH.', 'CLICK.')[k], 440, 230, 110, _15[k] if k != 3 else _15[3] + .5, None, col=GRN if k < 3 else WHT)
[sfx(q, 'ding', .7) for q in (T(15) + .3, _15[1], _15[2])]; sfx(_15[3] + .5, 'clank', 1.2); sfx(_15[4] + .1, 'click', 1.5)
_h = [at(16, 'hit', k) - .05 for k in range(3)]
def hammer(c, x, hits, h=800, new=True):   # raise and hit on every time of hits
    t = c.t; u = [q for q in hits if t >= q]; nx = [q for q in hits if t < q]; dn = (u and t - u[-1] < .28) or not nx; (c.shake(u[-1], 14, .22) if u else None); (a2(c, 0 if dn else 1, x, h) if new else a2(c, 0 if dn else 1, x, h)); c.shadow(x + 430, G - 6, 380); pr(c, 3, x + 440, G - 6, 330, rot=84, sy=1.); (c.dust(u[-1], x + 330, G - 200, 10, 70, .4) if u else None)
@scene(16, 17, 'cut')
def b16(c, t): q = at(16, 'click') - .1; c.cam(1000, 620, 1.15); aca(c); (hammer(c, 760, _h) if t < q else nxt(c, 9999)); c.text('CLICK.', 480, 250, 150, q, None, col=WHT, anim='slam')
[sfx(q, 'thud', 1.2) for q in _h]; [sfx(q, 'knock', .8) for q in _h]; sfx(at(16, 'click'), 'click', 1.5)
@scene(17, 18, 'cut')
def b17(c, t): q = at(17, 'he', 1) - .1; b = at(17, 'he', 2) - .1; b = at(17, 'writes') - .4; c.move(U(t, T(17), T(18)), (960, 560, 1.12), (1000, 500, 1.6)); aca(c, blur=1); stone(c, 2 if t < b else 1, 960, 840); c.text('GOOD TRY', 1450, 300, 104, at(17, 'good') - .1, b, col=WHT); (cv2.line(c.cv, (1180, 320), (int(1180 + 540 * U(t, at(17, 'good') + .3, at(17, 'good') + .55)), 280), (60, 50, 235), 20, cv2.LINE_AA) if at(17, 'good') + .3 < t < b else None)
sfx(at(17, 'good') + .3, 'whoosh', .7); sfx(at(17, 'writes'), 'scribble', 1.); sfx(at(17, 'black'), 'mystery', .7)
# ================= AGE 21 =================
card(T(18), 'AGE 21', '160 POUNDS', 1.6)
_18 = [at(18, 'swing') + .2 + .75 * k for k in range(int((T(19) - at(18, 'swing') - .2) / .75) + 1)]
@scene(18, 19, 'whip')
def d18(c, t): c.move(U(t, T(18), T(19)), (1000, 600, 1.08), (1000, 620, 1.2)); c.bg('track27', tint=(1.0, .72, .62)); c.tint = (1., .82, .74); hammer(c, 760, _18); c.text('+30 LB', 1450, 280, 130, at(18, 'hundred') - .1, None, col=GRN)
[sfx(q, 'thud', 1.) for q in _18]; sfx(at(18, 'hundred'), 'pop', .8)
@scene(19, 20, 'cut')
def d19(c, t):
    q = at(19, 'you') - .1; b = at(19, "it's") - .1
    if t < q: climb(c, 'f37stair', 720, .6, X=760, t0=T(19), tint=(1., .93, .88)); c.text('5' if t < at(19, 'six') - .1 else '6', 1450, 380, 300, T(19) if t < at(19, 'six') - .1 else at(19, 'six') - .1, None, col=YEL, anim='slam')
    else: c.move(U(t, q, T(20)), (960, 560, 1.15), (960, 500, 1.5)); aca(c, blur=2); a2(c, 3, 900, 660) if False else a2(c, 7, 900, 820); c.text('STRONG', 1430, 330, 110, at(19, 'strong') - .1, b, col=WHT); (cv2.line(c.cv, (1220, 350), (int(1220 + 420 * U(t, at(19, 'strong') + .3, at(19, 'strong') + .5)), 315), (60, 50, 235), 20, cv2.LINE_AA) if at(19, 'strong') + .3 < t < b else None); c.text('TIRED +\nTHINKING', 1430, 340, 110, b, None, col=GRN)
sfx(T(19) + .02, 'slam', .7); sfx(at(19, 'six'), 'slam', .7); sfx(at(19, 'strong') + .25, 'whoosh', .6); sfx(at(19, "it's"), 'ding', .7)
# ================= TEST 7 =================
card(T(20), 'TEST 7', 'THE DUMMY', 1.6)
LX = 1560
@scene(20, 21, 'whip')
def e20(c, t): a, b = at(20, 'a') - .1, at(20, 'you') - .1; c.move(U(t, T(20), T(21)), (960, 620, 1.05), (900, 620, 1.12)); aca(c); line_(c, LX); drag(c, 'f37drag', lerp(420, 700, U(t, b, T(21))), 640, 1.4) if t > a else a2(c, 7, 640, 800); c.text('165 LB', 1080, 330, 140, at(20, 'hundred') - .15, b, col=YEL, anim='slam'); meter(c, 25 * U(t, b, T(21)), x=900) if t > b else None
sfx(at(20, 'hundred'), 'slam', .8); steps(at(20, 'you'), T(21), .7); sfx(at(20, 'drag'), 'strain', .6)
@scene(21, 22, 'cut')
def e21(c, t): c.shake(T(22) - .45, 12, .3); c.cam(960, 640, 1.1); aca(c); line_(c, LX); (drag(c, 'f37drag', lerp(980, 1160, U(t, T(21), T(22) - .45)), 760, 1.4) if t < T(22) - .45 else a1(c, 6, 1160, 780)); meter(c, lerp(48, 60, U(t, T(21), T(22) - .4)))
sfx(T(22) - .42, 'drop', .9); sfx(T(21), 'strain', .6)
@scene(22, 23, 'cut')
def e22(c, t): q = at(22, 'you', 1) - .1; c.move(U(t, T(22), T(23)), (1000, 640, 1.1), (1260, 760, 1.7)); c.tremble(2); aca(c); line_(c, LX); (drag(c, 'f37drag', lerp(1160, 1250, U(t, T(22), q)), 760, 1.7) if t < q else a1(c, 6, 1230, 800, flip=False)); meter(c, lerp(60, 68, U(t, T(22), q)))
sfx(T(22), 'strain', .8); sfx(at(22, 'you', 1), 'thud', .9); sfx(at(22, 'touch'), 'heart', 1.3)
@scene(23, 24, 'cut')
def e23(c, t): c.move(U(t, T(23), T(24)), (960, 540, 1.1), (960, 540, 1.2)); aca(c, blur=6, dark=.2); pr(c, 0, 960, 960, 800, rot=0); c.text('CLICK.', 960, 480, 220, T(23), None, col=WHT, anim='slam')
sfx(T(23) + .05, 'click', 2.); sfx(T(23) + .1, 'low', 1.)
@scene(24, 25, 'cut')
def e24(c, t): a, b = at(24, 'an') - .1, at(24, "you've") - .1; d = at(24, 'nobody') - .1; c.move(U(t, T(24), T(25)), (960, 580, 1.1), (960, 560, 1.3)); c.bg('kitchennight'); c.tint = (1., .9, .78); c.spr('mom21', 2 if t < b else 6, 1240, G - 20, 780, flip=True, **c.breathe()); a1(c, 1, 620, 790); c.text('AN OFFICE JOB', 700, 130, 84, a, at(24, 'with') - .1, col=YEL); c.text('WITH A CHAIR', 700, 130, 84, at(24, 'with') - .1, b, col=WHT); say(c, "YOU'VE DONE ENOUGH.", 800, 100, b, d, size=60); say(c, "NOBODY WOULD SAY\nYOU DIDN'T TRY.", 800, 110, d, None, size=54)
sfx(at(24, 'letter'), 'paper', 1.); sfx(at(24, "you've"), 'sad', .8)
# ================= TEST 9 =================
card(T(25), 'TEST 9', 'EVERYTHING WORKS', 1.6)
_25 = [at(25, 'stairs') - .15, at(25, 'hose') - .15, at(25, 'saws') - .15, at(25, 'hammer') - .15, at(25, 'dummy') - .15]
@scene(25, 26, 'whip')
def f25(c, t):
    k = max([i for i in range(5) if t >= _25[i]], default=-1)
    if k == 0: climb(c, 'f37stair', 720, .55, X=760, t0=_25[0], tint=(1., .93, .88))
    else:
        c.cam(960, 620, 1.1); aca(c)
        if k < 0: a2(c, 7, 900, 820)
        elif k == 1: a1(c, 2, lerp(840, 1000, U(t, _25[1], _25[2])), 790, rot=3 * math.sin(t * 7))
        elif k == 2: a1(c, 5, lerp(800, 1000, U(t, _25[2], _25[3])), 790)
        elif k == 3: hammer(c, 760, [_25[3] + .3, _25[3] + .75])
        else: line_(c, LX - 260); drag(c, 'f37drag', lerp(980, 1330, U(t, _25[4], T(26) - .3)), 760, .9); meter(c, lerp(50, 70, U(t, _25[4], T(26) - .4)))
    c.text(('STAIRS: OK', 'HOSE: OK', 'SAWS: OK', 'HAMMER: OK', '')[k], 460, 230 if k else 330, 110, _25[k], None, col=GRN) if 0 <= k < 4 else None
[sfx(q, 'ding', .8) for q in _25[:4]]; sfx(_25[3] + .3, 'thud', 1.); sfx(_25[3] + .75, 'thud', 1.); sfx(T(26) - .4, 'reveal', .9)
def pole(c, x, d, h=850): a2(c, 2, x, h, G - 10 - 26 * d); P = lambda a, b: tuple(int(v) for v in c.P(a, b)); [cv2.rectangle(c.cv, P(x - 330 - e, 40 - 30 * d - e), P(x + 520 + e, 110 - 30 * d + e), col, -1) for e, col in ((8, (18, 18, 22)), (0, (120, 130, 140)))]
_26 = [at(26, 'push') - .1, at(26, 'pull') - .1, at(26, "you've") - .1]
@scene(26, 28, 'cut')
def f26(c, t): e = T(27); c.move(U(t, T(26), T(28)), (960, 560, 1.0), (960, 520, 1.2)); c.tremble(3 if t > e else 0); aca(c, dark=.1 if t > e else 0); pole(c, 800, .5 - .5 * math.cos((t - T(26)) * 5)); sweat(c, 820, 300) if t > _26[2] else None; c.text('PUSH UP', 1430, 330, 120, _26[0], _26[1], col=YEL); c.text('PULL DOWN', 1430, 330, 110, _26[1], _26[2], col=YEL); c.text(f'0:{max(0, int(30 - 26 * U(t, _26[2], T(28)))):02d}', 1430, 330, 200, _26[2], e, col=WHT); c.text('3 MORE' if t < at(27, 'two') - .1 else '2 MORE', 1430, 330, 150, e if t < at(27, 'two') - .1 else at(27, 'two') - .1, None, col=YEL, anim='slam') if t > e else None
every(T(26) + .6, T(28), 1.26, 'clank', .7); every(at(26, "you've"), T(28), .5, 'clock', .7); sfx(T(27), 'strain', .9)
@scene(28, 29, 'cut')
def f28(c, t): q = at(28, 'ten') - .1; c.move(U(t, T(28), T(29)), (960, 540, 1.1), (960, 540, 1.2)); aca(c, blur=6, dark=.25); pr(c, 0, 960, 960, 800); c.text('CLICK.', 960, 480, 200, T(28), q, col=WHT, anim='slam'); c.text('10:24', 960, 480, 280, q, None, col=YEL, anim='slam')
sfx(T(28) + .05, 'click', 2.); sfx(at(28, 'ten'), 'boom', 1.)
@scene(29, 30, 'cut')
def f29(c, t): q = at(29, 'you') - .1; c.move(U(t, T(29), T(30)), (960, 600, 1.1), (900, 680, 1.45)); lockers(c, .8); a2(c, 3, 860, 830, G); c.text('4 SECONDS', 960, 130, 130, T(29) + .05, None, col=YEL)
sfx(T(29) + .1, 'low', 1.); every(at(29, 'you'), T(30), .9, 'clock', .5)
# ================= THE BOOK =================
@scene(30, 31, 'cut')
def g30(c, t): q = at(30, "it's") - .1; c.move(U(t, T(30), T(31)), (900, 640, 1.15), (900, 600, 1.4)); lockers(c, .85); a2(c, 3 if t < q else 4, 860, 830, G); pr(c, 1, 1270, G - 10, 190) if t < q else None; c.glow(1270, 880, 200, (255, 220, 130), .5) if t < q else None; [cv2.rectangle(c.cv, tuple(int(v) for v in c.P(1130, 996)), tuple(int(v) for v in c.P(1410, 1012)), (50, 84, 130), -1)] if t < q else None
sfx(at(30, 'bench'), 'mystery', .9); sfx(at(30, "it's"), 'paper', 1.)
@scene(31, 32, 'cut')
def g31(c, t): c.move(0, (960, 540, 1), (960, 540, 1)); lockers(c, .4); c.cv[:] = cv2.blur(c.cv, (25, 25)); w = [x[1] - .1 for x in PW[31]]; book(c, [('Test 1:  0:40.', T(31)), ("          He'll be back.", at(31, "he'll") - .1), ("Test 2:  He'll be back.", at(31, 'test', 1) - .1), ('Test 4:  Bad technique.', at(31, 'test', 2) - .1), ('          Tell him.', at(31, 'tell') - .1), ('          No. Let him find it.', at(31, 'no') - .1), ('          He found it.', at(31, 'he', -1) - .1)]); u = U(t, at(31, 'no') - .1, at(31, 'no') + .2); f = text_fr('          Tell him.', 76, (70, 36, 30), 0, F_HAND, None); cv2.line(c.cv, (610, 548), (int(610 + 250 * u), 538), (70, 36, 30), 8, cv2.LINE_AA) if u > 0 else None
[sfx(q, 'scribble', .7) for q in (T(31), at(31, "he'll"), at(31, 'test', 1), at(31, 'test', 2), at(31, 'tell'), at(31, 'no'), at(31, 'found'))]; sfx(at(31, 'found'), 'love', .8)
@scene(32, 33, 'cut')
def g32(c, t): lockers(c, .4); c.cv[:] = cv2.blur(c.cv, (25, 25)); book(c, [('Test 9:  4 seconds.', T(32)), ("The best heart I've seen", at(32, "it's") - .1), ('in 30 years.', at(32, 'thirty') - .2), ('If he comes back,', at(32, 'if') - .1), ("he's mine.", at(32, "he's") - .1)]); c.glow(960, 470, 600, (255, 220, 150), .22 * U(t, at(32, "he's"), T(33)), world=False)
[sfx(q, 'scribble', .7) for q in (T(32), at(32, "it's"), at(32, 'if'))]; sfx(at(32, "he's"), 'love', 1.)
@scene(33, 35, 'cut')
def g33(c, t): e = T(34); u = U(t, T(33), T(35)); lockers(c, .35); c.cv[:] = cv2.blur(c.cv, (25, 25)); f = sheet('props37').fr[2]; z = lerp(1.35, 1.6, u) if t < e else lerp(2.5, 2.8, U(t, e, T(35))); c.fr(f, 960 if t < e else 1080, 980 if t < e else 1640, z, rot=lerp(-3, 0, u), world=False)
sfx(T(33) + .1, 'paper', 1.); sfx(at(33, 'boy'), 'mystery', .7); sfx(T(34), 'love', 1.); sfx(T(34) + .1, 'boom', .6)
# ================= THE ALARM =================
@scene(35, 36, 'whip')
def i35(c, t): q = at(35, 'not') - .1; b = at(35, 'the', 2) - .1; on = int(t * 4) % 2; c.move(U(t, T(35), T(36)), (960, 580, 1.15), (900, 540, 1.4)); lockers(c, .8 if on else .6); a2(c, 7, 900, 830, G); c.glow(1500, 200, 420, (255, 50, 40), .7 * on); c.text('THE TEST BELL', 1430, 400, 84, q, b, col=WHT); (cv2.line(c.cv, (1120, 410), (int(1120 + 620 * U(t, q + .7, q + .95)), 385), (60, 50, 235), 20, cv2.LINE_AA) if q + .7 < t < b else None); c.text('THE OTHER ONE.', 1430, 400, 96, b, None, col=YEL, anim='slam')
[sfx(T(35) + .1 + .5 * k, 'alarm', 1.) for k in range(6)]; sfx(at(35, 'the', 2), 'boom', .9)
card(T(36), 'TEST 10', 'THE REAL ONE', 1.6)
@scene(36, 38, 'cut')
def i36(c, t): a, b, e = at(36, 'captain') - .1, at(36, 'the', 2) - .1, T(37); c.move(U(t, T(36), T(38)), (960, 560, 1.0), (960, 500, 1.35)); c.bg('warehouse37'); c.tint = (.95, .8, .8); flick(c, 960, 430, 700); (c.spr('people30', 7, 460, G - 20, 720, **c.breathe()) if t > at(36, 'trainee', 1) - .3 else None); ember(c, 60); c.text('STONE WENT BACK IN', 960, 150, 90, a, at(36, 'trainee', 1) - .3, col=YEL); c.text('TRAINEE: OUT', 960, 150, 110, at(36, 'trainee', 1) - .3, e, col=GRN); c.text('CAPTAIN: IN', 960, 150, 130, e, None, col=WHT, box=(200, 30, 45), anim='slam')
sfx(T(36), 'crash', .8); sfx(at(36, 'trainee', 1), 'pop', .7); sfx(T(37), 'boom', 1.1); sfx(T(36), 'low', 1.)
@scene(38, 39, 'cut')
def i38(c, t): q = at(38, 'in') - .1; c.pan = 700 * (t - T(38)) if t < q else 0; (c.cam(960, 640, 1.05), c.bg('sidetown', tint=(.42, .46, .78)), setattr(c, 'tint', NT), c.shadow(960, G - 20, 1000), pr(c, 5, 960, G - 20 - 4 * abs(math.sin(t * 13)), 600), c.glow(1240, 420, 260, (255, 50, 40), .6 * (int(t * 5) % 2)), c.speed(.35, 26)) if t < q else (c.move(U(t, q, T(39)), (960, 420, 1.2), (960, 360, 1.5)), c.bg('warehouse37'), flick(c, 960, 350, 700), ember(c, 60)); c.text('TRUCK: 6 MIN', 960, 170, 120, at(38, 'six') - .1, q, col=YEL); c.text('ROOF: 6 MIN', 960, 170, 130, q, None, col=YEL)
sfx(T(38), 'alarm', .7); sfx(T(38) + .5, 'alarm', .7); sfx(at(38, 'in'), 'low', 1.); sfx(at(38, 'roof'), 'crash', .7)
@scene(39, 40, 'cut')
def i39(c, t): c.move(U(t, T(39), T(40)), (960, 540, 1.3), (960, 460, 1.7)); c.bg('warehouse37', blur=2); c.tint = (.95, .82, .8); a2(c, 7, 960, 840); flick(c, 960, 400, 700); ember(c)
sfx(T(39) + .1, 'heart', 1.4); sfx(T(39) + .8, 'heart', 1.4)
_40 = [at(40, "don't") - .1, at(40, 'wet') - .2, at(40, 'tell') - .2, at(40, 'go') - .3]
@scene(40, 41, 'cut')
def i40(c, t):
    k = max([i for i in range(4) if t >= _40[i]], default=0); b = at(40, 'like') - .1
    if k < 3: c.move(U(t, T(40), _40[3]), (960, 580, 1.08), (960, 560, 1.25)); c.bg('warehouse37', blur=1); c.tint = (.95, .82, .8); a2(c, 7, 960, 820); flick(c, 960, 400, 700); ember(c); [c.text(s, 480, 230 + 0 * i, 96, _40[i], _40[i + 1], col=(WHT, (255, 200, 120), GRN)[i]) for i, s in enumerate(("DON'T RUN", 'WET JACKET', 'SAY WHERE'))]
    else: c.move(U(t, _40[3], T(41)), (960, 660, 1.1), (1040, 700, 1.3)); ins(c); a2(c, 5, lerp(620, 1000, U(t, _40[3], T(41))), 830, G - 10 - 5 * abs(math.sin(t * 5))); flick(c); smoke(c, .9, .68); ember(c); c.text('LOW. HAND ON THE WALL.', 960, 330, 80, _40[3] + .2, b, col=YEL); c.text('PRACTICED: 9x', 960, 330, 110, at(40, 'nine') - .15, None, col=GRN)
[sfx(q, 'pop', .7) for q in _40[:3]]; sfx(_40[1], 'splash', .8); sfx(_40[3], 'low', 1.); sfx(at(40, 'nine'), 'reveal', .7); every(_40[3], T(41), .7, 'cough', .35)
_41 = [T(41), at(41, 'you', 1) - .1, at(41, 'a') - .1]; _dr = [at(41, 'hit', 0) - .05, at(41, 'hit', 1) - .05]
@scene(41, 42, 'cut')
def i41(c, t):
    k = max(i for i in range(3) if t >= _41[i]); b = at(41, 'and', 1) - .1
    if k == 0: climb(c, 'f37stair', 720, .6, X=820, t0=T(41), tint=(1.15, .7, .5), dark=.2); flick(c, 300, 900, 700); smoke(c, .7, .5); ember(c)
    elif k == 1: c.move(U(t, _41[1], _41[2]), (960, 640, 1.1), (1000, 660, 1.25)); ins(c); a1(c, 2, lerp(840, 1060, U(t, _41[1], _41[2])), 790, rot=2 * math.sin(t * 6)); flick(c); smoke(c, .8, .55); ember(c)
    else: h = [q for q in _dr if t >= q]; c.cam(960, 600, 1.12); (c.shake(h[-1], 18, .3) if h else None); ins(c); a2(c, 6 if (h and t - h[-1] < .35) or (len(h) == 2 and t - h[-1] < 1.) else 0 if len(h) == 2 else 6, 960, 830) if h else a2(c, 7, 900, 820); flick(c); smoke(c, .75, .5); ember(c); c.text('NO WATCH.', 460, 330, 120, at(41, 'no') - .1, None, col=YEL)
    c.text('I KNOW STAIRS.', 1430, 330, 84, at(41, 'you') - .1, _41[1], col=GRN)
stepsfx(T(41), _41[1], .6); [sfx(q, 'crash', .8) for q in _dr]; [sfx(q, 'thud', 1.2) for q in _dr]; sfx(at(41, 'no'), 'low', .8)
@scene(42, 43, 'cut')
def i42(c, t): a, b = at(42, 'two') - .1, at(42, "that's") - .1; c.move(U(t, T(42), T(43)), (960, 680, 1.15), (820, 760, 1.6)); ins(c); stone(c, 3, 960, 820, G - 10); flick(c); smoke(c, .8, .58); ember(c); c.text('210 LB', 960, 300, 150, a, b, col=YEL, anim='slam'); c.text('NOT A DUMMY.', 960, 300, 120, b, None, col=WHT)
sfx(at(42, 'two'), 'boom', 1.); sfx(at(42, 'face'), 'heart', 1.4)
_43 = [T(43), at(43, 'three') - .1, at(43, 'two') - .1, at(43, 'you', 1) - .1, at(43, 'and', 0) - .1]
@scene(43, 44, 'cut')
def i43(c, t):
    k = max(i for i in range(5) if t >= _43[i]); c.tremble(3 if k < 3 else 1)
    if k < 3: c.cam(960, 560, 1.1); ins(c); pole(c, 860, .5 - .5 * math.cos((t - T(43)) * 5)); flick(c); smoke(c, .7, .5); ember(c); c.text(('PUSH UP', '3 MORE', '2 MORE')[k], 1430, 400, 130, _43[k], None, col=YEL, anim='slam')
    else: c.move(U(t, _43[3], T(44)), (960, 640, 1.1), (900, 620, 1.3)); ins(c); (c.fr(sheet('f37res').fr[0], 860, G - 10, 800 / 715.) if k == 3 else drag(c, 'f37res', lerp(860, 1000, U(t, _43[4], T(44))), 800, 1.6)); flick(c); smoke(c, .8, .55); ember(c); c.text('PULL.', 1450, 400, 170, _43[4], None, col=GRN, anim='slam')
sfx(T(43), 'strain', .8); [sfx(q, 'clank', 1.) for q in _43[:3]]; sfx(_43[4], 'strain', .9)
@scene(44, 45, 'cut')
def i44(c, t): q = at(44, 'you') - .1; b = at(44, "it's") - .1; c.move(U(t, T(44), T(45)), (960, 640, 1.05), (1020, 620, 1.2)); c.tremble(2); ins(c); c.glow(1850, 560, 500, (255, 245, 215), .25 + .75 * U(t, q, T(45))); drag(c, 'f37res', lerp(760, 1230, U(t, T(44), T(45))), 690, 1.2); flick(c, 300, 800, 700); smoke(c, .8, .55); ember(c); meter(c, lerp(50, 68, U(t, T(44), q)), 70); c.text('THE LINE: DAYLIGHT', 560, 330, 84, b, None, col=WHT)
steps(T(44), T(45), .6, .6); sfx(at(44, 'you'), 'reveal', .8); sfx(at(44, "it's"), 'love', .8)
@scene(45, 46, 'cut')
def i45(c, t): a, b = at(45, 'go') - .1, at(45, "that's") - .1; c.move(U(t, T(45), T(46)), (960, 580, 1.15), (900, 520, 1.45)); ins(c); drag(c, 'f37res', 960, 830, 1.8); flick(c); smoke(c, .75, .5); ember(c); say(c, 'GO. LEAVE ME.', 1420, 330, a, b, size=84); say(c, "THAT'S AN ORDER.", 1420, 330, b, None, size=78)
sfx(at(45, 'go'), 'pop', .7); sfx(at(45, "that's"), 'thud', .8)
@scene(46, 47, 'cut')
def i46(c, t):
    a, b = at(46, "i've") - .1, at(46, 'close') - .35; c.move(U(t, T(46), T(47)), (960, 520, 1.35), (960, 440, 1.75)); ins(c); drag(c, 'f37res', 960, 840, 2.2); flick(c); smoke(c, .6, .4); ember(c); say(c, "I'VE GOT YOU.", 1430, 300, a, b, size=88, col=(200, 140, 20)); say(c, 'YOU CAN CLOSE\nYOUR EYES.', 1430, 320, b, None, size=74, col=(200, 140, 20))
sfx(at(46, "i've"), 'love', 1.1)
_rf = at(47, 'and') - .1
@scene(47, 48, 'whip')
def i47(c, t): c.move(U(t, T(47), T(48)), (960, 600, 1.0), (960, 620, 1.18)); c.shake(at(47, 'roof'), 24, .8); c.bg('warehouse37'); c.tint = (1., .86, .82); flick(c, 960, 400, 700 if t < _rf else 1000); drag(c, 'f37res', lerp(620, 1180, U(t, T(47), T(48))), 690, 1.1) if t < _rf + .8 else (a1(c, 0, 1160, 760), c.spr('stone37', 3, -900, 0, 10, shadow=False)); ember(c, 90); c.dust(at(47, 'roof'), 960, 520, 40, 260, 1.4, (90, 90, 110)) if t > _rf else None; (c.flash(at(47, 'roof'), .4, col=(255, 190, 110), a=.6), None); meter(c, lerp(70, 84, U(t, T(47), at(47, 'eighty') + .3)), 70) if t < _rf else None; c.text('OUT!', 480, 240, 190, _rf + .3, None, col=GRN, anim='slam')
sfx(T(47) + .1, 'ding', .9); sfx(at(47, 'roof'), 'crash', 1.3); sfx(at(47, 'roof'), 'boom', 1.3); steps(T(47), _rf, .55)
# ================= HOSPITAL =================
card(T(48), 'HOSPITAL', 'ANGRY AT THE SOUP', 1.7)
@scene(48, 49, 'whip')
def j48(c, t): q = at(48, 'then') - .1; b = at(48, 'he', 1) - .1; c.move(U(t, T(48), T(49)), (960, 600, 1.08), (900, 600, 1.3)); c.bg('hospital25'); c.tint = NOON; stone(c, 4 if t < q else 5, 900, 830, G - 10); a2(c, 7, 1560, 800, flip=True); c.text('SOUP: 0/10', 960, 160, 100, at(48, 'angry') - .1, b, col=YEL)
sfx(at(48, 'soup'), 'pop', .8); every(at(48, 'he', 2), T(49), .5, 'clock', .6)
@scene(49, 50, 'cut')
def j49(c, t): a, b = at(49, 'nobody') - .1, at(49, 'i') - .1; c.move(U(t, T(49), T(50)), (860, 560, 1.3), (840, 540, 1.5)); c.bg('hospital25', blur=1); c.tint = NOON; stone(c, 5, 860, 830, G - 10); say(c, 'NOBODY TIMED IT.', 1370, 250, a, b, size=72); say(c, "I CAN'T COUNT\nTHAT ONE.", 1400, 270, b, None, size=76)
sfx(T(49) + .2, 'low', .6); sfx(at(49, 'nobody'), 'pop', .7)
card(T(50), 'TEST 11', 'TUESDAY', 1.6)
_50 = [T(50), T(50) + 1.7, T(50) + 2.6, T(50) + 3.4]
@scene(50, 51, 'whip')
def j50(c, t):
    q = at(50, 'nine') - .1; k = max(i for i in range(4) if t >= _50[i])
    if t > q: c.move(U(t, q, T(51)), (960, 540, 1.1), (960, 540, 1.25)); aca(c, blur=6, dark=.2); pr(c, 0, 960, 960, 800); c.text('9:51', 960, 480, 320, q, None, col=GRN, anim='slam')
    elif k < 2: climb(c, 'f37stair', 720, .5, X=760, t0=T(50), tint=(1., .93, .88))
    else: c.cam(960, 620, 1.1); aca(c); hammer(c, 760, [_50[2] + .3]) if k == 2 else (line_(c, LX - 260), drag(c, 'f37drag', lerp(1000, 1300, U(t, _50[3], q)), 760, .8))
stepsfx(T(50), _50[2], .5); sfx(_50[2] + .3, 'thud', 1.); sfx(at(50, 'nine'), 'boom', 1.); sfx(at(50, 'nine') + .1, 'clap', .9)
@scene(51, 52, 'cut')
def j51(c, t): a, b, d = at(51, 'he') - .1, at(51, 'and') - .1, at(51, "it's") - .1; c.move(U(t, T(51), T(52)), (960, 580, 1.08), (960, 560, 1.2)); aca(c, (1.05, .92, .84)); c.tint = SUNSET; stone(c, 0 if t < a else 7 if t < b else 6, 1220, 720, flip=True); a2(c, 7, 620, 700); c.glow(960, 620, 320, (255, 220, 140), .4) if t > b else None; c.text('CLICK.', 960, 150, 130, T(51), a, col=GRN); c.text('OLD. A LITTLE BIG.', 960, 120, 84, d, None, col=YEL)
sfx(T(51) + .05, 'click', 1.8); sfx(at(51, 'closes'), 'thud', .7); sfx(at(51, 'and'), 'love', 1.1)
# ================= HONEST =================
card(T(52), 'HONEST', 'PART', 1.4)
_52 = [at(52, 'cpat') - .15, at(52, 'eight') - .1, at(52, 'fifty') - .1, at(52, 'ten') - .1]
@scene(52, 53, 'whip')
def z52(c, t): climb(c, 'f37stair', 720, .8, X=700, t0=T(52), tint=(1., .93, .88)); [c.text(s, 1430, 220 + 135 * i, 100, q, None, col=(YEL, WHT, GRN, WHT)[i]) for i, (s, q) in enumerate(zip(('CPAT', '8 STATIONS', '50 LB VEST', '10:20'), _52))]
[sfx(q, 'pop', .8) for q in _52]; stepsfx(T(52), T(53), .8, .35)
@scene(53, 54, 'cut')
def z53(c, t): q = at(53, 'get') - .1; w = [at(53, 'get') - .1, at(53, 'stay') - .1, at(53, 'call') - .3]; c.move(U(t, T(53), T(54)), (960, 540, 1.0), (960, 520, 1.12)); c.bg('warehouse37'); flick(c, 960, 400, 700); ember(c); c.text('NEVER RUN IN', 960, 230, 140, at(53, 'never') - .1, q, col=WHT, box=(200, 30, 45), anim='slam'); [c.text(s, 960, 220 + 160 * i, 130, w[i], None, col=(YEL, YEL, GRN)[i]) for i, s in enumerate(('GET OUT', 'STAY OUT', 'CALL FOR HELP'))]
sfx(at(53, 'never'), 'slam', 1.); [sfx(at(53, x), 'pop', .9) for x in ('get', 'stay', 'call')]
_54 = [at(54, 'stairs') - .1, at(54, 'drag') - .1, at(54, 'carry') - .1]
@scene(54, 55, 'cut')
def z54(c, t):
    k = max([i for i in range(3) if t >= _54[i]], default=-1)
    if k == 0: climb(c, 'f37stair', 720, .7, X=700, t0=_54[0])
    else: c.cam(960, 620, 1.08); aca(c); a2(c, 7, 700, 820) if k < 0 else drag(c, 'f37drag', lerp(560, 760, U(t, _54[1], _54[2])), 760, 1.2) if k == 1 else a1(c, 5, lerp(620, 800, U(t, _54[2], T(55))), 790)
    [c.text(s, 1400, 270 + 140 * i, 84, _54[i], None, col=(YEL, WHT, GRN)[i]) for i, s in enumerate(('STAIRS + BACKPACK', 'DRAG IT', 'CARRY IT'))]
[sfx(q, 'pop', .8) for q in _54]
@scene(55, 56, 'cut')
def z55(c, t): a, b, d = at(55, 'ten') - .1, at(55, 'twice') - .1, at(55, 'and') - .1; c.move(U(t, T(55), T(56)), (960, 560, 1.1), (960, 540, 1.2)); aca(c, blur=1); a2(c, 7, 640, 820); c.text('LIGHT. 10 MIN.', 1370, 260, 100, a, None, col=YEL); c.text('2x A WEEK', 1370, 400, 110, b, None, col=GRN); c.text('SMOKE DETECTORS:\nTONIGHT', 1370, 600, 84, d, None, col=WHT, box=(200, 30, 45))
sfx(at(55, 'ten'), 'pop', .8); sfx(at(55, 'twice'), 'pop', .8); sfx(at(55, 'and') + .1, 'alarm', .6)
@scene(56, 57, 'cut')
def z56(c, t): a, b, d = at(56, 'four') - .1, at(56, "it's") - .1, at(56, 'you', 1) - .1; c.move(0, (960, 540, 1), (960, 540, 1)); lockers(c, .4); c.cv[:] = cv2.blur(c.cv, (25, 25)); book(c, [('Write it down.', at(56, 'write') - .1), ('4 seconds', a), ('is not a NO.', at(56, 'not') - .3), ("It's a NUMBER.", b), ('You can train a number.', d)])
[sfx(q, 'scribble', .7) for q in (at(56, 'write'), at(56, 'four'), at(56, "it's"), at(56, 'you', 1))]; sfx(at(56, 'number'), 'reveal', .7)
_ze = at(57, 'next') - .1
@scene(57, NP, 'cut')
def z57(c, t):
    a, b = at(57, 'write') - .1, at(57, 'and', 1) - .1; c.move(U(t, T(57), _ze) if t < _ze else U(t, _ze, DUR), (960, 580, 1.08), (960, 560, 1.22)); aca(c)
    if t < _ze: a2(c, 7, 640, 820); c.text('WHAT DID YOU\nFAIL?', 1370, 270, 110, T(57) + .3, a, col=YEL); c.text('NUMBER\nOF TRIES?', 1370, 270, 120, a, b, col=GRN); c.text('SUBSCRIBE', 1370, 270, 130, b, None, col=GRN)
    else: stone(c, 7, 960, 840); say(c, 'NEXT!', 1400, 300, _ze, None, size=160)
sfx(at(57, 'write'), 'scribble', .8); sfx(at(57, 'subscribe'), 'ding', .8); sfx(_ze, 'click', 1.4); sfx(_ze + .05, 'reveal', .8)
MUSIC = [(0, T(3), 120, 'am', 'build'), (T(3), T(5), 128, 'am', 'epic'), (T(5), T(7), 84, 'am', 'mystery'), (T(7), T(11), 112, 'maj', 'warm'), (T(11), T(17), 126, 'maj', 'up'), (T(17), T(18), 96, 'am', 'mystery'), (T(18), T(22), 128, 'maj', 'up'), (T(22), T(23), 110, 'am', 'build'), (T(23) + 1, T(25), 78, 'am', 'sad'), (T(25), T(28), 132, 'am', 'epic'), (T(29), T(33), 82, 'maj', 'love'), (T(33), T(35), 80, 'maj', 'love'), (T(35), T(39), 124, 'am', 'build'), (T(40), T(45), 132, 'am', 'epic'), (T(45), T(47), 84, 'maj', 'love'), (T(47), T(48), 134, 'maj', 'epic'), (T(48), T(50), 104, 'maj', 'warm'), (T(50), T(51), 132, 'maj', 'up'), (T(51), T(52), 90, 'maj', 'love'), (T(52), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
