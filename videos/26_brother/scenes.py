# NeonFit 26 - What If You Had to Carry Your Little Brother to School Every Day for 10 Years?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(c26solo='mid', c26rest1='mid', l26class='mid', t26teach='feet', h26carry='torso', l26act='mid', l26crawl2='heel', h26act='mid', c26fall='mid', c26rest='mid', c26act='mid', w26race='mid', props26='mid', mom21='feet', people22='feet', bags='mid')
K.REFH.update(c26solo=800, c26a=760, c26b=822, c26c=840, c26act=800, c26fall=764, c26rest=503, l26act=750, l26crawl2=420, h26act=840, w26race=655, mom21=840, people22=850, props26=560)
GP = 962                       # the dirt path of sidepath26
STORM = (.62, .68, .95); NC = (.72, .76, .98); AMB = (1.0, .86, .7)
CR = (4, 1, 2, 5, 6, 8, 9, 3, 7, 11)
A1, A2, A3 = 'c26a', 'c26b', 'c26c'
def carry(c, n, x, y, h, **k): c.walk(n, x, y, h, sh_w=h * .55, **k)
def stp(t0, t1, cy, g=.45, name='step'): every(t0 + cy / 4, t1, cy / 2, name, g)
def path(c, bg='sidepath26', tint=None, **k): c.bg(bg, tint=tint, **k)
def storm(c, n=170, dark=0., bg='storm26', bolts=()):
    c.bg(bg, dark=dark); c.tint = STORM
def wx(c, bolts=(), n=170): rain(c, n); [lightning(c, b) for b in bolts]
# ---------- YEAR / LEO ----------
YK = [(T(12), 1, 40), (T(17), 3, 55), (T(18), 3, 57), (T(19), 4, 64), (T(21), 5, 75), (T(26), 8, 100), (T(29), 8, 102), (T(30), 10, 130), (T(31), 10, 130)]
HON = [(T(12) + 1.9, T(16)), (T(17) + 1.8, T(20)), (T(26) + 1.9, at(26, 'big') - .1), (T(29), T(30)), (T(30) + 1.8, T(31))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    y, w = [(y, w) for q, y, w in YK if t >= q][-1]; x = 1920 - 540; box(c, x, 36, 500, 150); label(c, f'YEAR {y}', x + 255, 84, 62, YEL); label(c, f'LEO {w} LB', x + 255, 146, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1, None, walk=(1.05, 260))
def h0(c, t): c.cam(960, 560, lerp(1.0, 1.12, U(t, 0, T(1)))); path(c); c.tint = WARM; carry(c, A1, 960, GP, 700); q = at(0, 'every') - .1; c.text('CARRY HIM TO SCHOOL', 960, 150, 116, at(0, 'carry') - .05, q, col=YEL, anim='slam'); c.text('EVERY DAY', 960, 150, 130, q, at(0, 'for') - .05); c.text('10\nYEARS', 1450, 330, 170, at(0, 'for') - .05, None, col=YEL, anim='slam')
stp(0, T(1), 1.05); sfx(at(0, 'carry'), 'slam', .8); sfx(at(0, 'every'), 'pop', .7); sfx(at(0, 'for'), 'slam', 1.)
@scene(1, 2, 'cut')
def h1(c, t): a, b = at(1, 'over') - .1, at(1, 'on') - .1; c.move(U(t, T(1), T(2)), (960, 540, 1.0), (1180, 420, 1.3)); c.bg('hill26'); c.tint = WARM; c.text('3 MILES', 480, 200, 140, T(1) + .1, None, col=YEL, anim='slam'); c.text('OVER THE HILL', 480, 340, 92, a, None); c.spr('c26solo', 3, 960, G, 520) if t > b else None
sfx(T(1) + .1, 'slam', .8); sfx(at(1, 'over'), 'pop', .7); sfx(at(1, 'on'), 'thud', .9)
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, 'in') - .1; c.cyc = 1.05
    def L(c): c.cam(960, 560, 1); c.pan = 260 * (t - T(3)); c.bg('sidepath26'); c.tint = WARM; carry(c, A1, 520, GP, 560)
    def R(c): c.cam(960, 560, 1); c.pan = 260 * (t - T(3)) + 900; c.bg('sidehill' if False else 'sidepath26', tint=(1.05, .9, .85)); c.tint = SUNSET; carry(c, A3, 1400, GP, 720)
    split(c, L, R, lerp(2100, 960, out3(U(t, q, q + .35)))); c.text('40 LB', 470, 190, 170, at(2, 'forty') - .1, None, col=GRN, anim='slam'); c.text('130 LB', 1430, 130, 180, at(2, 'hundred') - .15, None, col=YEL, anim='slam')
stp(T(2), T(3), 1.05); sfx(at(2, 'forty'), 'slam', .8); sfx(at(2, 'in'), 'whoosh', .8); sfx(at(2, 'hundred'), 'boom', .9)
_lb = at(3, 'your') - .1
@scene(3, 4, 'cut')
def h3(c, t): storm(c); c.move(U(t, T(3), T(4)), (960, 600, 1.1), (960, 680, 1.4)); storm(c); c.act('c26fall', [(T(3), 0), (_lb - .35, 1), (_lb, 2), (at(3, 'breaks'), 3)], 960, G, 640); c.shake(at(3, 'breaks'), 22, .4); wx(c, (T(3) + .3, _lb))
sfx(T(3), 'rain:14', 1.); sfx(T(3) + .3, 'thunder', .8); sfx(at(3, 'breaks'), 'snap', 1.5); sfx(at(3, 'breaks') + .05, 'thud', 1.2)
@scene(4, 5, 'cut')
def h4(c, t): storm(c); c.move(U(t, T(4), T(5)), (1040, 760, 1.5), (1090, 740, 1.9)); storm(c); c.spr('c26fall', 4, 960, G, 640, **c.breathe()); wx(c)
sfx(T(4), 'low', 1.1)
# ================= LEO =================
@scene(5, 6, 'whip')
def a5(c, t): q = at(5, 'his') - .1; c.move(U(t, T(5), T(6)), (760, 640, 1.2), (900, 700, 1.55)); c.bg('porch26'); c.tint = WARM; c.spr('c26act', 0, 860, G - 20, 640); c.text('LEO, 6', 1400, 210, 130, at(5, 'leo') - .05, q, col=YEL); c.text('WEAK LEGS\nSINCE BIRTH', 1380, 230, 92, at(5, 'weak') - .1, None)
sfx(at(5, 'leo'), 'pop', .9)
@scene(6, 7, 'cut')
def a6(c, t):
    q = [at(6, 'no') - .1, at(6, 'no', 1) - .1, at(6, 'only') - .15]; c.move(U(t, T(6), T(7)), (960, 540, 1.0), (1200, 420, 1.35)); c.bg('hill26'); c.tint = WARM; c.glow(740 if False else 1090, 300, 200, (255, 230, 150), .35 * U(t, T(6), T(6) + .5) * (t < q[0]))
    c.text('SCHOOL', 1130, 180, 74, T(6) + .3, q[0], col=YEL, world=True); c.text('NO BUS', 480, 200, 130, q[0], q[2], col=WHT, box=(200, 30, 45)); c.text('NO ROAD', 480, 390, 130, q[1], q[2], box=(200, 30, 45)); c.text('A PATH.', 480, 260, 170, q[2], None, col=YEL, anim='slam')
sfx(at(6, 'no') - .05, 'thud', .8); sfx(at(6, 'no', 1) - .05, 'thud', .8); sfx(at(6, 'path'), 'reveal', .7)
@scene(7, 8, 'cut')
def a7(c, t): c.move(U(t, T(7), T(8)), (960, 560, 1.1), (960, 520, 1.3)); c.bg('class26'); c.tint = WARM; c.act('t26teach', [(T(7), 0), (at(7, 'maybe') - .1, 1), (at(7, 'home'), 2)], 760, G, 780); c.text('"STUDY\nAT HOME?"', 1400, 260, 100, at(7, 'maybe') - .1, None)
sfx(at(7, 'maybe'), 'low', .8)
@scene(8, 9, 'cut')
def a8(c, t): q = at(8, 'you', 1) - .1; q2 = at(8, 'he') - .1; c.move(U(t, T(8), T(9)), (840, 600, 1.2), (980, 740, 1.75)); c.bg('porch26'); c.tint = WARM; c.spr('c26act', 0, 860, G - 20, 660); c.text("YOU'RE 10", 1400, 230, 120, T(8) + .1, q, col=YEL); c.glow(1120, 800, 170, (90, 170, 255), .5 + .2 * math.sin(t * 7)) if t > q2 + .4 else None
sfx(T(8) + .1, 'pop', .7); sfx(at(8, 'backpack'), 'reveal', .8)
@scene(9, 10, 'cut')
def a9(c, t): a, b = at(9, 'crouch') - .1, at(9, 'get') + .25; c.move(U(t, T(9), T(10)), (880, 640, 1.2), (880, 680, 1.45)); c.bg('porch26'); c.tint = WARM; c.act('c26act', [(T(9), 0), (a, 1), (b, 2)], 860, G - 20, 680); say(c, 'GET ON.', 1300, 260, at(9, 'get') - .05, None, size=100)
sfx(at(9, 'crouch'), 'step', .9); sfx(at(9, 'get') + .3, 'thud', .8)
@scene(10, 11, 'cut', walk=(1.05, 260))
def a10(c, t):
    a, b, d = at(10, 'plus') - .1, at(10, 'plus', 1) - .1, at(10, "you're") - .1; c.cam(960, 600, lerp(1.05, 1.2, U(t, T(10), T(11)))); path(c); c.tint = WARM; (carry(c, A1, 900, GP, 720) if t < d else (setattr(c, 'pan', c.pan), c.spr('c26solo', 4, 940, GP, 720)))
    [c.text(s, 1500, 200 + i * 125, 84, q, d, col=col) for i, (s, q, col) in enumerate((('40 LB BROTHER', T(10) + .2, YEL), ('+ LUNCH', a, WHT), ('+ OPINIONS', b, GRN)))]; say(c, "WRONG WAY!", 1420, 230, d, None, col=(200, 140, 20), size=90)
stp(T(10), at(10, "you're"), 1.05); words_sfx(10, ['forty', 'plus', "you're"]); sfx(at(10, 'plus', 1), 'pop', .8)
@scene(11, 12, 'cut')
def a11(c, t):
    a, b, d = at(11, "you're") - .1, at(11, 'leo') - .1, at(11, 'and') - .1
    if t < b: c.move(U(t, T(11), b), (960, 640, 1.15), (960, 700, 1.35)); path(c); c.tint = WARM; c.act('c26rest1', [(T(11), 0), (a, 6)], 960, GP + 10, 520); c.text(f'STOPS: {int(lerp(1, 11, U(t, at(11, "stop") - .1, at(11, "times"))))}', 480, 210, 120, T(11) + .15, None, col=YEL); c.text('LATE', 1450, 220, 130, a, b, box=(200, 30, 45))
    elif t < d: c.move(U(t, b, d), (1000, 600, 1.15), (1080, 640, 1.45)); c.bg('class26'); c.tint = WARM; f = 9 if int((t - b) * 2.2) % 2 == 0 else 5; s = sheet('c26rest').fr[9]; c.act('l26class', loop(b, d, [0, 2, 1, 2], .42), 1000, G, 640); c.text('EVERY LESSON', 480, 200, 90, at(11, 'every') - .1, None, col=GRN)
    else: c.move(U(t, d, T(12)), (860, 640, 1.2), (860, 560, 1.4)); c.bg('porch26', tint=SUNSET); c.tint = SUNSET; c.spr('c26act', 7, 860, G - 20, 640, **c.breathe(.015, 4)); c.text('TOMORROW\nAGAIN', 1400, 240, 110, at(11, 'tomorrow') - .1, None, col=YEL)
every(at(11, 'stop'), at(11, 'times'), .1, 'click', .5); sfx(at(11, "you're"), 'alarm', .4); sfx(at(11, 'leo'), 'whoosh', .5); sfx(at(11, 'every') - .1, 'bell', .4); sfx(at(11, 'tomorrow'), 'reveal', .7)
# ================= YEAR 1 =================
card(T(12), 'YEAR 1', '40 POUNDS', 1.7)
@scene(12, 13, 'whip', walk=(1.0, 280))
def b12(c, t):
    a = at(12, 'your', 1) - .1; b = at(12, 'like') - .1; c.cam(960, 600 if t < a else 560, lerp(1.05, 1.3, U(t, T(12), T(13)))); path(c); c.tint = WARM; carry(c, A1, 960, GP, 740)
    if T(12) + 1.2 < t < a: c.glow(960, 840, 190, (255, 80, 40), .55 + .2 * math.sin(t * 9))
    if t > a: c.glow(985, 440, 120, (255, 60, 50), .65 + .2 * math.sin(t * 9))
    c.text('LEGS: FIRE', 430, 230, 100, at(12, 'burn') - .3, a, col=YEL); c.text('SCARED CAT\nGRIP', 430, 250, 96, b, None, col=YEL)
stp(T(12), T(13), 1.); sfx(at(12, 'burn'), 'pop', .8); sfx(at(12, 'cat'), 'pop', .9)
@scene(13, 14, 'cut', walk=(1.0, 280))
def b13(c, t):
    c.cam(960, 600, 1.08); path(c); c.tint = WARM; carry(c, A1, 620, GP, 740)
    for i, (w, s, n) in enumerate((('shoulders', '1. HOLD SHOULDERS', 0), ('whole', '2. WHOLE FOOT', 0), ('breathe', '3. BREATHE', 0))): c.text(s, 1380, 330 + i * 150, 84, at(13, w) - .2, None, col=(YEL, WHT, GRN)[i])
    if t > at(13, 'whole') - .2 and t < at(13, 'breathe') - .3: c.glow(620, GP - 20, 200, (90, 255, 130), .5)
stp(T(13), T(14), 1.); words_sfx(13, ['shoulders', 'whole', 'breathe'])
@scene(14, 15, 'cut', walk=(.95, 300))
def b14(c, t):
    a, b = at(14, 'he', 1) - .1, at(14, 'but') - .1
    if t < b:
        c.pan = 0; c.move(U(t, T(14), b), (1020, 700, 1.25), (1080, 730, 1.6)); path(c); c.tint = WARM; c.act('c26rest1', [(T(14), 1), (a, 2)], 960, GP + 10, 540)
        for k in range(6): q = (t * .8 + k / 6) % 1; X, Y = c.P(1230 + 50 * math.sin(k * 2 + t * 3) + 160 * q, 620 - 260 * q); note(c, X, Y, 26 * c.z, k, 1 - q)
        c.text('BADLY', 480, 220, 130, at(14, 'badly') - .1, None, col=YEL, rot=-5)
    else: c.cam(960, 600, 1.1); path(c); c.tint = WARM; carry(c, A1, 960, GP, 740); n = 1 + int((t - b) / .475); c.text(str(210 + n), 480, 240, 170, None, None, col=GRN); c.text('STEPS', 480, 370, 80, b, None); [note(c, 1150 + 90 * k + 30 * math.sin(t * 4 + k), 330 - 40 * math.sin(t * 3 + k * 2), 26, k, .9) for k in range(4)]
def note(c, x, y, s, k, a=1.):
    col = [(90, 230, 255), (140, 255, 120), (255, 190, 90)][k % 3]; x, y, s = int(x), int(y), int(max(6, s))
    if a < .15: return
    for q, w in ((col[0] * 0, 9), (1, 0)):
        C_ = (20, 14, 16) if w else col; e = 5 if w else 0; cv2.line(c.cv, (x + s, y), (x + s, y - 3 * s), C_, max(2, s // 4) + e, cv2.LINE_AA); cv2.line(c.cv, (x + s, y - 3 * s), (x + 2 * s, y - 2 * s), C_, max(2, s // 3) + e, cv2.LINE_AA); cv2.ellipse(c.cv, (x, y), (s + e // 2, int(s * .72) + e // 2), -20, 0, 360, C_, -1, cv2.LINE_AA)
stp(at(14, 'but'), T(15), .95); sfx(at(14, 'badly'), 'pop', .9); sfx(at(14, 'sings'), 'reveal', .5)
@scene(15, 16, 'cut', walk=(.9, 330))
def b15(c, t): a, b = at(15, 'eight') - .1, at(15, 'five') - .1; c.cam(960, 580, lerp(1.05, 1.2, U(t, T(15), T(16)))); path(c); c.tint = WARM; carry(c, A1, 1050, GP, 740); [c.text(s, 430, 260, 250, q, e, col=YEL if s != '5' else GRN, anim='slam') for s, q, e in (('11', T(15) + .05, a), ('8', a, b), ('5', b, None))]; c.text('STOPS', 430, 440, 90, T(15) + .1, None)
stp(T(15), T(16), .9); sfx(at(15, 'eight'), 'slam', .8); sfx(at(15, 'five'), 'slam', .9)
@scene(16, 17, 'cut')
def b16(c, t):
    a, b, d = at(16, 'until') - .1, at(16, 'you') - .1, at(16, 'only') - .1
    if t < b:
        c.cam(960, 600, lerp(1.0, 1.12, U(t, T(16), b))); path(c, tint=(1.05, .92, .72)); c.tint = (1.05, .92, .75); k = U(t, a, a + .9); w = at(16, 'carried') - .1; X = 960; c.shadow(X, GP, 560); 
        if k < .5: pic(c, 'props26', 3, X, GP, lerp(360, 560, ease(2 * k)))
        else: pic(c, 'props26', 4, X, GP, lerp(480, 720, back(2 * k - 1)))
        c.text('A CALF', 430, 220, 120, at(16, 'calf') - .1, a, col=YEL); c.text('A BULL', 430, 220, 140, at(16, 'bull') - .25, None, col=YEL, anim='slam')
    elif t < d: c.move(U(t, b, d), (940, 600, 1.2), (940, 560, 1.35)); path(c); c.tint = WARM; c.spr('c26solo', 5, 940, GP, 740); c.text('YOUR CALF', 1450, 250, 100, b + .2, None, col=GRN)
    else: c.move(U(t, d, T(17)), (960, 640, 1.15), (1000, 640, 1.3)); path(c); c.tint = WARM; c.act('c26rest1', [(d, 3)], 960, GP + 10, 540, amp=.02, sp=6); c.text('ICE CREAM STOP', 960, 140, 92, at(16, 'ice') - .1, None, col=YEL)
sfx(at(16, 'calf'), 'pop', .8); sfx(at(16, 'until'), 'riser', .5); sfx(at(16, 'bull') - .2, 'boom', 1.); sfx(at(16, 'only'), 'whoosh', .5); sfx(at(16, 'ice'), 'pop', .9)
# ================= YEAR 3 =================
card(T(17), 'YEAR 3', '55 POUNDS', 1.6)
@scene(17, 18, 'whip', walk=(.85, 390))
def d17(c, t): q = at(17, 'and') - .1; c.cam(960, 590, lerp(1.05, 1.2, U(t, T(17), T(18)))); path(c, tint=(1.04, .98, .9)); c.tint = WARM; carry(c, A2, 960, GP, 780); c.text('NO STOPS', 430, 240, 130, at(17, "don't") - .1, None, col=GRN, anim='slam')
stp(T(17), T(18), .85); sfx(at(17, "don't"), 'slam', .8)
@scene(18, 19, 'cut', walk=(.9, 360))
def d18(c, t):
    a, b, d = at(18, 'and') - .1, at(18, 'you', 1) - .1, at(18, "it's", 1) - .1; c.cam(960, 600, 1.02); path(c, blur=2); c.tint = WARM; u = U(t, T(18), T(19)); carry(c, A2, 520, GP, lerp(720, 790, u))
    x0, y0 = 960, 820; n = 24; cv2.rectangle(c.cv, (x0 - 40, 300), (1860, 880), (24, 16, 18), -1); m = int(1 + (n - 1) * U(t, T(18) + .2, T(19) - .8))
    for i in range(m): h = 60 + 16 * i; cv2.rectangle(c.cv, (x0 + i * 36, y0 - h), (x0 + i * 36 + 28, y0), (90, 235, 100) if i < n - 1 else (64, 214, 255), -1); h2 = h + 40; cv2.circle(c.cv, (x0 + i * 36 + 14, y0 - h2), 7, (64, 214, 255), -1, cv2.LINE_AA)
    c.text('YOU', 1010 + 36 * m - 60, 700 - 16 * m, 50, a, None, col=YEL, anim='fade'); c.text('LEO', 1060, 850, 44, T(18) + .2, None, col=GRN); c.text('A LITTLE MORE', 1390, 235, 80, d, None, col=YEL)
stp(T(18), T(19), .9, .35); every(T(18) + .3, T(19) - .8, .24, 'click', .4); sfx(at(18, 'and'), 'pop', .7); sfx(at(18, "it's", 1), 'pop', .8)
_sp, _mp = at(19, 'in', 1) - .1, at(19, 'he') - .1
@scene(19, 20, 'cut')
def d19(c, t):
    b = at(19, "there's") - .1; c.cyc = .95
    if t < _sp: c.pan = 300 * (t - T(19)); c.cam(960, 600, 1.05); c.bg('sidewoods'); c.tint = COLD; carry(c, A2, 960, G - 20, 760); c.fall('snow', 80) if False else None; c.shadow(420, 520, 1, 0); pic(c, 'props26', 2, 430, 470, 260, rot=3 * math.sin(t * 5)); c.text('CHAINS', 430, 560, 80, at(19, 'chains') - .1, None, col=YEL)
    elif t < _mp: c.pan = 300 * (t - _sp); c.cam(960, 560, 1.05); c.bg('sidestream26'); c.tint = NOON; y = 918 - 16 * abs(math.sin((t - _sp) * 2 * math.pi / .95)); carry(c, A2, 960, y, 740)
    else: c.move(U(t, _mp, T(20)), (980, 660, 1.25), (1060, 700, 1.6)); path(c); c.tint = WARM; c.spr('c26rest', 1, 960, GP + 10, 540, **c.breathe()); c.text('THE MAP', 500, 220, 110, _mp + .3, b, col=YEL); c.text('(1 PATH.)', 500, 220, 110, b, None, col=WHT)
every(T(19) + .2, _sp, .475, 'snowstep', .6); every(_sp + .2, _mp, .475, 'splash', .4); sfx(_sp, 'whoosh', .5); sfx(at(19, 'map'), 'paper', 1.); sfx(at(19, "there's"), 'pop', .8)
@scene(20, 21, 'cut')
def d20(c, t): q = at(20, 'leo') - .1; c.move(U(t, T(20), T(21)), (960, 600, 1.1), (880, 560, 1.4)); c.bg('school', blur=2); c.tint = NOON; c.spr('people22', 2, 1480, G - 10, 560); c.spr('people22', 3, 1720, G - 10, 540); c.act('c26solo', [(T(20), 5), (q, 4)], 820, G, 740); c.text('"THE HORSE"', 1400, 200, 110, at(20, 'horse') - .1, q); say(c, 'MY HORSE\nDOES MATH.', 1450, 230, at(20, 'at', 1) - .1, None, col=(200, 140, 20), size=80)
sfx(at(20, 'horse'), 'pop', .9); sfx(at(20, 'math'), 'reveal', .7)
# ================= YEAR 5 =================
card(T(21), 'YEAR 5', 'IN THE KITCHEN', 1.6)
@scene(21, 22, 'whip')
def e21(c, t): q = at(21, 'mom', 1) - .15; c.move(U(t, T(21), T(22)), (960, 600, 1.1), (1000, 700, 1.5)); c.bg('kitchennight'); c.tint = AMB; c.spr('mom21', 3 if t < q else 2, 1330, G - 20, 760, flip=True); c.act('l26act', [(T(21), 0)], 800, G - 10, 480); say(c, 'AM I TOO HEAVY\nFOR HIM?', 520, 250, q + .3, None, col=(200, 140, 20), size=72)
sfx(at(21, 'mom', 1), 'low', .8)
@scene(22, 23, 'cut')
def e22(c, t):
    a, b = at(22, 'you') - .1, at(22, 'heavy') - .1
    c.move(U(t, T(22), T(23)), (1100, 560, 1.3) if t < a else (900, 600, 1.15), (1200, 500, 1.6) if t < a else (900, 520, 1.45)); c.bg('kitchennight'); c.tint = AMB; c.spr('mom21', 2 if t < a else 6, 1330, G - 20, 760, flip=True)
    if t >= a: c.act('c26fall', [(a, 0)], 820, G - 10, 760, amp=.01); say(c, 'HEAVY?', 420, 210, b, at(22, 'i') - .1, size=90); say(c, 'I THOUGHT I FORGOT\nYOU AT SCHOOL.', 360, 200, at(22, 'i') - .1, None, size=54)
sfx(at(22, 'pick'), 'whoosh', .7); sfx(at(22, 'heavy'), 'pop', .8)
def door(c, t, x=.0): c.bg('door21'); c.glow(960, 800, 420, (255, 190, 110), .22 + .06 * math.sin(t * 5))
@scene(23, 24, 'cut')
def e23(c, t):
    q = at(23, 'but') - .1
    if t < q: c.move(U(t, T(23), q), (900, 600, 1.3), (900, 560, 1.4)); c.bg('kitchennight'); c.tint = AMB; c.spr('l26act', 7, 900, G - 10, 560, **c.breathe(.03, 12))
    else: c.move(U(t, q, T(24)), (960, 560, 1.05), (960, 700, 1.6)); door(c, t); c.text('1:00 AM', 430, 220, 110, q + .3, None, col=YEL)
sfx(at(23, 'but'), 'low', .9); sfx(at(23, 'light'), 'clock', .7)
@scene(24, 25, 'cut')
def e24(c, t): q = at(24, 'and', 1) - .1; c.move(U(t, T(24), T(25)), (960, 660, 1.4), (960, 720, 1.9)); door(c, t); c.text('AND THE NEXT', 430, 220, 90, T(24) + .1, q, col=YEL); c.text('AND THE NEXT', 430, 220, 90, q, None, col=YEL)
sfx(T(24), 'clock', .8); sfx(at(24, 'and', 1), 'clock', .8); sfx(T(24) + .5, 'thud', .35); sfx(at(24, 'and', 1) + .4, 'thud', .35)
@scene(25, 26, 'cut')
def e25(c, t): q = at(25, 'everybody') - .1; door(c, t); c.move(U(t, T(25), T(26)), (960, 580, 1.1), (900, 560, 1.3)); door(c, t); c.tint = (.55, .52, .62); c.spr('h26act', 2, 620, G, 820, **c.breathe()); c.text('HIS SECRET', 1400, 240, 104, q + .6, None, col=YEL)
sfx(at(25, 'secret') - .3, 'reveal', .6)
# ================= YEAR 8 =================
card(T(26), 'YEAR 8', '100 POUNDS', 1.7)
@scene(26, 27, 'whip', walk=(.85, 400, at(26, "you're") - .1, .5))
def f26(c, t):
    q = at(26, "you're") - .1; a = at(26, 'big') - .1
    if t < q: c.cam(960, 590, 1.08); path(c, tint=(1.05, .95, .85)); c.tint = WARM; carry(c, A2, 960, GP, 800)
    else: c.pan = 0; c.move(U(t, q, T(27)), (960, 560, 1.1), (960, 540, 1.25)); c.bg('village26'); c.tint = WARM; [c.spr('people22', n, x + 260 * U(t, a, T(27) + .5), G - 40, h) for n, x, h in ((0, 1150, 700), (5, 1350, 680), (1, 1530, 650))]; c.act('h26act', [(q, 2)], 520, G - 10, 780); c.text('BIG CITY', 880, 150, 90, a, None, col=YEL); c.text('GOOD JOBS', 1450, 160, 100, at(26, 'good') - .1, None, col=GRN)
stp(T(26), at(26, "you're"), .85); words_sfx(26, ['big', 'good'])
@scene(27, 28, 'cut')
def f27(c, t):
    a, b, d = at(27, 'you', 1) - .1, at(27, 'leo') - .1, at(27, 'you', 2) - .1; w = b
    if t < b: c.move(U(t, T(27), b), (960, 580, 1.1), (960, 560, 1.35)); c.bg('kitchenday', blur=2); c.tint = WARM; (c.shadow(660, G, 420), pic(c, 'props26', 0, 660, G, 520)) if t > a else None; c.spr('h26act', 0 if t < a else 1, 960, G, 780); c.text('JOB OFFER', 1430, 240, 104, T(27) + .4, a, col=YEL)
    else: c.move(U(t, b, T(28)), (960, 640, 1.2), (960, 620, 1.5)); c.bg('room26'); c.tint = AMB; c.act('l26act', [(b, 1), (d, 0)], 960, G - 10, 620); c.text('LEO FINDS\nEVERYTHING', 440, 240, 90, at(27, 'always') - .1, d, col=YEL); say(c, 'YOU HAVE TO GO.', 960, 170, d, None, col=(200, 140, 20), size=80)
sfx(T(27) + .4, 'paper', 1.); sfx(at(27, 'drawer'), 'knock', .9); sfx(at(27, 'finds'), 'paper', 1.); sfx(at(27, 'you', 2), 'low', .7)
@scene(28, 29, 'cut')
def f28(c, t): a = at(28, 'two') - .1; b = at(28, 'then') - .1; c.move(U(t, T(28), T(29)), (900, 600, 1.15), (860, 540, 1.4)); c.bg('room26'); c.tint = AMB; c.act('h26act', [(T(28), 2), (b, 6)] if False else [(T(28), 2)], 760, G - 10, 800); c.spr('l26act', 0, 1330, G - 10, 560, flip=True); say(c, '2 MORE YEARS.', 1330, 200, a, b, size=80); say(c, 'THEN WE BOTH GO.', 1330, 200, at(28, 'and') - .1, None, size=80)
sfx(at(28, 'two'), 'pop', .8); sfx(at(28, 'both'), 'reveal', .7)
@scene(29, 30, 'cut', walk=(.95, 330))
def f29(c, t): b = at(29, "that's") - .1; c.cam(960, 590 if t < b else 520, lerp(1.05, 1.35, U(t, T(29), T(30)))); path(c, tint=(.98, .8, .82)); c.tint = (.98, .84, .84); carry(c, A2, 960, GP, 800); c.text('NO SONG', 430, 240, 110, at(29, "doesn't") - .1, b); c.text('...', 850, 200, 170, b, None, col=YEL, anim='fade')
stp(T(29), T(30), .95, .5)
# ================= YEAR 10 =================
card(T(30), 'YEAR 10', '130 POUNDS', 1.7)
@scene(30, 31, 'whip', walk=(.8, 460))
def g30(c, t):
    a, b = at(30, "you've") - .1, at(30, "don't") - .15; n = int(1500 * out3(U(t, a, at(30, 'times')))); c.cam(960, 580, lerp(1.05, 1.22, U(t, T(30), T(31)))); path(c, tint=(1.06, .96, .84)); c.tint = WARM; carry(c, A3, 960, GP, 840); c.text(f'{n:,}+', 400, 230, 170, a + .1, b, col=YEL); c.text('TRIPS', 400, 350, 90, a + .1, b); c.text('NOT EVEN\nTIRED', 400, 270, 104, b, None, col=GRN)
stp(T(30), T(31), .8); every(at(30, "you've"), at(30, 'times'), .07, 'click', .4); sfx(at(30, "don't"), 'pop', .8)
@scene(31, 32, 'cut', walk=(.9, 360))
def g31(c, t):
    q = at(31, 'and') - .1; c.cam(960, 590, 1.08)
    if t < q: path(c, tint=(.85, .88, .95)); c.tint = (.9, .92, .98); carry(c, A3, 960, GP, 820); c.text('LAST WEEK', 430, 230, 110, T(31) + .1, at(31, 'one') - .1, col=YEL); c.text('1 EXAM LEFT', 430, 230, 104, at(31, 'one') - .1, None, col=YEL)
    else: path(c, tint=(.5, .56, .72)); c.tint = (.66, .7, .88); carry(c, A3, 960, GP, 820); rain(c, 230, .36); lightning(c, at(31, 'upside'))
stp(T(31), T(32), .9); sfx(at(31, 'and'), f'rain:{T(47) - at(31, "and"):.0f}', .9); sfx(at(31, 'upside') + .3, 'thunder', .9); sfx(at(31, 'one'), 'pop', .7)
_mv = at(32, 'and') - .1
@scene(32, 33, 'cut', walk=(1.1, 230, _mv, .5))
def g32(c, t): c.cam(960, 570, lerp(1.04, 1.16, U(t, T(32), T(33)))); c.tremble(0 if t < _mv + .4 else 9); c.rot = 0; c.bg('sidestorm'); c.tint = STORM; (carry(c, A3, 960, G - 20, 820) if t < _mv else c.act('c26fall', [(_mv, 0)], 960, G - 20, 820)); wx(c, (T(32) + 1.1,), 200); c.text('THE HILL\nMOVES', 420, 300, 130, at(32, 'hill') - .1, None, col=YEL, anim='slam')
stp(T(32), _mv, 1.1); sfx(T(32) + 1.2, 'thunder', .9); sfx(at(32, 'hill'), 'engine', .9); sfx(at(32, 'moves'), 'pebble', 1.3); sfx(at(32, 'moves') + .3, 'boom', 1.)
_f1, _f2, _hl = at(33, 'you') - .1, at(33, 'he') - .1, at(33, 'leg') - .05
@scene(33, 34, 'cut')
def g33(c, t):
    q = at(33, 'and') - .1; storm(c)
    if t < _f2: u = U(t, T(33), _f2 + .1); c.move(u, (960, 420, 1.25), (960, 760, 1.35)); storm(c, dark=.1); c.speed(.5, 40); c.spr('c26fall', 1 if t < _f1 else 2, 960, lerp(560, 960, u ** 1.4), 640, rot=lerp(-18, 14, u), shadow=False); [pic_rock(c, k, t) for k in range(9)]
    else: c.shake(_f2 + .15, 26, .5); c.shake(_hl, 14, .3) if t > _hl else None; c.move(U(t, _f2, T(34)), (960, 760, 1.3), (1010, 800, 1.7)); storm(c); c.spr('c26fall', 3, 960, G - 10, 640, **c.breathe(.01, 7)); c.dust(_f2 + .1, 960, G - 10, 22, 90, .8, (120, 95, 70)); (c.glow(1180, 760, 150, (255, 40, 40), .85 * math.exp(-(t - _hl) * 1.2)), c.text('CRACK', 1400, 260, 150, _hl, None, col=RED, anim='slam', rot=-6)) if t > _hl else None
    wx(c, (T(33) + .1, _hl), 220)
def pic_rock(c, k, t):
    r = random.Random(k); x = r.uniform(200, 1720); q = (t * r.uniform(.9, 1.5) + r.random()) % 1; X, Y = int(x + 60 * q), int(-60 + 1250 * q); s = r.uniform(18, 48); a = t * 5 + k; pts = np.array([[X + s * (1 + .3 * math.sin(k + j * 2)) * math.cos(a + j * 1.05), Y + s * (1 + .3 * math.sin(k + j * 2)) * math.sin(a + j * 1.05)] for j in range(6)], np.int32); cv2.fillPoly(c.cv, [pts], (44, 54, 78), cv2.LINE_AA); cv2.polylines(c.cv, [pts], True, (18, 20, 30), 4, cv2.LINE_AA)
sfx(T(33), 'pebble', 1.4); sfx(T(33) + .4, 'whoosh', 1.); sfx(at(33, 'you') + .2, 'whoosh', .9); sfx(at(33, 'he') + .1, 'boom', 1.2); sfx(at(33, 'leg') - .05, 'snap', 1.7)
@scene(34, 35, 'cut')
def g34(c, t):
    a, b = at(34, 'your') - .1, at(34, 'nobody') - .1; storm(c, dark=.12)
    if a <= t < b: c.cam(960, 540, 1.1); c.bg('storm26', blur=8, dark=.25); pic(c, 'props26', 6, 960, 900, 640, rot=6 * math.sin(t * 1.5)); c.text('NO PHONE', 1470, 300, 110, a + .3, None, col=YEL)
    else: c.move(U(t, T(34), T(35)), (960, 640, 1.0), (960, 720, 1.35)); storm(c, dark=.12); c.act('c26fall', [(T(34), 3), (T(34) + .9, 4)], 960, G - 10, 520 if t < a else 560)
    wx(c, (b + .2,), 190)
sfx(at(34, 'broken'), 'clank', .8); sfx(at(34, 'nobody') + .3, 'thunder', .6)
@scene(35, 36, 'cut')
def g35(c, t): a, b = at(35, 'leo') - .1, at(35, 'somebody') - .1; storm(c, dark=.1); c.move(U(t, T(35), T(36)), (820, 680, 1.35), (800, 640, 1.6)); storm(c, dark=.1); c.spr('c26fall', 4, 900, G - 10, 620, **c.breathe(.008, 5)); wx(c, (), 190); say(c, 'LEO, STAY HERE.', 1330, 170, a, b, size=80); say(c, 'SOMEBODY WILL COME\nIN THE MORNING.', 1330, 200, b, None, size=66)
sfx(at(35, 'leo'), 'low', .7)
_ta = at(36, 'turn') - .1
@scene(36, 37, 'cut')
def g36(c, t): storm(c, dark=.1); c.move(U(t, T(36), T(37)), (1040, 720, 1.5), (1010, 640, 1.8)); storm(c, dark=.1); c.act('c26fall', [(T(36), 4), (_ta, 5)], 960, G - 10, 640); wx(c, (_ta,), 190); say(c, 'TURN AROUND.', 1300, 180, _ta, at(36, 'get') - .1, col=(200, 140, 20), size=92); say(c, 'GET ON.', 1300, 190, at(36, 'get') - .1, None, col=(200, 140, 20), size=130)
sfx(_ta + .1, 'thunder', .9); sfx(at(36, 'get'), 'boom', .8)
@scene(37, 38, 'cut')
def g37(c, t): a, b = at(37, "he's") - .1, at(37, 'not') - .1; storm(c, dark=.05); c.move(U(t, T(37), T(38)), (960, 680, 1.15), (960, 650, 1.5)); storm(c, dark=.05); (c.spr('h26act', 5, 960, G - 10, 720, **c.breathe()) if t < a else c.spr('l26act', 2, 960, G - 10, 620, **c.breathe())); wx(c, (), 190); c.text('HE CANNOT WALK', 960, 150, 100, at(37, 'never') - .1, b); c.text('NOT ONCE.', 960, 150, 130, b, None, col=YEL)
sfx(at(37, 'not'), 'low', .9)
_li = at(38, 'lightning') - .05
@scene(38, 40, 'cut')
def g38(c, t):
    q = at(38, 'you') - .1; b = T(39); storm(c, dark=.25); c.move(U(t, T(38), T(40)), (960, 640, 1.2), (960, 560, 1.42)); storm(c, dark=.25 if t < _li else 0); c.tint = (.5, .55, .8) if t < _li else (.92, .94, 1.08); c.act('l26act', [(T(38), 3), (_li, 4)], 960, G - 10, 700); (c.radial(960, 560, .3), c.glow(960, 560, 520, (190, 210, 255), .35)) if t > _li else None; wx(c, (_li, _li + .8), 190); c.text('BIGGER THAN YOURS', 960, 120, 110, b, None, col=YEL, anim='slam')
sfx(at(38, 'jacket'), 'whoosh', .7); sfx(at(38, 'and'), 'riser', .7); sfx(_li, 'thunder', 1.4); sfx(_li, 'boom', 1.2); sfx(T(39), 'slam', .9)
_ey = [T(40), at(40, 'the') - .1, at(40, 'push') - .1, at(40, 'pull') - .1, at(40, 'five') - .1, T(41)]
@scene(40, 41, 'whip', walk=(.85, 400))
def g40(c, t):
    k = [i for i in range(5) if t >= _ey[i]][-1]
    if k < 2: c.pan = 0; c.cyc = None; c.move(U(t, T(40), _ey[2]), (960, 600, 1.1), (960, 780, 2.2)); door(c, t); c.text('8 YEARS' if k == 0 else '', 430, 230, 130, T(40) + .05, _ey[1], col=YEL); c.text('EVERY NIGHT', 430, 370, 84, at(40, 'every') - .1, _ey[1])
    elif k == 2: c.pan = 0; c.move(U(t, _ey[2], _ey[3]), (960, 660, 1.1), (960, 680, 1.3)); c.bg('room26'); c.tint = AMB; q = .5 - .5 * math.cos((t - _ey[2]) * 7); c.spr('l26act', 5, 960, G + 10 + 26 * q, 700, sy=1 - .13 * q); c.text('PUSH-UPS', 430, 200, 110, _ey[2], None, col=GRN)
    elif k == 3: c.pan = 0; c.move(U(t, _ey[3], _ey[4]), (960, 500, 1.0), (960, 490, 1.08)); c.bg('room26', blur=3); c.tint = AMB; q = .5 - .5 * math.cos((t - _ey[3]) * 5); [cv2.rectangle(c.cv, tuple(map(int, c.P(x0, y0))), tuple(map(int, c.P(x1, y1))), col, -1) for col, e in (((22, 34, 56), 7), ((52, 84, 128), 0)) for x0, y0, x1, y1 in ((730 - e, 130 - e, 1190 + e, 185 + e), (730 - e, 130, 775 + e, G), (1145 - e, 130, 1190 + e, G))]; f = sheet('l26act').fr[6]; c.fr(f, 960, 185 + 800 - 110 * q, 800 / f.h, sy=1); c.text('PULL-UPS', 430, 200, 110, _ey[3], None, col=GRN)
    else: c.cam(960, 590, 1.1); path(c); c.tint = WARM; carry(c, A2, 1000, GP, 800); c.glow(1010, 470, 130, (90, 255, 130), .55 + .2 * math.sin(t * 7)); c.text('GRIP: 5 YEARS', 460, 200, 96, _ey[4], None, col=GRN)
every(T(40), _ey[2], .6, 'clock', .7); sfx(_ey[2], 'whoosh', .7); every(_ey[2] + .4, _ey[3], .9, 'knock', .6); sfx(_ey[3], 'whoosh', .7); every(_ey[3] + .5, _ey[4], 1.25, 'creak', .4); sfx(_ey[4], 'whoosh', .7); stp(_ey[4], T(41), .85)
@scene(41, 42, 'cut')
def g41(c, t): storm(c); c.move(U(t, T(41), T(42)), (960, 560, 1.2), (960, 530, 1.4)); storm(c); c.tint = (.86, .9, 1.06); c.spr('l26act', 7, 960, G - 10, 680, **c.breathe(.02, 8)); wx(c, (T(41) + .1,), 180); say(c, 'YOU THOUGHT I WAS\nJUST SITTING UP THERE?', 960, 170, T(41) + .1, None, col=(200, 140, 20), size=70)
sfx(T(41) + .1, 'thunder', .7)
def crawl(c, x, y, h, cy, t0): c.spr('l26crawl2', CR[int(((c.t - t0) / cy % 1) * len(CR))], x, y, h, sh_w=h * 1.7)
@scene(42, 43, 'cut', walk=(1.6, 170, None, 0.))
def g42(c, t):
    a, b = at(42, 'he', 1) - .1, at(42, 'and') - .1
    if t < a: c.pan = 0; storm(c); c.move(U(t, T(42), a), (960, 620, 1.2), (960, 560, 1.5)); storm(c); c.tint = (.8, .84, 1.02); c.spr('c26fall', 6, 960, G - 10, 720, **c.breathe()); c.text('2 STRAPS', 1430, 260, 110, at(42, 'two') - .1, None, col=YEL)
    else: c.pan = 0 if t < b else 170 * (t - b); c.move(U(t, a, T(43)), (1240, 860, 1.7), (980, 720, 1.2)); c.bg('sidestorm'); c.tint = (.8, .84, 1.02); (c.spr('l26crawl2', 5, 660, G - 20, 520, sh_w=900) if t < b else crawl(c, 660, G - 20, 520, 1.6, b)); c.text('HE PULLS.', 960, 160, 150, b + .1, None, col=YEL, anim='slam')
    wx(c, (b + .1,), 190)
sfx(at(42, 'two'), 'creak', .6); sfx(at(42, 'mud'), 'splash', 1.); sfx(at(42, 'pulls') - .2, 'boom', 1.1); sfx(at(42, 'pulls') + .1, 'thunder', .9)
@scene(43, 44, 'cut', walk=(1.5, 190))
def g43(c, t):
    q = [T(43), at(43, 'then') - .1, at(43, 'two') - .1, at(43, 'three') - .1, at(43, 'on', 1) - .1]; c.tremble(2); c.cam(980, lerp(760, 700, U(t, T(43), T(44))), lerp(1.45, 1.12, U(t, T(43), T(44)))); c.bg('sidestorm'); c.tint = (.8, .84, 1.02); crawl(c, 660, G - 20, 520, 1.5, T(43)); sweat(c, 1130, 700, 80, 4); wx(c, (q[3],), 210)
    [c.text(s, 960, 170, 120, a, e, col=col) for s, a, e, col in (('ONE ARM', q[0] + .05, q[1], WHT), ('THE OTHER', q[1], q[2], WHT), ('2 PEOPLE', q[2], q[3], YEL), ('3 MILES', q[3], q[4], YEL), ('ON HIS HANDS', q[4], None, GRN))]
every(T(43) + .3, T(44), .75, 'splash', .8); [sfx(at(43, w), 'thud', .8) for w in ('one', 'then', 'two', 'three', 'on')]; sfx(at(43, 'three'), 'thunder', .7)
@scene(44, 45, 'cut', walk=(1.5, 190))
def g44(c, t): q = at(44, 'he') - .1; c.cam(1000, 720, lerp(1.35, 1.6, U(t, T(44), T(45)))); c.bg('sidestorm'); c.tint = (.8, .84, 1.02); crawl(c, 660, G - 20, 520, 1.5, T(43)); wx(c, (), 190); say(c, 'STOP.', 480, 180, T(44) + .3, q, size=90); say(c, 'WRONG WAY.', 1400, 170, at(44, "you're") - .1, None, col=(200, 140, 20), size=90)
every(T(44) + .3, T(45), .75, 'splash', .7); sfx(at(44, "you're"), 'pop', .8)
@scene(45, 46, 'cut', walk=(1.5, 200))
def g45(c, t):
    c.cam(980, 680, lerp(1.15, 1.02, U(t, T(45), T(46)))); k = U(t, T(45), T(46)); c.bg('sidestorm', tint=(1 + .35 * k, 1 + .18 * k, 1)); c.tint = (.86, .84, 1.); crawl(c, 660, G - 20, 520, 1.5, T(43)); rain(c, int(190 * (1 - .7 * k)))
    [note(c, 1200 + 130 * i + 30 * math.sin(t * 3 + i), 420 - 60 * i % 150 - 40 * math.sin(t * 2.4 + i * 2), 30, i, U(t, at(45, 'sing') - .5 + i * .12, at(45, 'sing') - .3 + i * .12)) for i in range(5) if t > at(45, 'sing') - .5 + i * .12]
every(T(45) + .3, T(46), .75, 'splash', .6); sfx(at(45, 'sing') - .2, 'reveal', 1.)
@scene(46, 47, 'whip', walk=(1.5, 0))
def g46(c, t):
    a, b = at(46, 'the') - .1, at(46, 'because') - .1; c.move(U(t, T(46), T(47)), (960, 640, 1.25), (960, 600, 1.0)); c.bg('village26'); c.tint = WARM; V = ((0, 150, 640), (7, 330, 640), (4, 1560, 610), (1, 1700, 620), (5, 1840, 630), (3, 1430, 440)); [c.spr('people22', n if n != 2 else 3, x, G - 110, h, alpha=U(t, a, a + .3) if t < a + .3 else 1) for n, x, h in V if t > a]
    x = lerp(420, 640, U(t, T(46), T(47) - .6)); crawl(c, x, G + 10, 480, 1.5, T(43)) if t < T(47) - .7 else c.spr('l26crawl2', 5, x, G + 10, 480, sh_w=820); c.glow(960, 300, 700, (255, 215, 140), .28); c.text('WHO CARRIED WHO', 960, 170, 110, at(46, 'who') - .1, None, col=YEL)
sfx(at(46, 'they', 0), 'reveal', .9); every(T(46) + .4, T(47) - .8, .75, 'step', .6); sfx(at(46, 'who'), 'low', .6)
# ================= CITY =================
card(T(47), 'AUTUMN', 'BIG CITY', 1.7)
@scene(47, 48, 'whip')
def u47(c, t): a, b, d = at(47, 'one') - .1, at(47, 'one', 1) - .1, at(47, 'with') - .1; c.move(U(t, T(47), T(48)), (960, 560, 1.05), (960, 640, 1.35)); c.bg('uni26'); c.tint = WARM; c.spr('w26race', 0, 960, G, 760, **c.breathe()); c.text('CRUTCHES', 1500, 250, 100, a, b); c.text('NEW WHEELS', 430, 250, 100, b, d, col=YEL); c.text('SAILOR ARMS', 430, 250, 100, d, None, col=GRN)
sfx(at(47, 'one'), 'pop', .8); sfx(at(47, 'one', 1), 'pop', .8); sfx(at(47, 'with'), 'reveal', .7)
@scene(48, 49, 'cut', walk=(.6, 0))
def u48(c, t):
    a, b, d = at(48, 'you') - .1, at(48, 'he') - .1, at(48, 'race') - .15; go = E_(48) - .1
    if t < a: c.move(U(t, T(48), a), (960, 560, 1.1), (960, 700, 1.6)); c.bg('uni26'); c.text('A RAMP.', 430, 220, 130, at(48, 'ramp') - .1, None, col=YEL)
    elif t < go: X = 1080 if t < b else 840; c.move(U(t, a if t < b else b, b if t < b else go), (X, 560, 1.7), (X, 540, 1.95)); c.bg('uni26', blur=3); c.tint = WARM; c.spr('w26race', 0, 960, G, 760, **c.breathe()); say(c, 'RACE YOU.', 560, 210, d, None, col=(200, 140, 20), size=100)
    else: c.move(U(t, go, T(49)), (960, 600, 1.1), (1060, 640, 1.25)); c.bg('uni26'); c.tint = WARM; c.speed(.4); c.spr('w26race', (1, 2, 3, 4, 5, 6, 7)[int((t - go) / .09) % 7], lerp(820, 1500, U(t, go, T(49) + .4)), G, 740)
sfx(at(48, 'ramp'), 'pop', .8); sfx(at(48, 'race'), 'pop', .9); sfx(E_(48) - .1, 'whistle', .7); sfx(E_(48), 'whoosh', 1.)
# ================= HONEST =================
@scene(49, 50, 'whip')
def z49(c, t):
    a, b, d = at(49, 'this') - .1, at(49, 'no') - .1, at(49, 'there') - .1
    if t < d: c.move(U(t, T(49), d), (960, 560, 1.1), (960, 540, 1.3)); path(c, blur=2); c.tint = WARM; c.act('h26act', [(T(49), 2)], 720, GP + 20, 800); [c.text(s, 1400, 270, z, q, e, col=col) for s, z, q, e, col in (('HONEST\nPART', 140, at(49, 'honest') - .05, a, YEL), ('A STORY', 130, a, b, WHT), ('NO KID SHOULD\nHAVE TO', 96, b, None, YEL))]
    else: c.move(U(t, d, T(50)), (960, 600, 1.1), (960, 700, 1.5)); c.bg('uni26'); c.text('BUILD THE RAMP', 960, 180, 120, d + .1, None, col=GRN)
sfx(at(49, 'honest'), 'pop', .9); words_sfx(49, ['this', 'no', 'there'])
@scene(50, 51, 'cut')
def z50(c, t):
    a, b, d = at(50, 'not') - .1, at(50, 'a') - .1, at(50, "it's") - .1; c.cam(960, 560, 1); path(c, blur=3, tint=(.9, .88, .85)); c.tint = WARM
    if t < b: c.shadow(960, GP, 600); (pic(c, 'props26', 3, 960, GP, 460) if t < a else pic(c, 'props26', 4, 960, GP, 640, alpha=.55)); c.text('THE CALF IS REAL', 960, 180, 110, at(50, 'calf') - .1, a, col=GRN); c.text('THE IDEA', 960, 180, 130, at(50, 'idea') - .3, None, col=YEL)
    else:
        n = 9
        for i in range(n):
            k = back(U(t, b + i * .28, b + i * .28 + .25))
            if k > 0: h = (90 + 52 * i) * k; x = 330 + i * 145; cv2.rectangle(c.cv, (x, int(880 - h)), (x + 110, 880), (24, 16, 18), -1); cv2.rectangle(c.cv, (x + 6, int(886 - h)), (x + 104, 874), (90, 235, 100), -1)
        c.text('SMALL STEPS', 640, 190, 110, b + .1, None, col=YEL); c.text('PROGRESSIVE\nOVERLOAD', 640, 380, 84, d, None, col=GRN)
sfx(at(50, 'calf'), 'pop', .8); sfx(at(50, 'idea'), 'pop', .8); every(at(50, 'a'), at(50, 'a') + 2.4, .28, 'click', .8); sfx(at(50, "it's"), 'reveal', .8)
@scene(51, 52, 'cut', walk=(.85, 390))
def z51(c, t):
    q = [at(51, w) - .1 for w in ('legs', 'back', 'core', 'grip')]; c.cam(960, 590, 1.1); path(c); c.tint = WARM; carry(c, A3, 760, GP, 820); [c.glow(x, y, 130, (90, 255, 130), .6) for (x, y), a in zip(((760, 800), (690, 470), (770, 560), (790, 640)), q) if t > a and t < a + .8 or t > at(51, 'all') - .1]
    [c.text(s, 1440, 330 + i * 125, 100, q[i], None, col=GRN) for i, s in enumerate(('LEGS', 'BACK', 'CORE', 'GRIP'))]; c.text('TOP 1 EXERCISE' if False else 'CARRYING', 1440, 190, 110, at(51, 'carrying') - .05, None, col=YEL)
stp(T(51), T(52), .85); words_sfx(51, ['legs', 'back', 'core', 'grip'])
@scene(52, 53, 'cut', walk=(.95, 330))
def z52(c, t):
    c.cam(960, 590, 1.08); c.bg('sidepath26'); c.tint = WARM; bagwalk(c, 560, GP, 780)
    [c.text(s, 1390, 230 + i * 128, 84, at(52, w, n) - .1, None, col=(YEL, WHT, GRN, WHT, YEL)[i]) for i, (w, n, s) in enumerate((('two', 0, '2 HEAVY BAGS'), ('stand', 0, 'STAND TALL'), ('walk', 0, 'WALK 30 SEC'), ('rest', 0, 'REST 1 MIN'), ('five', 0, 'x5')))]
def bagwalk(c, x, y, h): c.walk('h26bags', x, y, h)
stp(T(52), T(53), .95); words_sfx(52, ['two', 'stand', 'walk', 'rest', 'five'])
@scene(53, 54, 'cut')
def z53(c, t):
    q = at(53, 'and') - .1; b = at(53, 'train') - .1; c.cyc = .95
    if t < q: c.pan = 330 * (t - T(53)); c.cam(960, 590, 1.15); c.bg('sidepath26'); c.tint = WARM; bagwalk(c, 760, GP, 780); c.text('+ A LITTLE', 1400, 250, 120, at(53, 'add') - .1, None, col=YEL)
    else: c.move(U(t, q, T(54)), (960, 640, 1.1), (960, 580, 1.45)); c.bg('room26'); c.tint = AMB; c.act('l26act', [(q, 7), (b, 4)], 960, G - 10, 660); c.text('TRAIN WHAT YOU HAVE', 960, 150, 100, b, None, col=GRN)
stp(T(53), at(53, 'and'), .95); sfx(at(53, 'add'), 'pop', .8); sfx(at(53, 'train'), 'reveal', .9)
@scene(54, 55, 'whip')
def z54(c, t):
    a, b = at(54, 'send') - .1, at(54, 'and') - .1; e = E_(54); c.move(U(t, T(54), DUR), (960, 600, 1.05), (960, 590, 1.15)); c.bg('uni26'); c.tint = WARM; c.spr('w26race', 0, 640, G, 700, **c.breathe(.012, 4)); c.text('WHO CARRIED\nYOU?', 1430, 250, 116, at(54, 'who') - .1, a, col=YEL); c.text('SEND IT TO THEM', 1400, 230, 84, a, None, col=YEL); c.text('SUBSCRIBE', 1420, 400, 116, at(54, 'subscribe') - .1, None, box=(225, 30, 40))
sfx(at(54, 'who'), 'pop', .9); sfx(at(54, 'send'), 'pop', .8); sfx(at(54, 'subscribe'), 'pop', 1.)
MUSIC = [(0, T(3), 112, 'am', 'build'), (T(3), T(5), 80, 'am', 'sad'), (T(5), T(9), 84, 'maj', 'love'), (T(9), T(12), 116, 'maj', 'warm'), (T(12), T(17), 120, 'maj', 'warm'), (T(17), T(21), 126, 'maj', 'up'), (T(21), T(23) + 1, 78, 'maj', 'love'), (T(23) + 1, T(26), 92, 'am', 'mystery'), (T(26), T(28), 104, 'maj', 'warm'), (T(28), T(30), 78, 'maj', 'love'),
         (T(30), T(31) + 2, 128, 'maj', 'up'), (T(31) + 2, T(33) + 3, 132, 'am', 'build'), (T(34), T(38), 74, 'am', 'sad'), (_li, T(40), 96, 'maj', 'epic'), (T(40), T(42), 118, 'am', 'build'), (T(42), T(45), 124, 'maj', 'epic'), (T(45), T(47), 80, 'maj', 'love'), (T(47), T(49), 122, 'maj', 'up'), (T(49), DUR - 2.4, 116, 'maj', 'warm')]
if __name__ == '__main__': main()
