# NeonFit 24 - What If You Did 1 More Push-Up Every Day for a Year?
import os, sys, functools
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(p24push='right', p24sis='right', p24act='mid', s24act='mid', s24knee='right', s24real='right', fam24='right', props24='mid', p24bed='mid', s24b='mid', people22='feet')
K.REFH.update(p24push=435, p24sis=450, p24act=845, s24act=788, s24knee=408, s24real=363, fam24=345, props24=600, p24bed=720, s24b=820, people22=850)
KN = (0, 1, 2, 3, 4, 3, 2, 1); RL = (0, 1, 2, 4, 5, 7, 3, 6)
def push(c, n, x, y, h, t0, d, seq=range(8), **k): c.spr(n, seq[int(((c.t - t0) / d % 1) * len(seq))], x, y, h, sh_w=h * 1.9, **k)
def pfx(t0, t1, d, g=.35): every(t0 + d * .5, t1, d, 'step', g)
# ---------- the wall of numbers ----------
CW, CH, NX = 53, 43, 25; WX, WY = 352, 168
@functools.lru_cache(24)
def numfr(n, hide=0):
    im = Image.new('RGBA', (NX * CW * 2, 15 * CH * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(1)
    for i in range(365):
        a, b, e = r.uniform(-5, 5), r.uniform(-4, 4), r.randint(0, 40)
        if i < n and i + 1 != hide: d.text(((i % NX + .5) * CW * 2 + a, (i // NX + .5) * CH * 2 + b), str(i + 1), font=font(F_HAND, 64), fill=(200 + e, 22, 38, 255), anchor='mm', stroke_width=1, stroke_fill=(200 + e, 22, 38, 255))
    return make_fr(np.array(im), 0, 0)
def cell(i): i -= 1; return WX + (i % NX + .5) * CW, WY + (i // NX + .5) * CH
def nums(c, n, sc=1., x=WX, y=WY, hide=0): c.fr(numfr(int(n), hide), x, y, .5 * sc, tint=(1., 1., 1.) if c.tint == (1., 1., 1.) else c.tint)
def room(c, n=0, tint=None, hide=0, **k): c.bg('wall24', tint=tint, **k); (nums(c, n, hide=hide) if n else None)
_br = {}
def bar(c, i, x, y, h=900):
    """pull-up frame hung by its bar at (x, y)"""
    f = sheet('p24bar').fr[i]
    if i not in _br: _br[i] = int((f.mips[0][1][..., 3] > 100).sum(1).argmax())
    o = f.ay; f.ay = _br[i]; c.fr(f, x, y, h / 896); f.ay = o
NT = (.5, .54, .86); NC = (.74, .77, .98)
def bedL(c, i, h=900, y=1075, **k): f = sheet('p24bed'); fr = f.fr[i]; s = h / f.ref; c.fr(fr, fr.w * s / 2 - 4, y, s, flip=True, **k)   # the bed comes in from the left edge: its foot end is cut in the drawing
# ---------- day / total ----------
DK = [(T(9), 7), (T(10), 7), (T(10) + .4, 30), (T(11), 30), (T(11) + .4, 45), (T(14), 45), (T(14) + .6, 100), (T(18), 100), (T(18) + .5, 150), (T(22), 150), (T(22) + .8, 165), (T(23), 165), (T(23) + .5, 200), (T(26), 200)]
def day(t):
    for (a, x), (b, y) in zip(DK, DK[1:]):
        if a <= t < b: return lerp(x, y, (t - a) / (b - a))
    return 0
HON = [(T(9) + 1.8, T(10)), (T(10), T(12)), (T(14) + 1.9, T(16)), (T(20) - .01, T(20)), (T(23) + 1.9, T(24))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    n = int(day(t)); x, y = 1920 - 580, 36; box(c, x, y, 540, 150); label(c, f'DAY {n}', x + 275, y + 48, 62, YEL); label(c, f'TOTAL {n * (n + 1) // 2:,}', x + 275, y + 110, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t): q = at(0, 'every') - .1; c.move(U(t, 0, T(1)), (960, 680, 1.15), (960, 660, 1.35)); room(c); push(c, 'p24push', 960, G, 480, 0, .8); c.text('+1 PUSH-UP', 960, 180, 160, at(0, 'one') - .05, None, col=YEL, anim='slam'); c.text('EVERY DAY', 960, 330, 90, q, None)
pfx(0, T(1), .8, .5); sfx(at(0, 'one'), 'slam', .9)
@scene(1, 2, 'cut')
def h1(c, t):
    a, b, d = T(1), at(1, 'day', 1) - .1, at(1, 'day', 2) - .1; e = at(1, 'you') - .1; n = 1 if t < b else 2 if t < d else int(2 + 363 * out3(U(t, d, d + 1.6))); c.cam(960, 540, 1); room(c, n if n > 2 else 0); c.move(U(t, a, T(2)), (960, 520, 1.0), (960, 480, 1.1)); room(c, n if n > 2 else 0)
    if n <= 2: c.text(str(n), 960, 480, 520, a if n == 1 else b, None, col=(205, 30, 45), stroke=0, f=F_HAND, world=True)
    c.text('...365', 960, 480, 330, d + 1.2, e, col=YEL, anim='slam')
    if t > e: c.spr('p24act', 1, 960, G, 760); c.text('1+2+3+...', 1450, 330, 100, e, None, col=YEL)
sfx(T(1), 'scribble', 1.); sfx(at(1, 'day', 1), 'scribble', 1.); every(at(1, 'day', 2), at(1, 'day', 2) + 1.5, .05, 'click', .5); sfx(at(1, 'day', 2) + 1.2, 'slam', .9)
@scene(2, 3, 'cut')
def h2(c, t): q = at(2, 'sixty') - .15; n = int(66795 * out3(U(t, q, at(2, 'ninety') + .3))); c.cam(960, 540, 1.05); room(c, 365, blur=9, dark=.3); c.text(f'{n:,}', 960, 440, 330, q, None, col=YEL); c.text('PUSH-UPS', 960, 680, 130, at(2, 'push') - .1, None)
every(at(2, 'sixty') - .1, at(2, 'ninety') + .3, .05, 'click', .5); sfx(at(2, 'push'), 'boom', .9)
@scene(3, 4, 'cut')
def h3(c, t): c.move(U(t, T(3), T(4)), (700, 640, 1.1), (560, 640, 1.45)); room(c, 213, tint=(.62, .64, .82)); c.tint = (.86, .84, .94); bedL(c, 0 if t < at(3, "can't") else 3); c.text('DAY 214', 1400, 260, 150, at(3, 'day') - .05, None, col=YEL, anim='slam')
sfx(at(3, 'day'), 'low', 1.1)
@scene(4, 5, 'cut')
def h4(c, t):
    q = at(4, 'number') - .1; q2 = at(4, 'so') - .1; X, Y = cell(214); c.move(U(t, T(4), q2), (960, 520, 1.1), (X, Y, 3.6)); room(c, 214 if t > q else 213, tint=(.8, .8, .95)); a = U(t, q, q + .3); c.glow(X, Y, 90, (255, 60, 70), .7 * a); x, y = c.P(X, Y); cv2.circle(c.cv, (int(x), int(y)), int(34 * c.z * a), (40, 214, 255), 7, cv2.LINE_AA) if a > 0 else None; c.text('WHO?', 960, 210, 210, q2, None, col=YEL, anim='slam')
sfx(at(4, 'number'), 'scribble', 1.2); sfx(at(4, 'so'), 'low', 1.)
# ================= DAY 1 =================
card(T(5), 'DAY 1', 'THE BET', 1.6)
@scene(5, 6, 'whip')
def a5(c, t): a, b = at(5, 'your') - .1, at(5, 'you') - .1; c.move(U(t, T(5), T(6)), (960, 560, 1.1), (1000, 560, 1.3)); room(c); c.tint = WARM; c.act('p24act', [(T(5), 1)], 560, G, 760); c.act('s24act', [(T(5), 0), (a, 4), (b, 3)], 1200, G, 620); c.text('9 YEARS OLD.\nNEVER LOSES.', 700, 200, 80, at(5, 'nine') - .1, b, col=YEL); say(c, "YOU CAN'T EVEN DO ONE.", 960, 140, b, None, col=(215, 80, 130))
sfx(at(5, 'nine'), 'pop', .8); sfx(at(5, 'you'), 'pop', .8)
@scene(6, 7, 'cut')
def a6(c, t):
    q = at(6, 'and') - .1; c.tremble(3); u = U(t, T(6) + .3, q + 1.4); fr = [0, 1, 2, 3, 4, 4, 5, 6, 7][min(8, int(u * 9))]; c.move(U(t, T(6), T(7)), (960, 680, 1.25), (1000, 700, 1.6)); room(c, tint=(1, 1, 1) if t < q else (.62, .6, .78)); c.spr('p24push', fr, 960 + 3 * math.sin(t * 60), G, 480, sh_w=900); sweat(c, 1300, 640, 120, 7); c.text(f'{min(4, 1 + int(t - T(6) - .6))} SEC', 480, 230, 130, T(6) + .6, q, col=YEL); c.text('CREEEAK', 960, 210, 150, at(6, 'sounds') - .1, None, col=RED, rot=3 * math.sin(t * 22))
sfx(T(6) + .5, 'creak', 1.); sfx(at(6, 'sounds'), 'creak', 1.6); sfx(at(6, 'horror') - .2, 'creak', 1.3)
@scene(7, 8, 'cut')
def a7(c, t):
    a, b, d = at(7, 'writes') - .1, at(7, 'tomorrow') - .1, at(7, 'if') - .1; room(c)
    c.move(U(t, T(7), T(8)), (1000, 540, 1.1), (1000, 500, 1.45)); room(c); c.tint = WARM; c.act('s24act', [(T(7), 5), (a - .2, 1), (a + 1.1, 2), (b, 3), (d, 0)], 1150, G, 640); c.text('1', 860, 420, 380, a + .3, None, col=(205, 30, 45), stroke=0, f=F_HAND, world=True, rot=-4); c.text('TOMORROW: 2', 1500, 190, 84, b, d, col=YEL); c.text('OR I GET\nYOUR ROOM', 1500, 220, 92, d, None, col=RED)
sfx(at(7, 'writes') + .2, 'scribble', 1.3); sfx(at(7, 'tomorrow'), 'pop', .8); sfx(at(7, 'if'), 'slam', .7)
@scene(8, 9, 'cut')
def a8(c, t): q = at(8, 'it') - .1; c.move(U(t, T(8), T(9)), ((960, 560, 1.1) if t < q else (330, 420, 1.7)), ((900, 540, 1.2) if t < q else (260, 380, 2.2))); room(c); c.tint = WARM; c.spr('p24act', 7, 960, G - 60 * abs(math.sin(t * 6)), 660) if t < q else None; c.glow(170, 330, 420, (255, 230, 150), .5) if t > q else None; c.text('A WINDOW!', 1350, 250, 130, q, None, col=YEL)
sfx(at(8, 'it'), 'reveal', .9)
# ================= WEEKS =================
card(T(9), 'DAY 7', 'EASY', 1.7)
@scene(9, 10, 'whip')
def b9(c, t): q = at(9, 'you') - .1; c.move(U(t, T(9), T(10)), (960, 660, 1.1), (960, 660, 1.3)); room(c, 7, tint=(1, 1, 1)); c.tint = WARM; push(c, 'p24push', 780, G, 440, T(9), .62); (c.shadow(1480, G - 10, 420), pic(c, 'props24', 1, 1480, G, 360)) if t > q - .3 else None; c.text('7? A JOKE.', 480, 220, 120, at(9, 'joke') - .3, q, col=GRN); c.text('ONE COMMERCIAL', 620, 200, 100, at(9, 'commercial') - .4, None, col=YEL)
pfx(T(9), T(10), .62); sfx(at(9, 'joke'), 'pop', .8)
@scene(10, 11, 'cut')
def b10(c, t): q = at(10, 'and') - .1; c.move(U(t, T(10), T(11)), (960, 700, 1.15), (900, 740, 1.4)); room(c, 30); c.tint = WARM; push(c, 'p24push', 780, G, 440, T(10), 1.) if t < q else c.spr('p24act', 0, 780, G, 800, **c.breathe(.03, 9)); c.shadow(1480, G - 10, 420); pic(c, 'props24', 1, 1480, G, 360); c.text('30', 420, 260, 230, T(10) + .3, None, col=YEL, anim='slam')
pfx(T(10), at(10, 'and'), 1.); sfx(T(10) + .3, 'slam', .8); sfx(at(10, 'and'), 'thud', 1.)
@scene(11, 12, 'cut')
def b11(c, t):
    q = at(11, "you're") - .1; f = at(11, "can't") + .2; c.shake(f, 16, .3); c.move(U(t, T(11), T(12)), (960, 700, 1.15), (960, 700, 1.4)); room(c, 45); c.tint = WARM; push(c, 'p24push', 960, G, 460, T(11), 1.3) if t < f else c.spr('p24act', 0, 960, G, 820, **c.breathe(.03, 9)); c.text('45', 420, 260, 230, T(11) + .3, q, col=YEL, anim='slam')
    if t > q: c.text('1 PUSH-UP\nAWAY', 430, 260, 110, q, None, col=RED); c.spr('s24act', 0, 1560, G, 600); 
sfx(T(11) + .3, 'slam', .8); sfx(at(11, "can't") + .2, 'thud', 1.2); sfx(at(11, "you're"), 'low', .9)
@scene(12, 13, 'cut')
def b12(c, t): q = at(12, 'who') - .1; c.move(U(t, T(12), T(13)), (1000, 520, 1.3), (1020, 460, 1.75)); room(c, 45, blur=3); c.tint = WARM; c.act('s24act', [(T(12), 4)], 1020, G, 720); say(c, 'WHO SAID ALL\nAT ONCE?', 480, 250, q, None, col=(215, 80, 130), size=74)
sfx(at(12, 'who'), 'pop', .9)
@scene(13, 14, 'cut')
def b13(c, t):
    a, b, d = at(13, 'five') - .1, at(13, 'with') - .1, at(13, 'the', 1) - .1
    if t < a: c.move(U(t, T(13), a), (960, 560, 1.2), (960, 620, 1.5)); room(c, 45); c.tint = WARM; c.spr('p24act', 1, 960, G, 800); c.radial(960, 560, .2); c.text('THE SECRET', 960, 150, 130, at(13, 'secret') - .1, None, col=YEL)
    else:
        c.cam(960, 700, 1.12); room(c, 45); c.tint = WARM; g = (t - a) % 1.; push(c, 'p24push', 960, G, 440, a, .5) if (g < .62 or t < b) and t < d else c.spr('p24act', 1 if t < d else 7, 960, G - (50 * abs(math.sin(t * 7)) if t > d else 0), 760)
        for i in range(5):
            k = back(U(t, a + i * .16, a + i * .16 + .25)); x = 400 + i * 280
            if k > 0: cv2.rectangle(c.cv, (int(x - 105 * k), int(250 - 80 * k)), (int(x + 105 * k), int(250 + 80 * k)), (90, 235, 100), -1); cv2.rectangle(c.cv, (int(x - 105 * k), int(250 - 80 * k)), (int(x + 105 * k), int(250 + 80 * k)), (255, 255, 255), 6); c.text('9', x, 245, int(120), None, None)
        [c.text('REST', 540 + i * 280, 370, 44, b + i * .1, None, col=YEL) for i in range(4)]
sfx(at(13, 'secret'), 'reveal', 1.); every(at(13, 'five'), at(13, 'five') + .8, .16, 'pop', .8); sfx(at(13, 'with'), 'pop', .6)
# ================= DAY 100 =================
card(T(14), 'DAY 100', '10 AT A TIME', 1.7)
_p = [T(14), at(14, 'ten', 1) - .1, at(14, 'ten', 2) - .1, at(14, 'ten', 3) - .1, T(15)]
@scene(14, 15, 'whip')
def c14(c, t):
    i = [k for k in range(4) if t >= _p[k]][-1]; bg = ('wall24', 'kitchenday', 'sidetown', 'lobby22')[i]; c.move(U(t, _p[i], _p[i + 1]), (960, 680, 1.12), (960, 680, 1.28)); c.bg(bg); c.tint = WARM; (nums(c, 100) if i == 0 else None); (pic(c, 'props24', 7, 1560, G - 30, 640) if i == 2 else None)
    if i == 3: c.spr('people22', 6, 1500, G - 20, 700); c.spr('people22', 1, 330, G - 20, 650)
    push(c, 'p24push', 900, G, 440, T(14), .55); s = ('MORNING', 'AFTER LUNCH', 'BUS STOP', 'NOT MY FLOOR')[i]; c.text(f'+10  {s}', 760 if i else 700, 200, 100, _p[i] + (1.75 if i == 0 else .05), None, col=GRN)
pfx(T(14), T(15), .55); [sfx(_x, 'whoosh', .6) for _x in _p[1:4]]; sfx(_p[3] + .3, 'ding', .9)
@scene(15, 16, 'cut')
def c15(c, t):
    a, b, d = at(15, 'your') - .1, at(15, 'not') - .1, at(15, 'in') - .1
    if t < a: c.move(U(t, T(15), a), (960, 520, 1.6), (960, 540, 1.0)); room(c, 45 + 60 * U(t, T(15), a)); 
    else: c.move(U(t, a, T(16)), (960, 540, 1.2), (960, 480, 1.45)); room(c, 105, blur=3); c.tint = WARM; c.act('p24act', [(a, 3), (b, 2), (d, 3)], 900, G, 820); c.text('TIGHT SHIRT', 1420, 260, 100, a, b, col=YEL); c.text('NOT EVERYWHERE', 1420, 260, 78, b, d, col=RED); c.text('GOOD PLACES', 1420, 260, 100, d, None, col=GRN); (c.glow(880, 420, 220, (90, 255, 130), .5 + .2 * math.sin(t * 8)) if t > d else None)
every(T(15), at(15, 'your'), .11, 'scribble', .35); words_sfx(15, ['not', 'in'])
@scene(16, 17, 'cut')
def c16(c, t): q = at(16, 'my') - .1; c.move(U(t, T(16), T(17)), (960, 580, 1.1), (960, 540, 1.3)); c.bg('school', blur=2); c.tint = NOON; c.act('p24act', [(T(16), 3)], 960, G, 800); c.spr('people22', 5, 400, G - 10, 720); c.spr('people22', 2, 1520, G - 10, 560); c.text('WHAT GYM?', 960, 130, 110, at(16, 'gym') - .1, q); say(c, "MY SISTER'S.", 960, 130, q, None, size=90)
sfx(at(16, 'my'), 'pop', .9)
@scene(17, 18, 'cut')
def c17(c, t): q = at(17, 'she') - .1; q2 = at(17, 'helps') - .1; c.move(U(t, T(17), T(18)), (960, 680, 1.2), (960, 640, 1.55)); room(c, 118); c.tint = WARM; push(c, 'p24sis', 960, G, 640, T(17), 1.2); c.text('HOMEWORK', 480, 230, 100, at(17, 'homework') - .1, q2, col=YEL); c.text('"IT HELPS\nME THINK"', 480, 260, 100, q2, None, col=(255, 150, 190))
pfx(T(17), T(18), 1.2, .5); sfx(at(17, 'homework'), 'scribble', .8)
# ================= DAY 150 =================
card(T(18), 'DAY 150', 'OUCH', 1.5)
@scene(18, 19, 'whip')
def d18(c, t): q = at(18, 'shoulder') - .1; c.move(U(t, T(18), T(19)), (960, 600, 1.1), (960, 440, 1.6)); room(c, 150, blur=2); c.tint = WARM; c.act('p24act', [(T(18), 7 if False else 3), (q, 2)], 960, G, 820); a = .6 + .35 * math.sin(t * 10); c.glow(1010, 480, 130, (255, 50, 60), a) if t > q else None; c.text('PINCH!', 1430, 300, 120, at(18, 'pinch') - .1, None, box=(200, 30, 45))
sfx(at(18, 'pinch') - .1, 'alarm', .5)
@scene(19, 21, 'cut')
def d19(c, t):
    q = at(19, 'your') - .1; b = T(20); b2 = at(20, 'you') - .1; c.move(U(t, T(19), T(21)), (960, 580, 1.1), (1060, 500, 1.5)); room(c, 150); c.tint = WARM; (push(c, 'p24push', 640, G, 420, T(19), 1.6) if t < q else c.spr('p24act', 0 if t < b else 1, 620, G, 760)); c.act('s24act', [(T(19), 0), (q, 5), (b, 3), (b2, 4)], 1240, G, 640) if t > q - .4 else None; c.text('*CLICK*', 1500, 330, 80, at(19, 'shuts') - .05, b, col=YEL); say(c, 'PUSH-UPS ONLY PUSH.', 760, 150, b, b2, col=(215, 80, 130)); say(c, 'YOU HAVE TO PULL TOO.', 760, 150, b2, None, col=(215, 80, 130))
sfx(at(19, 'shuts'), 'click', 1.8); sfx(T(20), 'pop', .8); sfx(at(20, 'you'), 'pop', .8)
@scene(21, 22, 'cut')
def d21(c, t):
    a, b = at(21, "she's", 1) - .1, at(21, 'for') - .1
    if t < b: c.move(U(t, T(21), b), (960, 480, 1.4), (960, 440, 1.6)); room(c, 150, blur=3); c.tint = WARM; c.act('s24act', [(T(21), 0), (a, 2)], 960, G, 740); c.text("SHE'S RIGHT", 480, 260, 110, T(21) + .1, a); c.text("SHE'S 9.\nSHE'S RIGHT.", 480, 260, 110, a, None, col=YEL)
    else: c.move(U(t, b, T(22)), (960, 560, 1.05), (960, 560, 1.2)); c.bg('play24'); c.tint = NOON; [cv2.line(c.cv, tuple(map(int, c.P(x, 230))), tuple(map(int, c.P(x, G - 20))), (120, 118, 116), int(24 * c.z), cv2.LINE_AA) for x in (600, 1320)]; cv2.line(c.cv, tuple(map(int, c.P(590, 236))), tuple(map(int, c.P(1330, 236))), (190, 188, 184), int(18 * c.z), cv2.LINE_AA); u = ((t - b) / 1.4) % 1; bar(c, (0, 1, 2, 3, 4, 5, 6, 1)[int(u * 8)], 960, 236, 860); c.text('PUSH = PULL', 400, 170, 104, b + .1, None, col=GRN)
sfx(at(21, "she's", 1), 'pop', .8); every(at(21, 'for') + .7, T(22), 1.4, 'creak', .35); sfx(at(21, 'for'), 'whoosh', .6)
@scene(22, 23, 'cut')
def d22(c, t): c.move(U(t, T(22), T(23)), (960, 560, 1.2), (960, 500, 1.4)); room(c, int(150 + 14 * U(t, T(22), T(23))), blur=2); c.tint = WARM; c.act('p24act', [(T(22), 7)], 900, G - 60 * abs(math.sin(t * 6)), 760); c.text('PINCH: GONE', 1420, 260, 104, at(22, 'gone') - .3, None, col=GRN)
sfx(at(22, 'gone') - .1, 'reveal', .9)
# ================= DAY 200 =================
card(T(23), 'DAY 200', '20 SETS OF 10', 1.7)
@scene(23, 25, 'whip')
def e23(c, t):
    q, q2 = at(23, 'but') - .1, T(24); c.move(U(t, T(23), T(25)), (960, 680, 1.1), (960, 600, 1.3)); room(c, 200); c.tint = WARM
    if t < q2: push(c, 'p24push', 960, G, 460, T(23), .55); c.text('40 IN A ROW?', 480, 230, 104, at(23, 'forty') - .1, q, col=YEL); c.text('NO SHOWING OFF', 540, 230, 90, q, None)
    else: c.spr('p24act', 3, 960, G, 820, sx=1 + .02 * math.sin(t * 14)); c.spr('s24act', 4, 1450, G, 600); c.text('...A LITTLE.', 460, 260, 110, q2 + .1, None, col=GRN); c.glow(880, 420, 260, (255, 230, 150), .5)
pfx(T(23), T(24), .55); sfx(at(23, 'forty'), 'pop', .8); sfx(T(24) + .1, 'reveal', .8)
@scene(25, 26, 'cut')
def e25(c, t):
    a, b = at(25, 'you') - .1, at(25, 'you', 1) - .1
    if t < a: c.cam(960, 540, 1); room(c, 205, blur=16, dark=.3); u = U(t, T(25), a - .3); X, Y, R = 960, 520, 240; cv2.circle(c.cv, (X, Y), R + 26, (20, 14, 16), -1, cv2.LINE_AA); [cv2.ellipse(c.cv, (X, Y), (R, R), -90, i * 36 + 3, i * 36 + 33, (110, 255, 90), 46, cv2.LINE_AA) for i in range(10) if u * 10 > i]; c.text('1 HOUR', 960, 510, 100); c.text('IN SMALL PIECES', 960, 160, 100, at(25, 'small') - .1, None, col=YEL)
    elif t < b: c.move(U(t, a, b), (960, 540, 1.25), (960, 500, 1.4)); room(c, 205, blur=2); c.tint = WARM; c.spr('p24act', 3, 960, G, 800); c.text('FEEL\nLIKE IT?', 420, 290, 110, a, None); cv2.line(c.cv, (130, 300), (130 + int(580 * out3(U(t, a + .8, a + 1.1))), 280), (64, 52, 255), 16, cv2.LINE_AA) if t > a + .8 else None
    else: c.move(U(t, b, T(26)), (960, 520, 1.1), (900, 460, 1.7)); room(c, 210)
every(T(25), at(25, 'you') - .3, .22, 'click', .6); sfx(at(25, 'you') + .8, 'whoosh', .6)
# ================= DAY 214 =================
card(T(26), 'DAY 214', '103 F', 1.7)
@scene(26, 27, 'whip')
def f26(c, t): c.rot = 0; k = .5 + .5 * U(t, T(26), T(26) + 2); c.ox = 14 * k * math.sin(t * 2.1); c.oy = 10 * k * math.sin(t * 2.7); c.move(U(t, T(26), T(27)), (760, 620, 1.1), (480, 560, 1.7)); room(c, 213, tint=(.78, .74, .82), blur=3 + 3 * math.sin(t * 2)); c.tint = (.96, .9, .94); c.act_ = 0; q = at(26, 'fever') - .1; bedL(c, 0 if t < q else 1); c.text('103 F', 1420, 280, 190, at(26, 'a', 0) if False else at(26, 'fever') + .5, None, box=(200, 30, 45))
sfx(T(26) + 1.8, 'low', 1.); sfx(at(26, 'fever') + .5, 'alarm', .5)
@scene(27, 28, 'cut')
def f27(c, t):
    a, b, d = at(27, 'your') - .1, at(27, 'the') - .1, at(27, 'no') - .1; c.shake(a + .5, 14, .3); c.tremble(3 if t < a else 0); c.move(U(t, T(27), T(28)), (760, 640, 1.1), (560, 620, 1.35)); room(c, 213, tint=(.78, .74, .82)); c.tint = (.96, .9, .94); bedL(c, 2 if t < a + .4 else 3 if t < b else 0); c.text('5 DAYS', 1400, 250, 170, at(27, 'five') - .1, d, col=YEL, anim='slam'); c.text('NO TRAINING', 1400, 240, 110, d, None, box=(200, 30, 45)); c.text('NOT ONE', 1400, 460, 110, at(27, 'not') - .1, None, box=(200, 30, 45))
sfx(at(27, 'your') + .45, 'thud', 1.2); sfx(at(27, 'five'), 'slam', .8); words_sfx(27, ['no', 'not'])
@scene(28, 29, 'cut')
def f28(c, t):
    q = at(28, 'and') - .1; X, Y = cell(214); c.move(U(t, T(28), T(29)), (960, 520, 1.05), (X, Y - 10, 4.2)); room(c, 213, tint=(.8, .78, .92)); 
    if t > q: a = U(t, q, q + .3); x, y = c.P(X, Y); [cv2.ellipse(c.cv, (int(x), int(y)), (int(30 * c.z * a), int(24 * c.z * a)), 0, i * 30, i * 30 + 16, (40, 40, 60), 6, cv2.LINE_AA) for i in range(12)]; c.text('EMPTY', 960, 760, 150, at(28, 'empty') - .1, None)
sfx(at(28, 'empty'), 'low', 1.1)
@scene(29, 30, 'cut')
def f29(c, t): c.move(U(t, T(29), T(30)), (560, 620, 1.35), (520, 600, 1.6)); room(c, 213, tint=NT); c.tint = NC; bedL(c, 4); c.fade(.6 * U(t, T(30) - .7, T(30)))
@scene(30, 31, 'cut')
def f30(c, t):
    a, b = at(30, 'and') - .1, at(30, 'two') - .1; X, Y = cell(214)
    if t < a: c.move(U(t, T(30), a), (560, 600, 1.4), (480, 540, 1.8)); room(c, 214, tint=(1.05, .98, .9)); c.tint = WARM; bedL(c, 5 if t > T(30) + .6 else 0)
    else: c.move(U(t, a, b + .5), (900, 480, 1.4), (X, Y, 4.6)); room(c, 214); c.glow(X, Y, 80, (255, 60, 70), .6 + .25 * math.sin(t * 7)); c.text('WHO?!', 960, 780, 170, at(30, 'red') - .15, None, col=YEL)
sfx(at(30, 'and'), 'riser', .5); sfx(at(30, 'two'), 'boom', 1.)
@scene(31, 32, 'cut')
def f31(c, t):
    a, b = at(31, 'then') - .1, at(31, 'you') - .1; X, Y = cell(215.5) if False else cell(215); n = 215 if t < a else 216
    if t < b: c.move(U(t, T(31), b), (X, Y, 3.0), (X + 20, Y, 4.4)); room(c, n, tint=(.85, .84, 1)); x2, y2 = cell(n); c.glow(x2, y2, 70, (255, 60, 70), .7)
    else: c.move(U(t, b, T(32)), (560, 600, 1.4), (500, 560, 1.7)); room(c, 216, tint=(.78, .74, .82), blur=3); c.tint = (.96, .9, .94); bedL(c, 1); c.text('THE FEVER?', 1400, 280, 130, b + .2, None, col=YEL)
sfx(at(31, 'two'), 'scribble', 1.2); sfx(at(31, 'then'), 'scribble', 1.2)
@scene(32, 33, 'whip')
def f32(c, t):
    a = at(32, 'you', 1) - .1; b = at(32, 'just') - .1
    if t < a: c.move(U(t, T(32), a), (620, 640, 1.25), (640, 600, 1.45)); room(c, 217, tint=(.36, .4, .7)); c.tint = (.62, .66, .92); bedL(c, 5); c.text('*thump*', 1450, 420, 70, at(32, 'hear') - .1, None, anim='fade'); c.text('*thump*', 1550, 560, 60, at(32, 'hall') - .1, None, anim='fade')
    else: c.move(U(t, a, T(33)), (560, 560, 1.2), (760, 620, 1.7)); c.bg('hall24'); c.glow(500, 620, 560, (255, 220, 150), .25)
sfx(at(32, 'hear'), 'thud', .6); sfx(at(32, 'hall'), 'thud', .6); sfx(at(32, 'you', 1), 'creak', 1.)
def hall(c, **k): c.bg('hall24', **k); c.tint = (.86, .8, .86); c.glow(900, 760, 620, (255, 215, 150), .28)
@scene(33, 34, 'cut')
def f33(c, t):
    a, b, d, e = at(33, 'on', 1) - .1, at(33, 'she', 1) - .1, at(33, 'she', 2) - .1, at(33, 'she', 3) - .1; hall(c); c.move(U(t, T(33), T(34)), (1000, 760, 1.35), (1000, 780, 1.85)); hall(c)
    c.spr('s24b', 0, 1010, G - 40, 760, flip=True, **c.breathe(.03, 6)) if d < t < e else push(c, 's24knee', 1000, G - 40, 330, b if t > b else T(33), 2.2 if t < b else 1.9, KN)
    c.text('ON HER KNEES', 1450, 220, 90, a, b, col=YEL)
sfx(at(33, 'she', 1) + .8, 'step', .8); sfx(at(33, 'she', 2), 'thud', .7); sfx(at(33, 'she', 3) + .8, 'step', .8)
@scene(34, 35, 'cut')
def f34(c, t): hall(c); c.move(U(t, T(34), T(35)), (1000, 700, 1.5), (1000, 660, 1.8)); hall(c); c.act('s24b', [(T(34), 1), (at(34, 'she') - .1, 5)], 1000, G - 40, 620); c.text('2:00 AM', 440, 260, 150, at(34, 'two') - .1, None, col=YEL); c.text('SINCE SCHOOL', 440, 400, 88, at(34, 'started') - .1, None)
sfx(at(34, 'two'), 'clock', .8)
@scene(35, 36, 'cut')
def f35(c, t): q = at(35, 'a', 1) if False else T(35) + (E_(35) - T(35)) * .52; hall(c); c.move(U(t, T(35), T(36)), (1040, 780, 1.8), (1080, 760, 2.3)); hall(c); push(c, 's24knee', 1000, G - 40, 330, T(35), (E_(35) - T(35)) / 2, KN); sweat(c, 1190, 720, 60); c.text('198' if t < q else '199', 470, 300, 260, T(35) + .1 if t < q else q, None, col=GRN, anim='slam')
sfx(T(35) + .1, 'knock', 1.); sfx(T(35) + (E_(35) - T(35)) * .52, 'knock', 1.)
@scene(36, 37, 'cut')
def f36(c, t): q = at(36, 'and') - .1; q2 = at(36, 'from') - .1; c.move(U(t, T(36), T(37)), (960, 620, 1.2), (960, 660, 1.75)); room(c, 217, tint=(.4, .44, .74), blur=2); c.tint = (.68, .71, .95); c.act('p24act', [(T(36), 4), (q, 5)], 960, G, 760 if t < q else 800); c.text('"FEVER"', 1450, 330, 110, q2, None, col=YEL)
sfx(T(36) + .3, 'creak', .5); sfx(at(36, 'and'), 'low', .7)
# ================= BACK =================
card(T(37), 'DAY 219', 'BACK', 1.5)
@scene(37, 38, 'whip')
def g37(c, t):
    a, b = at(37, 'you', 1) - .1, at(37, 'you', 2) - .1
    if t < a: c.move(U(t, T(37), a), (700, 600, 1.15), (640, 560, 1.4)); room(c, 218, tint=(1, .95, .9)); c.spr('p24bed', 7, 560, G + 10, 760)
    else: c.move(U(t, a, T(38)), (960, 640, 1.1), (960, 740, 1.45)); c.bg('hall24', tint=(1.7, 1.55, 1.5)); c.tint = WARM; push(c, 's24knee', 1300, G - 60, 270, a, 1.5, KN); (c.spr('p24act', 4 if t < a + .01 else 6, 560, G, 780) if t < b else push(c, 'p24push', 700, G + 20, 440, b, 1.5))
pfx(at(37, 'you', 2), T(38), 1.5, .6); sfx(at(37, 'just'), 'step', .8)
@scene(38, 39, 'cut')
def g38(c, t):
    a, b = at(38, 'she') - .1, at(38, 'and') - .1; c.move(U(t, T(38), T(39)), (960, 660, 1.1), (960, 700, 1.3)); room(c, int(lerp(219, 230, U(t, T(38), T(39))))); c.tint = WARM; push(c, 's24knee', 1370, G - 50, 280, T(38), 1.4, KN); push(c, 'p24push', 640, G + 10, 450, T(38), .8)
    x0, x1, xm, y = 360, 1560, 1130, 230
    k = out3(U(t, T(38) + .1, T(38) + .6)); cv2.rectangle(c.cv, (x0, y - 46), (int(lerp(x0, xm, k)), y + 46), (90, 235, 100), -1); (cv2.rectangle(c.cv, (xm, y - 46), (int(lerp(xm, x1, out3(U(t, a, a + .5)))), y + 46), (180, 110, 255), -1) if t > a else None); c.text('BIG HALF', 745, y, 66, T(38) + .3, None); c.text('SMALL HALF', 1345, y, 56, a + .2, None); c.text('SHHH.', 960, 370, 100, b, None, col=YEL)
sfx(T(38) + .2, 'pop', .8); sfx(at(38, 'she'), 'pop', .8); pfx(T(38), T(39), .8)
@scene(39, 40, 'cut')
def g39(c, t): q = at(39, "isn't") - .2; c.move(U(t, T(39), T(40)), (960, 560, 1.15), (960, 520, 1.35)); room(c, 232, blur=2); c.tint = WARM; c.spr('p24act', 6, 660, G, 640); c.act('s24b', [(T(39), 3), (q, 6)], 1220, G, 620, flip=True); c.text('A BET', 960, 230, 170, T(39) + .2, None, col=YEL); cv2.line(c.cv, (660, 240), (660 + int(600 * out3(U(t, q, q + .3))), 220), (64, 52, 255), 20, cv2.LINE_AA) if t > q else None
sfx(at(39, "isn't") - .15, 'whoosh', .9); sfx(at(39, 'bet'), 'reveal', .7)
card(T(40), 'DAY 300', 'FAMILY SPORT', 1.6)
@scene(40, 41, 'whip')
def g40(c, t):
    a, b, d = at(40, 'your') - .1, at(40, 'your', 1) - .1, at(40, 'and') - .1; c.move(U(t, T(40), T(41)), (960, 640, 1.05), (960, 680, 1.25)); room(c, 300); c.tint = WARM; u = lambda t0: (6, 7, 8, 7, 6, 9)[int(((t - t0) / .9 % 1) * 6)]; c.spr('fam24', u(T(40)), 560, G - 60, 380, sh_w=720)
    if t < d: c.spr('fam24', (0, 1, 2, 4, 2, 1)[int(((t - T(40)) / 1.5 % 1) * 6)], 1260, G + 20, 400, sh_w=760)
    else: pic(c, 'props24', 6, 1650, G - 20, 400); c.spr('fam24', 5, 1240, G + 20, 400, sh_w=760, **c.breathe(.04, 8))
    c.text('MOM: 5', 500, 230, 110, a, None, col=GRN); c.text('DAD: 3', 1350, 230, 110, b, None, col=YEL); c.text('+ CHAIR', 1350, 360, 90, d, None)
words_sfx(40, ['mom', 'dad']); sfx(at(40, 'and'), 'thud', 1.)
# ================= DAY 365 =================
card(T(41), 'DAY 365', '365 TO GO', 1.7)
YX, YY, YS = 694, 300, .355
def yard(c, n, tint=None, hide=0, **k): c.bg('yard24', tint=tint, **k); nums(c, n, YS, YX, YY, hide)
def fans(c, t, hop=1.): [c.spr('people22', n, x, G - 90 - hop * 26 * abs(math.sin(t * 7 + x)), h) for n, x, h in ((0, 250, 620), (7, 430, 600), (1, 1500, 580), (4, 1660, 580), (5, 1810, 600), (2, 130, 430), (3, 1390, 410))]
DAYL = (1.55, 1.45, 1.25)
@scene(41, 42, 'whip')
def k41(c, t):
    q = at(41, "there's") - .1; X, Y = YX + (14 + .5) * CW * YS, YY + (14 + .5) * CH * YS
    if t < q: c.move(U(t, T(41), q), (960, 560, 1.0), (960, 560, 1.12)); yard(c, 364, DAYL); c.tint = WARM; fans(c, t)
    else: c.move(U(t, q, T(42)), (930, 480, 2.0), (X, Y, 5.5)); yard(c, 364, DAYL); x, y = c.P(X, Y); cv2.ellipse(c.cv, (int(x), int(y)), (int(11 * c.z), int(8 * c.z)), 0, 0, 360, (40, 214, 255), 6, cv2.LINE_AA); c.text('1 SPACE LEFT', 960, 180, 130, at(41, 'small') - .2, None, col=YEL)
sfx(at(41, 'street'), 'crowd:2', 1.); sfx(at(41, 'small'), 'reveal', .7)
def cnt(c, n, t0, col=GRN): c.text(str(n), 960, 200, 250, t0, None, col=col)
@scene(42, 43, 'cut')
def k42(c, t): a = at(42, 'sets') - .1; b = at(42, 'by') - .1; n = int(25 * int(1 + 7 * U(t, a, at(42, 'two')))) if t > a else 1; c.move(U(t, T(42), T(43)), (960, 660, 1.1), (960, 680, 1.25)); yard(c, 364, (1.35, 1.1, .95) if t < b else DAYL); c.tint = WARM; fans(c, t, .3); push(c, 'p24push', 960, G + 10, 440, T(42), .5); c.text(str(n), 960, 190, 220, None, None, col=GRN)
pfx(T(42), T(43), .5); every(at(42, 'sets'), at(42, 'two'), .3, 'knock', .6)
@scene(43, 44, 'cut')
def k43(c, t): b = at(43, 'three', 1) - .1; d = at(43, 'you') - .1; c.tremble(3 if t < d else 5); c.move(U(t, T(43), T(44)), (960, 680, 1.25), (1040, 720, 1.7)); yard(c, 364, (1.2, 1.1, 1.05)); c.tint = WARM; fans(c, t, .3); push(c, 'p24push', 960 + 3 * math.sin(t * 60), G + 10, 440, T(43), 1.); sweat(c, 1280, 680, 120, 7); cnt(c, 300 if t < b else 350, T(43) + .05 if t < b else b, YEL); (c.glow(1235, G - 20, 130, (255, 60, 50), .7 + .2 * math.sin(t * 9)) if t > d else None)
pfx(T(43), T(44), 1., .7); sfx(T(43) + .05, 'slam', .8); sfx(at(43, 'three', 1), 'slam', .9)
@scene(44, 45, 'cut')
def k44(c, t): b = at(44, 'three', 1) - .1; c.tremble(6); c.move(U(t, T(44), T(45)), (1050, 720, 1.6), (1090, 720, 1.95)); yard(c, 364, (1.0, .95, 1.0)); fans(c, t, 0); push(c, 'p24push', 960 + 4 * math.sin(t * 60), G + 10, 440, T(44), (T(45) - T(44)) / 2); sweat(c, 1280, 680, 120, 7); cnt(c, 363 if t < b else 364, T(44) + .1 if t < b else b, YEL)
sfx(T(44) + .1, 'knock', 1.3); sfx(at(44, 'three', 1), 'knock', 1.4); every(T(44), T(45), .55, 'heart', 1.1)
@scene(45, 46, 'cut')
def k45(c, t): a, b = at(45, 'you') - .1, at(45, 'the') - .1; c.move(U(t, T(45), T(46)), (900, 660, 1.2), (960, 620, 1.5)); yard(c, 364, (1.1, 1.05, 1.05)); c.tint = WARM; fans(c, t, 0); c.act('p24act', [(T(45), 1), (b, 6)], 720, G + 10, 720); c.act('s24b', [(T(45), 7 if False else 3), (b, 5)], 1240, G, 560) if False else c.act('s24act', [(T(45), 0), (b, 5)], 1240, G, 580); say(c, 'THE LAST ONE\nIS YOURS.', 960, 190, b, None, size=84)
sfx(at(45, 'the'), 'pop', .9)
@scene(46, 47, 'cut')
def k46(c, t): a, b = at(46, 'no') - .1, at(46, 'everybody') - .1; c.move(U(t, T(46), T(47)), (960, 680, 1.25), (1000, 740, 1.75)); yard(c, 364, (.95, .92, 1.0)); c.tint = WARM; fans(c, t, 0); c.spr('p24act', 6, 420, G - 20, 640); c.act('s24act', [(T(46), 2)], 1000, G, 580) if t < a - .6 else c.spr('s24real', 0, 1000, G + 10, 340, sh_w=560); c.text('NO KNEES', 480, 220, 130, a, None, col=YEL); (every if False else None)
every(at(46, 'everybody') - .1, T(47), .6, 'heart', 1.2)
_ok = at(47, 'one') - .1
@scene(47, 48, 'cut')
def k47(c, t):
    u = U(t, T(47) - .1, _ok + .5); c.tremble(4 if u < 1 else 0); c.shake(_ok + .5, 20, .5); c.move(U(t, T(47), T(48)), (1000, 760, 1.7), (960, 640, 1.05)); yard(c, 364, DAYL if u >= 1 else (.95, .92, 1.0)); c.tint = WARM; fans(c, t, 1. if u >= 1 else 0); c.spr('p24act', 6 if u < 1 else 7, 400, G - 20 - (60 * abs(math.sin(t * 6)) if u >= 1 else 0), 660)
    c.spr('s24real', (0, 1, 2, 3, 4, 5, 7, 3, 1, 6)[min(9, int(u * 10))], 1000 + (3 * math.sin(t * 60) if u < 1 else 0), G + 10, 340, sh_w=560) if t < _ok + .9 else c.spr('s24act', 7, 1000, G - 70 * abs(math.sin(t * 7)), 600)
    c.text('365!', 960, 200, 260, _ok + .5, None, col=GRN, anim='slam'); confetti(c, _ok + .3, 150); c.text('CREEEAK', 1450, 420, 80, at(47, 'loudest') - .1, None, col=YEL, rot=5 * math.sin(t * 15))
sfx(T(47), 'creak', 1.2); sfx(_ok + .5, 'boom', 1.1); sfx(_ok + .5, 'crowd:3.5', 1.2); sfx(at(47, 'door') - .1, 'creak', 1.3); sfx(_ok + 1, 'firework', .8)
@scene(48, 49, 'cut')
def k48(c, t):
    a, b = at(48, 'and') - .1, at(48, 'we') - .15; X, Y = YX + (14 + .5) * CW * YS, YY + (14 + .5) * CH * YS
    if t < b: c.move(U(t, T(48), b), (960, 560, 1.2), (930, 480, 1.9)); yard(c, 364, DAYL); c.tint = WARM; c.spr('s24act', 1, 980, 960, 560)
    else: c.move(U(t, b, T(49)), (X, Y, 6.), (930, 480, 2.0)); yard(c, 364, DAYL); c.text('we', X, Y, 26, b, None, col=(205, 30, 45), stroke=0, f=F_HAND, world=True); c.glow(X, Y, 40, (255, 220, 120), .5)
    if t > b + .6: c.text('WE', 960, 250, 300, b + .6, None, col=(255, 70, 90), f=F_HAND)
sfx(at(48, 'we') - .1, 'scribble', 1.4); sfx(at(48, 'we') + .4, 'magic', 1.)
# ================= HONEST =================
@scene(49, 50, 'whip')
def z49(c, t):
    a, b, d = at(49, "don't") - .1, at(49, 'bodies') - .1, at(49, 'this') - .1; c.move(U(t, T(49), T(50)), (960, 560, 1.1), (960, 520, 1.3)); room(c, 365, blur=2); c.tint = WARM; c.act('p24act', [(T(49), 3), (a, 1), (b, 0), (d, 6)], 760, G, 800); [c.text(s, 1400, 270, z, q, e, col=col) for s, z, q, e, col in (('HONEST\nPART', 140, at(49, 'honest') - .05, a, YEL), ('+1 FOREVER?\nNO.', 110, a, b, WHT), ('REST DAYS', 120, b, d, GRN), ('A STORY,\nNOT A PLAN', 110, d, None, YEL))]
sfx(at(49, 'honest'), 'pop', .9); words_sfx(49, ["don't", 'bodies', 'this'])
@scene(50, 51, 'cut')
def z50(c, t):
    a, b, d = at(50, 'in') - .1, at(50, 'men') - .3, at(50, 'far') - .1; c.cam(960, 540, 1); room(c, 0, blur=20, dark=.5)
    if t < a: room(c, 365, blur=3); c.tint = WARM; push(c, 'p24push', 960, G, 460, T(50), .7); c.text('A GREAT TEST', 960, 190, 130, at(50, 'great') - .1, None, col=GRN)
    else:
        c.text('1,100 FIREFIGHTERS', 960, 150, 110, a, b, col=YEL); c.text('HEART PROBLEMS, 10 YEARS', 960, 140, 84, b, None)
        if t > b: k = ease(U(t, d, d + .8)); cv2.rectangle(c.cv, (500, 850 - 500), (800, 850), (64, 52, 235), -1); cv2.rectangle(c.cv, (1120, int(850 - lerp(500, 40, k))), (1420, 850), (90, 235, 100), -1); c.text('UNDER 10', 650, 905, 62); c.text('OVER 40', 1270, 905, 62); c.text('FAR FEWER', 1270, 640, 110, d + .4, None, col=GRN)
pfx(T(50), at(50, 'in'), .7); sfx(at(50, 'eleven'), 'pop', .8); sfx(at(50, 'far') + .3, 'slam', .8)
@scene(51, 52, 'cut')
def z51(c, t): q = at(51, 'it') - .1; c.move(U(t, T(51), T(52)), (960, 560, 1.15), (960, 520, 1.35)); room(c, 365, blur=3); c.tint = WARM; c.act('p24act', [(T(51), 1), (q, 3)], 800, G, 810); c.text('MAGIC?', 1420, 270, 140, T(51) + .2, q); c.text('BEING FIT\nSHOWS', 1420, 290, 120, q, None, col=GRN)
sfx(at(51, 'it'), 'pop', .9)
@scene(52, 53, 'cut')
def z52(c, t):
    L_ = (('three', '3 DAYS A WEEK'), ('five', '5 SETS'), ('stop', 'STOP 2 EARLY'), ('when', 'EASY? +1 PER SET')); c.cam(960, 680, 1.1); room(c, 365, dark=.25); c.tint = WARM; push(c, 'p24push', 560, G, 400, T(52), .9)
    [c.text(s, 1370, 190 + i * 145, 92, at(52, w) - .1, None, col=(YEL, WHT, YEL, GRN)[i]) for i, (w, s) in enumerate(L_)]
words_sfx(52, ['three', 'five', 'stop', 'when']); pfx(T(52), T(53), .9, .3)
@scene(53, 54, 'cut')
def z53(c, t):
    a, b, d = at(53, 'start') - .1, at(53, 'then') - .1, at(53, 'then', 1) - .1; e = at(53, "nobody's") - .1; c.move(U(t, T(53), T(54)), (960, 640, 1.05), (960, 640, 1.2)); room(c, 365 if t > e else 0); c.tint = WARM; i = 0 if t < b else 1 if t < d else 2; u = rep(t, a, .9)
    if i == 0: cv2.rectangle(c.cv, tuple(map(int, c.P(1290, 0))), tuple(map(int, c.P(1360, G))), (150, 150, 158), -1); c.spr('p24push', (0, 1, 2)[int(u * 2.9)], 1010, G - 90, 430, rot=-56, shadow=False)
    elif i == 1: x0, y0 = c.P(1050, 690); x1, y1 = c.P(1500, 730); cv2.rectangle(c.cv, (int(x0), int(y0)), (int(x1), int(y1)), (60, 90, 140), -1); [cv2.rectangle(c.cv, tuple(map(int, c.P(x, 730))), tuple(map(int, c.P(x + 34, G))), (45, 70, 112), -1) for x in (1080, 1440)]; c.spr('p24push', (0, 1, 2)[int(u * 2.9)], 860, 740, 440, rot=-20, shadow=False)
    else: push(c, 'p24push', 960, G, 460, d, .9)
    c.text(('1. WALL', '2. TABLE', '3. FLOOR')[i], 480, 220, 130, (a, b, d)[i], None, col=(YEL, YEL, GRN)[i]); c.spr('s24act', 0, 1560, G, 520) if t > e else None
words_sfx(53, ['start', 'then']); sfx(at(53, 'then', 1), 'pop', .9)
@scene(54, 55, 'cut')
def z54(c, t): c.move(U(t, T(54), T(55)), (960, 560, 1.05), (960, 560, 1.15)); c.bg('play24'); c.tint = NOON; [cv2.line(c.cv, tuple(map(int, c.P(x, 230))), tuple(map(int, c.P(x, G - 20))), (120, 118, 116), int(24 * c.z), cv2.LINE_AA) for x in (600, 1320)]; cv2.line(c.cv, tuple(map(int, c.P(590, 236))), tuple(map(int, c.P(1330, 236))), (190, 188, 184), int(18 * c.z), cv2.LINE_AA); u = ((t - T(54)) / 1.3) % 1; bar(c, (0, 1, 2, 3, 4, 5, 6, 1)[int(u * 8)], 960, 236, 860); c.text('+ PULL', 340, 300, 140, at(54, 'pull') - .1, None, col=GRN)
sfx(at(54, 'pull'), 'pop', .9)
@scene(55, 56, 'whip')
def z55(c, t):
    a, b = at(55, 'be') - .1, at(55, 'my') - .1; c.move(U(t, T(55), DUR), (960, 600, 1.05), (960, 580, 1.14)); room(c, 365); c.tint = WARM; c.act('p24act', [(T(55), 6), (b, 1), (E_(55) + .4, 3), (E_(55) + 1.8, 7)], 420, G, 760); c.act('s24act', [(T(55), 0), (a, 3), (b, 6), (E_(55) + .3, 7), (E_(55) + 1.3, 0)], 860, G, 600); c.text('HOW MANY\nCAN YOU DO?', 1420, 240, 100, at(55, 'how') - .1, b, col=YEL); c.text("SHE'S READING", 1420, 170, 80, b, None, box=(215, 80, 130)); c.text('SUBSCRIBE', 1420, 400, 116, b + .7, None, box=(225, 30, 40))
sfx(at(55, 'how'), 'pop', .9); sfx(at(55, 'my'), 'scribble', .9); sfx(at(55, 'my') + .6, 'pop', 1.)
MUSIC = [(0, T(3), 128, 'maj', 'up'), (T(3), T(5), 96, 'am', 'mystery'), (T(5), T(9), 118, 'maj', 'warm'), (T(9), T(14), 126, 'maj', 'warm'), (T(14), T(18), 130, 'maj', 'up'), (T(18), T(23), 118, 'maj', 'warm'), (T(23), T(26), 130, 'maj', 'up'), (T(26), T(30), 80, 'am', 'sad'), (T(30), T(33), 100, 'am', 'mystery'), (T(33), T(37), 74, 'maj', 'love'),
         (T(37), T(41), 118, 'maj', 'warm'), (T(41), T(43), 132, 'maj', 'up'), (T(43), T(45), 138, 'am', 'build'), (T(45), T(46), 76, 'maj', 'love'), (_ok + .5, T(48) + 1, 124, 'maj', 'epic'), (T(48) + 1, T(49), 82, 'maj', 'love'), (T(49), DUR - 2.4, 122, 'maj', 'up')]
if __name__ == '__main__': main()
