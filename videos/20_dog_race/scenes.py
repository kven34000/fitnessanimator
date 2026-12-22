# NeonFit 20 - What If You Raced Your Dog Every Morning for 1 Year?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(dog20act='mid', dog20oact='mid', dog20run='mid', dog20old='mid', man20='mid', props20='mid', props20b='mid', f20hug='mid', w20act='feet', y20act='mid', f20act='torso')
K.REFH.update(y20run=835, f20run=800, y20walk=835, f20walk=820, y20act=850, f20act=835, f20hug=760, w20run=780, w20act=845, w20walk=815, dog20run=393, dog20act=690, dog20old=390, dog20oact=600, man20=662, props20=520)
OAKX = 1500   # trunk of the oak in both oak pictures
_spr0 = Ctx.spr
def _spr(s, n, i, x, y, h, *a, **k): return _spr0(s, n, i, x, y - (75 if n.startswith('dog20') and h < 450 else 0), h, *a, **k)
Ctx.spr = _spr   # the dog walks a little behind the hero: higher in the picture, free from the captions
LIFT = (18, 0, 75, 6, 0, 32, 0, 14)
def dogrun(c, x, y, h=190, d=.46, **k): i = int((c.t / d % 1) * 8); h *= 1.15; c.shadow(x, y - (75 if h < 450 else 0), h * 1.5); c.spr('dog20run', i, x, y - LIFT[i] * h / 393, h, shadow=False, **k)
def dogold(c, x, y, h=235, d=.85, **k): c.spr('dog20old', int((c.t / d % 1) * 8), x, y, h, sh_w=h * 1.6, **k)
def run_(c, n, x, y, h, **k): return c.walk(n, x, y, h, **k)
def rsteps(t0, t1, d=.62, g=.5): steps(t0, t1, d / 2, g)
# ---------- score ----------
DK = [(T(11), 1), (T(12), 2), (at(12, 'day', 1) - .05, 3), (at(12, 'day', 2) - .05, 4), (T(15), 20), (T(17), 90), (T(22), 180), (T(26), 240), (T(27), 301), (T(42), 365)]
def dayn(t): return [n for a, n in DK if t >= a][-1] if t >= DK[0][0] else 1
HON = [(T(12), T(13)), (T(15), T(16)), (T(17) + 1.9, T(18)), (T(22) + 1.9, T(23)), (T(29) + .5, at(29, 'you', 2) - .1)]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    n = dayn(t); you = 1 if t >= T(29) else 0; x, y = 1920 - 640, 36; box(c, x, y, 600, 150); label(c, f'DAY {n}', x + 140, y + 74, 60, YEL); label(c, 'BISCUIT', x + 375, y + 44, 36, (255, 180, 90)); label(c, str(n - you if t > at(12, 'wins') else 1), x + 530, y + 44, 48, (255, 180, 90)); label(c, 'YOU', x + 375, y + 106, 36, GRN); label(c, str(you), x + 530, y + 106, 48, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1, None, walk=(.62, 900))
def h0(c, t):
    u = U(t, 0, T(1)); c.move(u, (960, 600, 1.15), (960, 620, 1.0)); c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run', lerp(520, 640, u), G, 700); dogrun(c, lerp(1050, 1420, u), G, 220); c.fall('leaf', 30)
    c.text('YOU', 480, 180, 120, at(0, 'you') - .1, at(0, 'every') - .1); c.text('VS', 880, 180, 90, at(0, 'raced'), at(0, 'every') - .1, col=RED); c.text('YOUR DOG', 1330, 180, 120, at(0, 'dog') - .1, at(0, 'every') - .1, col=YEL); c.text('EVERY MORNING. 1 YEAR.', 960, 170, 110, at(0, 'every') - .05, None, col=YEL)
rsteps(0, T(1)); sfx(at(0, 'dog'), 'bark', 1.); sfx(at(0, 'every'), 'pop', .9)
@scene(1, 2, 'cut', walk=(.66, 700))
def h1(c, t):
    q = at(1, 'and') - .1
    if t < q: u = U(t, T(1), q); c.cam(960, 560, 1.0); c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run', 330, G, 600); dogrun(c, 1640, G - 40, 170); X0, X1, Y = 480, 1530, 330; cv2.line(c.cv, (X0, Y), (int(lerp(X0, X1, out3(u * 2))), Y), (40, 214, 255), 10, cv2.LINE_AA); c.text('100 YARDS', 1000, 230, 130, at(1, 'hundred') - .1, None, col=YEL)
    else: c.move(U(t, q, T(2)), (960, 800, 1.6), (960, 820, 1.9)); c.bg('sidepark'); c.tint = WARM; dogrun(c, 960, G - 20, 300, .62); c.text('NOT EVEN TRYING', 960, 200, 110, at(1, 'trying') - .4, None)
rsteps(T(1), T(2), .66); sfx(at(1, 'hundred'), 'pop', .8); sfx(at(1, 'trying'), 'bark', .7)
@scene(2, 3, 'whip')
def h2(c, t):
    q = at(2, 'finally') - .1; c.shake(q, 18, .4); c.move(U(t, T(2), T(3)), (1100, 560, 1.1), (1150, 540, 1.3)); c.bg('oak20'); c.tint = WARM; c.act('f20act', [(T(2), 7), (q, 1)], 1080, G - (70 * abs(math.sin((t - q) * 6)) if t > q else 0), 780); c.text('DAY 301', 480, 260, 150, at(2, 'day'), q, col=YEL, anim='slam'); c.text('YOU WIN!', 480, 280, 170, q, None, col=GRN, anim='slam'); confetti(c, q - 1)
sfx(at(2, 'day'), 'slam', .8); sfx(at(2, 'finally'), 'crowd:1.6', 1.); sfx(at(2, 'win'), 'reveal', 1.)
@scene(3, 4, 'cut')
def h3(c, t): c.move(U(t, T(3), T(4)), (1000, 560, 1.15), (1080, 460, 1.6)); c.bg('oak20', tint=(.55, .6, .8), dark=.15); c.tint = (.72, .74, .9); c.spr('f20act', 3, 1080, G, 780, **c.breathe()); c.text('WORST\nMORNING', 460, 300, 140, at(3, 'worst') - .1, None, col=RED)
sfx(T(3), 'low', 1.2)
@scene(4, 5, 'cut')
def h4(c, t):
    q = at(4, 'biscuit') - .15; c.move(U(t, T(4), T(5)), (960, 600, 1.0), (960, 640, 1.3)); c.bg('living20', blur=4); c.tint = WARM; c.glow(960, 700, 600, (255, 220, 150), .35); c.act('dog20act', [(T(4), 0), (q + .6, 2)], 960, G, 560, tint=None if t > q else (.03, .03, .05)); (c.text('?', 960, 640, 260, T(4) + .3, q, world=True) if t < q else None); c.flash(q, .25); c.text('BISCUIT', 960, 190, 190, q, None, col=YEL, anim='slam')
sfx(at(4, 'biscuit') - .1, 'slam', .8); sfx(at(4, 'biscuit') + .3, 'bark', 1.)
# ================= DAY 1 =================
@scene(5, 6, 'cut')
def d5(c, t):
    q = at(5, 'one') - .1; c.move(U(t, T(5), T(6)), (960, 640, 1.2), ((960, 640, 1.4) if t < q else (930, 520, 1.9))); c.bg('living20', blur=3); c.tint = WARM; c.act('dog20act', [(T(5), 0), (at(5, 'brown') - .1, 4), (q, 2), (at(5, 'stands') - .1, 0)], 960, G, 620)
    if t > q: X, Y = c.P(800, 470); cv2.arrowedLine(c.cv, (int(X - 330), int(Y - 120)), (int(X - 60), int(Y - 10)), (40, 214, 255), 16, cv2.LINE_AA, 0, .22); c.text('NEVER\nSTANDS UP', 330, 260, 90, q, None, col=YEL)
sfx(at(5, 'one'), 'pop', .9)
@scene(6, 7, 'cut')
def d6(c, t):
    a, b, d = at(6, 'you') - .1, at(6, 'doctor') - .2, at(6, 'you', 1) if False else at(6, 'bought') - .3; c.move(U(t, T(6), T(7)), (960, 600, 1.1), (960, 580, 1.25)); c.bg('living20'); c.tint = WARM; tr = at(6, 'get') - .1
    if t < tr: c.act('y20act', [(T(6), 5 if False else 7)], 900, G, 760); c.text('20', 1450, 330, 230, at(6, 'twenty') - .1, None, col=YEL)
    elif t < b: c.act('y20act', [(tr, 0)], 900, G, 800, amp=.016, sp=6); sweat(c, 1010, 420, 120); c.text('TIRED FROM\nSHOELACES', 1430, 300, 100, at(6, 'shoes') - .4, None, col=RED)
    elif t < d: c.act('y20act', [(b, 2)], 900, G, 800); c.text('DOCTOR:', 1420, 230, 80, b, None); c.text('MOVE MORE', 1420, 350, 120, at(6, 'move') - .1, None, col=GRN)
    else: k = back(U(t, d, d + .35)); c.shadow(1000, G, 900); pic(c, 'props20', 2, 1000, G + 10, 560, sy=k); c.text('SOFTER COUCH', 960, 190, 120, at(6, 'softer') - .1, None, col=YEL)
sfx(at(6, 'shoes'), 'pop', .8); sfx(at(6, 'move'), 'pop', .8); sfx(at(6, 'bought'), 'coin', .9)
@scene(7, 8, 'cut')
def d7(c, t):
    q, q2, q3 = at(7, 'biscuit') - .1, at(7, 'he') - .1, at(7, 'gone') - .35
    c.shake(at(7, 'breaks'), 14, .3)
    if t < q: c.move(U(t, T(7), q), (960, 560, 1.1), (1000, 500, 1.4)); c.bg('sidepark'); c.tint = WARM; c.spr('y20act', 1, 960, G, 760); c.text('SNAP!', 1450, 300, 150, at(7, 'breaks'), None, col=RED, rot=6)
    else:
        X = 1150 + (1700 * in2(U(t, q3, T(8))) if t > q3 else 0); c.move(U(t, q, q3), (960, 720, 1.25), (1060, 760, 1.5)); c.bg('sidepark'); c.tint = WARM; c.spr('y20act', 1, 560, G, 760)
        if t < q3: c.act('dog20act', [(q, 0), (q2, 5)], X, G, 420, flip=t > q2)
        else: dogrun(c, X, G, 240); c.speed(.25, 16)
        c.text('...', 1150, 330, 160, q2 + .3, q3)
sfx(at(7, 'breaks') - .05, 'snap', 1.2); sfx(at(7, 'gone') - .35, 'whoosh', 1.)
@scene(8, 9, 'whip', walk=(.6, 900, at(8, 'last') - .1, .5))
def d8(c, t):
    q = at(8, 'last') - .1
    if t < q: c.cam(960, 600, 1.15); c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run', 960, G, 740); c.speed(.25, 20)
    else: c.pan = 0; c.move(U(t, q, T(9)), (960, 720, 1.2), (960, 780, 1.45)); c.bg('sidepark'); c.tint = WARM; c.shake(q + .05, 14, .3); c.spr('y20act', 3, 960, G, 760, **c.breathe(.03, 9)); c.text('11 SECONDS', 960, 260, 150, at(8, 'eleven') - .1, None, col=RED, anim='slam')
rsteps(T(8), at(8, 'last'), .6, .7); sfx(at(8, 'last'), 'thud', 1.2)
@scene(9, 10, 'cut')
def d9(c, t):
    q = at(9, 'sitting') - .1; q2 = at(9, 'like') - .1; c.move(U(t, T(9), T(10)), (1000, 560, 1.0), (1220, 700, 1.55)); c.bg('oak20'); c.tint = WARM; c.act('dog20act', [(T(9), 0), (q2, 1), (at(9, 'watch') + .1, 0), (at(9, 'watch') + .45, 1)], 1180, G - 30, 330); c.text('1/2 MILE', 460, 260, 140, at(9, 'half') - .1, q2, col=YEL); c.fall('leaf', 26)
    if t > q2: X, Y = c.P(1085, G - 175); (c.fr(sheet('props20').fr[6], X, Y + 40, .24, world=False))
sfx(at(9, 'half'), 'pop', .8); every(at(9, 'like'), T(10), .4, 'knock', .5)
@scene(10, 11, 'cut')
def d10(c, t):
    q, q2 = at(10, 'a') - .1, at(10, 'with', 1) - .1; c.move(U(t, T(10), T(11)), (960, 640, 1.3), (960, 560, 1.7)); c.bg('oak20', blur=4); c.tint = WARM; c.act('dog20act', [(T(10), 2)], 960, G + 60, 640); c.text('PITY', 960, 170, 150, at(10, 'pity') - .1, q, col=YEL); c.text('A DOG.', 420, 300, 130, q, None); c.text('WITH PITY.', 1500, 300, 120, q2, None, col=RED)
words_sfx(10, ['pity', 'dog'])
@scene(11, 12, 'cut')
def d11(c, t):
    q, q2 = at(11, 'from') - .1, at(11, 'first') - .1
    if t < q: c.move(U(t, T(11), q), (960, 620, 1.15), (960, 660, 1.35)); c.bg('sidepark'); c.tint = WARM; c.act('y20act', [(T(11), 5)], 720, G, 760); c.act('dog20act', [(T(11), 0), (at(11, 'bet') - .1, 4), (at(11, 'every') - .1, 0)], 1230, G, 400); c.text('THE BET', 1430, 250, 130, at(11, 'bet') - .1, None, col=YEL, anim='slam')
    elif t < q2:
        c.cam(960, 540, 1); c.bg('sidepark', blur=18, dark=.35); u = ease(U(t, q + .1, q2 - .1)); y = lambda x: 640 + 60 * math.sin(x / 210); P = [(x, int(y(x))) for x in range(330, 1590, 12)]; n = max(2, int(len(P) * u)); cv2.polylines(c.cv, [np.array(P)], False, (60, 50, 50), 26, cv2.LINE_AA); cv2.polylines(c.cv, [np.array(P[:n])], False, (40, 214, 255), 18, cv2.LINE_AA); cv2.circle(c.cv, P[n - 1], 24, (255, 255, 255), -1, cv2.LINE_AA)
        c.text('DOOR', 330, 480, 90, q, None); c.text('OAK', 1590, 440, 110, at(11, 'oak') - .1, None, col=GRN)
    else: c.move(U(t, q2, T(12)), (960, 600, 1.0), (960, 640, 1.2)); c.bg('oak20', blur=8); c.shadow(960, 900, 700); pic(c, 'props20', 0, 960, 900, 460, rot=3 * math.sin(t * 3)); c.text('WINNER GETS THE BACON', 960, 190, 110, q2, None, col=YEL)
sfx(at(11, 'bet'), 'slam', .8); sfx(at(11, 'from'), 'whoosh', .6); sfx(at(11, 'bacon'), 'reveal', .8)
# ================= MONTH 1 =================
_dd = [T(12), at(12, 'day', 1) - .1, at(12, 'day', 2) - .1, at(12, 'you') - .1, T(13)]
@scene(12, 13, 'whip', walk=(.6, 900))
def m12(c, t):
    w = [at(12, 'biscuit', k) - .05 for k in range(3)]; c.cam(960, 600, 1.05)
    if t < _dd[3]: k = 0 if t < _dd[1] else 1 if t < _dd[2] else 2; c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run', 520 + 60 * k, G, 700); dogrun(c, 1500 - 60 * k, G, 220); c.text('BISCUIT WINS', 760, 180, 120, w[min(k, 1)], _dd[1] if k == 0 else _dd[2], col=YEL) if k < 2 else None
    elif t < w[2]:
        c.pan = 0; c.bg('sidepark'); c.tint = WARM; f = at(12, 'trip') - .05; c.shake(f + .2, 14, .3); c.spr('y20act', 6, lerp(640, 820, U(t, f, f + .5)), G, 740, rot=lerp(0, 22, U(t, f, f + .6))); X = 1130; b = 30 * abs(math.sin(t * 14)); pic(c, 'props20', 7, X, G - b, 260, rot=8 * math.sin(t * 25)); c.text('QUACK!', 1330, 560, 90, at(12, 'duck') - .05, None, col=YEL, world=True, rot=8)
    else: c.pan = 0; c.move(U(t, w[2], T(13)), (1100, 640, 1.2), (1180, 700, 1.4)); c.bg('oak20'); c.tint = WARM; c.act('dog20act', [(w[2], 3)], 1180, G, 400); c.text('BISCUIT WINS', 620, 200, 120, w[2], None, col=YEL)
rsteps(T(12), _dd[3], .6); [sfx(at(12, 'biscuit', _j), 'pop', .9) for _j in range(3)]; sfx(at(12, 'duck'), 'alarm', .5); sfx(at(12, 'trip') + .15, 'thud', 1.)
@scene(13, 14, 'cut')
def m13(c, t):
    c.move(U(t, T(13), T(14)), (960, 640, 1.1), (960, 660, 1.35)); c.bg('living20', blur=3); c.tint = WARM; c.act('dog20act', loop(T(13), T(14), [3, 4], .34), 1080, G, 560); n = min(6, int((t - T(13)) / .32))
    for i in range(n): pic(c, 'props20', 0, 480, G - i * 62, 150)
    c.text('SALARY', 1080, 190, 150, at(13, 'salary') - .1, None, col=YEL, anim='slam', rot=-4)
every(T(13) + .3, T(13) + 2.2, .32, 'click', .8); sfx(at(13, 'salary'), 'coin', 1.)
_RUN, _WLK = at(14, 'run', 2) - .1, at(14, 'walk', 1) - .1
@scene(14, 15, 'cut', walk=(.95, 0))
def m14(c, t):
    q = at(14, 'so') - .1; q2 = at(14, 'and') - .1; q3 = at(14, 'next') + .2; c.cam(960, 600, 1.05)
    if t < q: c.bg('sidepark'); c.tint = WARM; c.spr('y20act', 2, 960, G, 760, **c.breathe(.02, 8)); sweat(c, 1080, 420, 130); c.text("CAN'T RUN IT", 960, 190, 120, T(14) + .1, None, col=RED)
    else:
        r = t < q2 or _RUN <= t < _WLK; v = 780 if r else 330; a = (q, q2, _RUN, _WLK); off = 780 * (min(t, q2) - q) + 330 * max(0, min(t, _RUN) - q2) + 780 * max(0, min(t, _WLK) - _RUN) + 330 * max(0, t - _WLK); c.pan = (off % 2400) - 1200 if False else off - 900; c.cyc = .62 if r else .95; c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run' if r else 'y20walk', 1080, G, 720); c.text('RUN' if r else 'WALK', 480, 250, 190, a[[k for k in range(4) if t >= a[k]][-1]], None, col=GRN if r else YEL)
for _q in (at(14, 'so'), at(14, 'and'), _RUN, _WLK): sfx(_q, 'pop', .8)
rsteps(at(14, 'so'), at(14, 'and'), .62); rsteps(at(14, 'and'), T(15), .9, .4)
card(T(15), 'DAY 20', '2 POSTS RUN, 1 WALK', 1.7)
@scene(15, 16, 'whip', walk=(.62, 820))
def m15(c, t):
    q = at(15, 'your') - .1; c.move(U(t, T(15), T(16)), (960, 600, 1.05), (960, 560, 1.25)); c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run', 960, G, 740); (dogrun(c, 1700, G - 40, 190) if t < q else None); (c.glow(980, 560, 170, (90, 200, 255), .55 + .25 * math.sin(t * 6)) if t > q else None); c.text('LUNGS: NOT\nON FIRE', 440, 300, 100, at(15, 'stop') - .1, None, col=GRN)
rsteps(T(15), T(16)); sfx(at(15, 'stop'), 'reveal', .7)
@scene(16, 17, 'cut')
def m16(c, t):
    q, q2, q3 = at(16, 'intervals') - .1, at(16, 'your') - .1, at(16, 'and') - .1; c.move(U(t, T(16), T(17)), (960, 600, 1.1), (960, 660, 1.4))
    if t < q: c.cyc = .62; c.pan = 700 * (t - T(16)); c.bg('sidepark'); c.tint = WARM; run_(c, 'y20run', 960, G, 740); c.text('?', 1250, 330, 200, T(16) + .3, None, col=YEL)
    elif t < q2: c.bg('sidepark', blur=16, dark=.45); c.text('INTERVALS', 960, 260, 200, q, None, col=YEL, anim='slam'); n = 8; [cv2.rectangle(c.cv, (330 + i * 160, 780 - (260 if i % 2 == 0 else 110)), (330 + i * 160 + 140, 780), (90, 255, 110) if i % 2 == 0 else (40, 214, 255), -1) for i in range(n) if t > q + .1 + i * .09]
    else: c.bg('oak20', blur=5); c.tint = WARM; c.act('dog20act', [(q2, 0), (q3, 1), (q3 + .7, 0)], 960, G, 600); c.text('COACH', 960, 170, 150, q2, None, col=YEL); c.text('*says nothing*', 1480, 420, 70, q3 + .3, None, anim='fade')
sfx(at(16, 'intervals'), 'slam', 1.); every(at(16, 'intervals') + .05, at(16, 'intervals') + .8, .09, 'click', .6); sfx(at(16, 'your'), 'whistle', .8)
# ================= MONTH 3 =================
card(T(17), 'DAY 90', 'NO STOPS')
@scene(17, 18, 'whip', walk=(.6, 950, at(17, 'you', 1) - .15, .5))
def n17(c, t):
    q = at(17, 'you', 1) - .15
    if t < q: c.move(U(t, T(17), q), (960, 600, 1.05), (960, 600, 1.2)); c.bg('sidepark', tint=(.95, 1.04, .95)); run_(c, 'f20run', 960, G, 740)
    else: c.pan = 0; c.move(U(t, q, T(18)), (1080, 560, 1.15), (1080, 520, 1.35)); c.bg('oak20'); c.tint = WARM; c.act('f20act', [(q, 1)], 1050, G - 60 * abs(math.sin((t - q) * 6)), 760); c.text('CHAMPION!', 470, 280, 130, at(17, 'champion') - .15, None, col=YEL, rot=-5)
rsteps(T(17), at(17, 'you', 1), .6); sfx(at(17, 'champion'), 'crowd:1.4', .9)
@scene(18, 19, 'cut')
def n18(c, t):
    q, q2 = at(18, 'he') - .1, at(18, "he's") - .1; c.move(U(t, T(18), T(19)), (1150, 660, 1.3), (1150, 740, 1.7)); c.bg('oak20'); c.tint = WARM; c.act('dog20act', [(T(18), 0), (q, 4), (q2, 0), (q2 + .5, 2)], 1230, G, 420); (pic(c, 'props20', 0, 990, G - 80, 80) if t > q2 else None); c.text('ALREADY\nHERE', 440, 280, 110, at(18, 'already') - .1, q, col=YEL); c.text('YOUR BACON?', 480, 260, 110, q2, None, col=RED)
sfx(at(18, 'already'), 'pop', .8); sfx(at(18, "he's"), 'pop', .8)
@scene(19, 20, 'cut', walk=(.62, 900, at(19, 'you') - .1, .5))
def n19(c, t):
    q, q2, q3 = at(19, "you're") - .1, at(19, 'your') - .1, at(19, 'you') - .1
    if t < q3:
        c.move(U(t, T(19), q3), (960, 600, 1.1), (960, 540, 1.35)); c.bg('sidepark', dark=.2 if t > q2 else 0); run_(c, 'f20run', 960, G, 760); c.text('NOT DYING', 440, 280, 120, q, q2, col=GRN)
        if t > q2:
            c.glow(985, 480, 120 + 50 * abs(math.sin(t * 5)), (255, 60, 80), .95); lay = []; r = U(t, q2, q3)
            for i in range(90): k = i / 89; ph = (k * 6 + t * 1.2) % 1; lay.append((int(140 + 620 * k), int(330 - (110 * math.exp(-((ph - .5) / .05) ** 2)) + 40 * math.exp(-((ph - .6) / .04) ** 2))))
            cv2.polylines(c.cv, [np.array(lay)], False, (64, 52, 255), 9, cv2.LINE_AA); c.text('RESTING HEART: DOWN', 450, 460, 68, q2 + .3, None, col=GRN)
    else: c.pan = 0; c.move(U(t, q3, T(20)), (900, 700, 1.2), (900, 720, 1.4)); c.bg('living20', tint=(.4, .45, .75)); c.tint = (.65, .68, .95); c.shadow(900, G, 900); pic(c, 'props20', 2, 900, G + 10, 520); c.spr('y20act', 3, 900, G - 190, 640) if False else c.spr('f20act', 5, 900, G - 130, 620, **c.breathe(.02, 2)); [c.text('Z', 1110 + 90 * ((t * .5 + i / 3) % 1), 560 - 200 * ((t * .5 + i / 3) % 1), 100, alpha=math.sin(((t * .5 + i / 3) % 1) * 3.14), world=True) for i in range(3)]
every(at(19, 'your'), at(19, 'you'), .75, 'heart', 1.); sfx(at(19, "you're"), 'pop', .8)
def bench(c, t, seq, x=560, h=600): c.act('man20', seq, x, G - 10, h, sh_w=700)
@scene(20, 21, 'cut')
def n20(c, t):
    q = at(20, "he's") - .1; c.bg('sidepark')
    if t < q: c.cam(960, 600, 1.05); c.bg('sidepark'); c.tint = WARM; c.cyc = .6; bench(c, t, [(T(20), 0), (T(20) + 1, 4)], 700, 560); X = lerp(-300, 2200, U(t, T(20) + .2, q + .2)); run_(c, 'f20run', X, G + 30, 700); dogrun(c, X + 520, G + 20, 210)
    else: c.move(U(t, q, T(21)), (760, 640, 1.4), (740, 560, 1.75)); c.bg('sidepark'); c.tint = WARM; bench(c, t, [(q, 2), (q + .9, 3)], 700, 700); say(c, "HE'S FASTER\nTHAN YOU, SON.", 1480, 280, q, None, col=(120, 90, 60), size=64)
rsteps(T(20), at(20, "he's"), .6)
@scene(21, 22, 'cut')
def n21(c, t):
    a, b = at(21, 'but') - .1, at(21, 'and') - .1; c.cyc = .6; c.cam(960, 620, 1.12); c.bg('sidepark'); c.tint = WARM
    if t < a: bench(c, t, [(T(21), 4)], 560); run_(c, 'f20run', lerp(760, 1750, U(t, T(21), a)), G + 30, 720); c.text('*PANT PANT*', 1150, 200, 90, T(21) + .3, None, rot=-5)
    elif t < b: bench(c, t, [(a, 1)], 560); run_(c, 'f20run', lerp(560, 1650, U(t, a, b)), G + 30, 720); say(c, 'HI!', 1100, 190, at(21, 'answer', 1) - .1, None, size=90)
    else: c.move(U(t, b, T(22)), (900, 620, 1.12), (820, 600, 1.35)); c.bg('sidepark'); bench(c, t, loop(b, T(22), [3, 6, 2, 3], .7), 560); c.act('f20act', [(b, 7), (b + .7, 3), (b + 1.4, 7)], 1130, G + 10, 760); c.spr('dog20act', 7, 1500, G + 10, 520)
rsteps(T(21), at(21, 'and'), .6); sfx(at(21, 'answer', 1), 'pop', .9)
# ================= MONTH 6 =================
card(T(22), 'DAY 180', 'THE TAIL')
@scene(22, 23, 'whip', walk=(.56, 1050))
def x22(c, t): u = U(t, T(22), T(23)); c.move(u, (1000, 600, 1.05), (1150, 700, 1.4)); c.bg('sidepark', tint=(1, 1.05, .95)); run_(c, 'f20run', lerp(520, 760, u), G, 740); dogrun(c, 1420, G, 230); X, Y = c.P(1290, G - 180); cv2.circle(c.cv, (int(X), int(Y)), int(90 * c.z), (40, 214, 255), 9, cv2.LINE_AA) if t > at(22, 'tail') - .1 else None; c.speed(.18, 14)
rsteps(T(22), T(24), .56); sfx(at(22, 'tail'), 'reveal', .8)
@scene(23, 24, 'cut', walk=(.52, 1150))
def x23(c, t):
    a, b, d = T(23), at(23, 'thirty') - .15, at(23, 'ten') - .1; gap = lerp(1000, 640, ease(U(t, a, a + .6))) if t < b else lerp(640, 460, ease(U(t, b, b + .4))) if t < d else lerp(460, 330, ease(U(t, d, d + .4))); c.cam(960, 610, 1.1); c.bg('sidepark', tint=(1, 1.05, .95)); X = 960 - gap / 2; run_(c, 'f20run', X, G, 740); dogrun(c, X + gap + 60, G, 230, .42); c.text(f"{50 if t < b else 30 if t < d else 10} YARDS", 1290, 200, 160, a if t < b else b if t < d else d, None, col=YEL if t < d else GRN, anim='slam'); c.speed(.22, 18)
for _w in ('fifty', 'thirty', 'ten'): sfx(at(23, _w), 'knock', 1.)
@scene(24, 25, 'cut')
def x24(c, t):
    a, b, d = T(24), at(24, 'you', 1) - .1, at(24, 'you', 2) - .1; e = at(24, 'because') - .1; c.move(U(t, a, T(25)), (960, 560, 1.05), (960, 560, 1.2)); 
    if t < b: c.bg('sidepark', blur=14, dark=.3); c.glow(960, 560, 600, (255, 120, 100), .35); c.shadow(960, 830, 800); pic(c, 'props20b', 0, 960, 840, 520, rot=3 * math.sin(t * 3)); c.text('REAL SHOES', 960, 190, 130, a + .1, None, col=YEL)
    elif t < d: c.bg('kit20', tint=(1.5, 1.4, 1.3)); c.act('f20act', [(b, 7)], 700, G, 780); c.text('REAL\nBREAKFAST', 1380, 280, 130, b, None, col=YEL); pic(c, 'props20b', 1, 1380, 860, 330)
    elif t < e: c.bg('bed23', tint=(.7, .75, 1)); c.act('f20act', [(d, 5)], 960, G, 700, tint=(.7, .74, .95)); c.text('EARLY BED', 1400, 280, 130, d, None, col=YEL)
    else: c.bg('living20'); c.tint = WARM; c.act('dog20act', [(e, 6), (e + .35, 0), (e + .7, 6), (e + 1.05, 0)], 960, G, 560); c.text('NO EXCUSES', 960, 180, 130, at(24, 'excuses') - .3, None, col=RED)
sfx(T(24) + .1, 'pop', .8); sfx(at(24, 'you', 1), 'pop', .8); sfx(at(24, 'you', 2), 'pop', .8); sfx(at(24, 'because'), 'bark', 1.); sfx(at(24, 'because') + .7, 'bark', .9)
@scene(25, 26, 'cut')
def x25(c, t): c.move(U(t, T(25), T(26)), (960, 640, 1.2), (960, 680, 1.35)); c.bg('living20', tint=(.8, .8, .78), dark=.1); c.shadow(960, G, 900); pic(c, 'props20', 2, 960, G + 10, 560, tint=(.75, .74, .7)); c.fall('mote', 50); c.text('*dust*', 960, 230, 90, T(25) + .3, None, anim='fade')
sfx(T(25), 'cough', .5)
card(T(26), 'DAY 240', 'SO CLOSE')
_no = at(26, 'nose') - .15
@scene(26, 27, 'whip')
def x26(c, t):
    q = at(26, 'you', 1) - .1
    if t < _no: c.cyc = .5; c.pan = 1200 * (t - T(26)) - 1500; c.cam(960, 640, 1.2); c.bg('sidepark'); c.tint = WARM; run_(c, 'f20run', 900, G, 740); dogrun(c, 1130, G + 30, 230, .4); c.speed(.3, 24)
    elif t < q: c.cam(1100, 640, 1.22); c.bg('oak20', tint=(.9, .9, .9)); c.spr('f20run', 3, 960, G, 760); c.spr('dog20run', 2, 1290, G - 40, 240); X = int(c.P(1420, 0)[0]); cv2.line(c.cv, (X, 0), (X, H), (64, 52, 255), 12); c.text('PHOTO FINISH', 960, 160, 110, _no, None, col=YEL); c.text('1 NOSE', 1560, 420, 90, _no + .3, None, col=RED); c.flash(_no, .3)
    else: c.move(U(t, q, T(27)), (960, 640, 1.2), (960, 660, 1.4)); c.bg('living20'); c.tint = WARM; c.act('f20act', [(q, 4), (q + .8, 7), (q + 1.5, 4)], 700, G, 740); c.act('dog20act', [(q, 0), (q + 1, 7)], 1280, G, 420); say(c, 'THAT WAS\nMY NOSE!', 1280, 260, q + .3, None)
rsteps(T(26), _no, .5, .7); sfx(_no, 'click', 1.6); sfx(_no + .05, 'slam', .6)
# ================= DAY 301 =================
card(T(27), 'DAY 301', 'FROST')
_go = at(27, 'three', 1) - .1
@scene(27, 28, 'whip')
def z27(c, t):
    q = _go; c.bg('sidepark'); CT = (.86, .95, 1.14); u = U(t, T(27), T(28)); c.move(u, (960, 640, 1.1), (960, 700, 1.4)); c.bg('sidepark', tint=CT); c.tint = (.92, .97, 1.08); c.spr('f20run', 1, 720, G, 760, shadow=True) if t > q else c.act('f20act', [(T(27), 7)], 720, G, 760); c.act('dog20act', [(T(27), 0), (q, 5)], 1180, G, 420, flip=True); c.fall('snow', 26)
    for w, n in (('three', 1), ('two', 0), ('one', 1)):
        z = at(27, w, n) - .08; c.text(w[0].upper() if False else dict(three='3', two='2', one='1')[w], 960, 300, 320, z, z + .5, col=YEL, anim='slam')
for _w, _n in (('three', 1), ('two', 0), ('one', 1)): sfx(at(27, _w, _n), 'knock', 1.3)
@scene(28, 29, 'whip', walk=(.44, 0))
def z28(c, t):
    q, q2 = at(28, 'you') - .1, at(28, 'you', 2) - .1; q1 = at(28, 'you', 1) - .1; a = t - T(28); c.cam(960, 600, 1.0 if t < q1 else 1.25); c.scroll('sidepark', a * 2300, blur=41, y0=.4) if t < q1 else (c.scroll('sidepark', a * 2300, blur=61, y0=.4)); c.tint = (.95, .98, 1.05); run_(c, 'f20run', 960, G, 780); c.speed(.35, 34)
    for i in range(3): X = 2300 - ((a * 2600 + i * 900) % 2800); (pic(c, 'props20', 3, X, G - 20, 820, alpha=.75) if t < q1 else None)
    c.text('NO PAWS?', 420, 280, 120, q1 + .3, q2, col=YEL); c.text('...', 420, 280, 190, q2 + .5, None)
rsteps(T(28), T(29), .44, .8); every(T(28) + .2, at(28, 'you', 1), .34, 'whoosh', .35); sfx(at(28, 'you', 2), 'low', .8)
_fi = at(29, 'first') - .1
@scene(29, 30, 'cut')
def z29(c, t):
    q, q2 = at(29, 'you', 1) - .1, at(29, 'you', 2) - .1; c.shake(_fi, 22, .5); c.move(U(t, T(29), T(30)), (1150, 560, 1.15), (1080, 560, 1.0)); c.bg('oak20'); c.tint = WARM
    if t < _fi: c.spr('f20run', 4, lerp(700, 1200, out3(U(t, T(29), _fi))), G - 20, 760)
    else: c.act('f20act', [(_fi, 7), (q, 1)], 1150, G - 20 - (80 * abs(math.sin((t - q) * 6.5)) if t > q else 0), 760); c.radial(1150, 560, .2)
    c.text('FIRST!', 460, 270, 190, _fi, q2, col=GRN, anim='slam')
    if t > q2:
        for i in range(5): k = U(t, q2 + .3 + i * .12, q2 + 2.4 + i * .12); (pic(c, 'props20', 7, lerp(560 + i * 60, -200, k), lerp(900, 80 - i * 40, k), 130, rot=-14 + 12 * math.sin(t * 26 + i)) if 0 < k < 1 else None)
        c.text('AAAAAH!', 1150, 130, 120, q2, None, col=YEL, rot=3 * math.sin(t * 30))
sfx(_fi, 'boom', 1.); sfx(at(29, 'you', 1), 'crowd:2.6', 1.); every(at(29, 'ducks') - .3, at(29, 'ducks') + .9, .2, 'bark', .25)
@scene(30, 31, 'cut')
def z30(c, t): c.move(U(t, T(30), T(31)), (1100, 540, 1.3), (1120, 420, 1.7)); c.bg('oak20', tint=(.85, .86, .92)); c.act('f20act', [(T(30), 7), (at(30, 'turn') - .1, 2), (at(30, 'around') + .15, 3)], 1130, G, 760, flip=True)
sfx(T(30), 'low', 1.)
@scene(31, 32, 'cut')
def z31(c, t):
    q = at(31, 'and') - .1; u = U(t, T(31), T(32)); SD = (.84, .86, .96)
    if t < q: c.cam(960, 600, lerp(1.0, 1.15, u)); c.bg('sidepark', tint=SD); c.tint = SD; dogold(c, lerp(250, 700, u), G - 60, 170, .8); c.text('FAR BEHIND', 1300, 240, 110, at(31, 'far') - .1, at(31, "he's", 1) - .1)
    else: c.move(U(t, q, T(32)), (700, 840, 1.9), (780, 860, 2.2)); c.bg('sidepark', tint=SD); c.tint = SD; dogold(c, lerp(560, 860, U(t, q, T(32))), G, 260, 1.05); c.glow(lerp(440, 740, U(t, q, T(32))), G - 125, 90, (255, 60, 70), .7 + .2 * math.sin(t * 7))
every(T(31), T(32), .3, 'step', .22)
@scene(32, 33, 'cut')
def z32(c, t):
    q, q2 = at(32, 'he', 1) - .1, at(32, 'and') - .1; c.move(U(t, T(32), T(33)), (1050, 660, 1.2), (1060, 760, 1.8)); c.bg('oak20', tint=(.9, .9, .95)); c.tint = (.95, .94, .96); c.act('f20act', [(T(32), 3), (q2, 4)], 760, G, 720)
    if t < q: dogold(c, lerp(80, 1090, U(t, T(32), q)) if False else lerp(900, 1130, U(t, T(32), q)), G + 10, 240)
    else: c.act('dog20oact', [(q, 0), (q2, 2), (at(32, 'like') - .1, 1)], 1180, G + 10, 330, flip=True)
    say(c, 'GOOD JOB.', 1320, 200, at(32, 'good') - .1, None, col=(150, 100, 60))
sfx(at(32, 'good'), 'pop', .6)
@scene(33, 34, 'cut')
def z33(c, t):
    q = at(33, 'you') - .1; q2 = at(33, 'he', 1) - .1; c.move(U(t, T(33), T(34)), (760, 620, 1.3), (740, 520, 1.9)); c.bg('sidepark', tint=(.85, .86, .94), blur=2); c.tint = (.92, .9, .94); bench(c, t, [(T(33), 5), (q - .3, 4), (q, 6), (q2, 5)], 720, 700); say(c, "YOU DIDN'T GET FASTER.", 1300, 180, q, q2, col=(120, 90, 60)); c.text('HE GOT\nOLDER.', 1420, 330, 150, q2, None, col=RED)
sfx(at(33, 'he', 1), 'low', 1.1)
@scene(34, 35, 'cut')
def z34(c, t):
    q, q2 = at(34, 'you') - .1, at(34, 'grey') - .1; SD = (.8, .8, .9)
    if t < q: c.move(U(t, T(34), q), (960, 660, 1.4), (960, 640, 1.6)); c.bg('oak20', blur=5, tint=SD); c.spr('dog20oact', 0, 960, G, 560); c.text('11 YEARS', 1440, 300, 130, at(34, 'eleven') - .1, None, col=YEL)
    elif t < q2: c.move(U(t, q, q2), (960, 560, 1.1), (960, 560, 1.3)); c.bg('living20', blur=12, dark=.3); pic(c, 'props20', 4, 960, 900, 640, rot=2 * math.sin(t * 2)); c.glow(960, 560, 700, (255, 220, 150), .2)
    else: u = U(t, q2, T(35)); c.move(u, (980, 640, 1.9), (990, 600, 2.7)); c.bg('oak20', blur=8, tint=SD); c.spr('dog20oact', 1, 960, G + 40, 640); c.text('WHEN?', 420, 300, 150, at(34, 'when') - .1, None)
sfx(at(34, 'you'), 'paper', 1.); sfx(at(34, 'when'), 'low', .8)
@scene(35, 36, 'cut')
def z35(c, t):
    q = at(35, "he's") - .1; c.move(U(t, T(35), T(36)), (960, 640, 1.2), (960, 660, 1.6)); c.bg('oak20', tint=(1.0, .92, .84)); c.tint = WARM; c.act('dog20oact', [(T(35), 0), (q, 1)], 960, G, 480); c.fall('leaf', 20); c.text('SINCE SUMMER', 960, 190, 110, at(35, 'since') - .1, q); c.text("SO YOU DON'T STOP", 960, 190, 120, at(35, 'making') - .1, None, col=YEL)
sfx(at(35, 'making'), 'reveal', .6)
# ================= WINTER =================
@scene(36, 37, 'cut')
def w36(c, t): c.move(U(t, T(36), T(37)), (960, 660, 1.15), (960, 720, 1.5)); c.bg('kit20'); c.tint = (.95, .85, .75); c.act('f20hug', [(T(36), 0), (T(36) + .9, 1), (T(36) + 1.8, 2), (T(36) + 2.6, 4)], 940, G - 10, 640, sh_w=700); c.glow(960, 250, 700, (255, 200, 110), .22)
@scene(37, 38, 'cut')
def w37(c, t):
    q, q2 = at(37, 'but') - .1, at(37, 'waiting') - .1; c.bg('oak20')
    if t < q: c.cyc = .62; c.pan = 700 * (t - T(37)) - 900; c.cam(960, 600, 1.05); c.bg('sidepark', tint=(1.05, .95, .8)); c.tint = WARM; run_(c, 'y20run', 620, G, 700); dogrun(c, 1330, G, 210); c.text('CHASING THE DOG', 960, 180, 110, at(37, 'chasing') - .1, None, col=YEL)
    else:
        c.move(U(t, q, T(38)), (1060, 620, 1.05), (1120, 660, 1.4)); c.bg('oak20', tint=(1.05, .95, .85)); c.tint = WARM; c.act('dog20act', [(q, 0)], 1330, G - 30, 330); u = U(t, q2, T(38)); k = U(t, at(37, 'become') - .2, at(37, 'become') + .3)
        if k < 1: c.spr('y20act', 5, 820, G, 720, alpha=1 - k)
        if k > 0: c.spr('f20act', 7, 820, G, 740, alpha=k); c.glow(820, 620, 480, (255, 230, 160), .7 * (1 - abs(2 * k - 1)))
        c.text('HE WAS WAITING', 520, 170, 104, at(37, 'waited') - .1, None, col=YEL)
rsteps(T(37), at(37, 'but'), .62, .3); sfx(at(37, 'become'), 'magic', .8)
@scene(38, 39, 'cut')
def w38(c, t): c.move(U(t, T(38), T(39)), (960, 560, 1.2), (960, 460, 1.6)); c.bg('sidepark', blur=3); c.act('f20act', [(T(38), 3), (T(38) + .5, 7)], 1150, G, 800); c.text('NEW\nRULES', 480, 300, 180, at(38, 'change') - .1, None, col=YEL, anim='slam')
sfx(at(38, 'change'), 'slam', .9)
_a39 = [T(39), at(39, 'stop') - .1, at(39, 'until') - .1, at(39, 'and', 2) - .1, T(40)]
@scene(39, 40, 'whip')
def w39(c, t):
    a = _a39; WT = (1.0, .96, .9); c.cam(960, 610, 1.08); LX = 1330
    if t < a[1]: c.pan = 850 * (t - a[1]); c.cyc = .6; c.bg('sidepark', tint=WT); run_(c, 'f20run', 1130, G, 740)
    elif t < a[3]:
        c.bg('sidepark', tint=WT); c.act('f20act', [(a[1], 7), (a[1] + .5, 3), (a[2], 4)], 1130, G, 740, flip=True); X = lerp(-150, 700, U(t, a[1] + .3, a[3] - .5)); dogold(c, X, G + 20, 230, .8); c.text('WAIT.', 520, 230, 170, at(39, 'wait') - .1, a[2], col=YEL)
    else: c.pan = 260 * (t - a[3]); c.cyc = 1.0; c.bg('sidepark', tint=WT); run_(c, 'f20walk', 800, G, 740); dogold(c, 1160, G + 20, 230, .8); c.text('TOGETHER', 960, 190, 150, at(39, 'together') - .1, None, col=GRN)
    c.fall('leaf', 20)
rsteps(T(39), _a39[1], .6); sfx(at(39, 'wait'), 'pop', .8); steps(_a39[3], T(40), .5, .4); sfx(at(39, 'together'), 'reveal', .9)
@scene(40, 41, 'cut')
def w40(c, t):
    a, b, d = at(40, 'warm') - .1, at(40, 'and') - .1, at(40, 'biscuit') - .1; c.move(U(t, T(40), T(41)), (960, 640, 1.15), (960, 660, 1.4)); c.bg('living20'); c.tint = WARM
    if t < b: c.act('dog20oact', [(T(40), 0), (a, 4), (a + .5, 5)], 860, G, 500)
    else: c.act('dog20oact', [(b, 6)], 860, G, 540)
    for w, s, q, col in (('short', 'SHORT WALKS', at(40, 'short') - .1, WHT), ('warm', 'WARM COAT', a, YEL), ('no', 'NO BACON', at(40, 'no') - .1, RED)): c.text(s, 1500, 250 + 130 * ('short', 'warm', 'no').index(w), 92, q, None, col=col)
words_sfx(40, ['short', 'warm', 'no']); sfx(at(40, 'badly'), 'low', .7)
@scene(41, 42, 'cut', walk=(1.0, 0))
def w41(c, t): u = U(t, T(41), T(42)); c.move(u, (960, 600, 1.0), (1150, 620, 1.2)); c.bg('oak20', tint=(1.05, .92, .84)); c.tint = WARM; run_(c, 'f20walk', lerp(560, 1010, u), G, 740); dogold(c, lerp(820, 1270, u), G + 20, 230, .8); c.fall('leaf', 26); c.text('SAME TIME', 460, 200, 130, at(41, 'same') - .1, None, col=GRN)
steps(T(41), T(42), .5, .35); sfx(at(41, 'same'), 'reveal', .8)
# ================= DAY 365 =================
card(T(42), 'DAY 365', 'KNEE-DEEP SNOW')
SN = (.96, .95, 1.06)
@scene(42, 43, 'whip')
def y42(c, t):
    a, b = at(42, 'biscuit') - .1, at(42, 'he') - .1; c.bg('sideparksnow')
    if t < a: c.pan = 200 * (t - T(42)) - 500; c.cyc = 1.1; c.cam(960, 610, 1.08); c.bg('sideparksnow'); c.tint = SN; run_(c, 'w20walk', 760, G, 740); c.spr('dog20oact', 4, 1180, G + 10 - 8 * abs(math.sin(t * 7)), 330, flip=True)
    elif t < b: c.move(U(t, a, b), (960, 700, 1.2), (1100, 760, 1.5)); c.bg('sideparksnow'); c.tint = SN; c.spr('w20act', 0, 700, G, 760) if False else c.spr('w20walk', 2, 760, G, 740); c.spr('dog20oact', 5, 1180, G + 10, 360, flip=True); c.text('STOP', 1450, 300, 130, at(42, 'stops') - .1, None, col=RED)
    else: c.move(U(t, b, T(43)), (1000, 560, 1.0), (1000, 560, 1.1)); c.bg('oaksnow20'); c.tint = SN; c.spr('dog20oact', 5, 560, G, 320, flip=True); c.text("HE CAN'T", 560, 330, 140, at(42, "can't") - .1, None, col=RED)
    c.fall('snow', 80)
steps(T(42), at(42, 'biscuit'), .55, .8, 'snowstep'); sfx(at(42, 'stops'), 'low', .8)
@scene(43, 44, 'cut')
def y43(c, t):
    q = at(43, 'twenty') - .1; q2 = at(43, 'a') - .1; c.move(U(t, T(43), T(44)), (960, 640, 1.1), (1000, 680, 1.4)); c.bg('sideparksnow'); c.tint = SN; c.act('w20act', [(T(43), 0), (q, 1)], 820, G, 800); c.fall('snow', 80); c.text('26 POUNDS', 1420, 230, 120, q, q2, col=YEL); c.text('A YEAR AGO:\n1 LAMP POST', 1420, 260, 96, at(43, 'year') - .2, None)
sfx(at(43, 'twenty'), 'pop', .8)
@scene(44, 45, 'cut')
def y44(c, t):
    q, q2 = at(44, 'you', 1) - .1, at(44, 'and') - .1; c.bg('sideparksnow')
    if t < q2: c.move(U(t, T(44), q2), (960, 620, 1.15), (960, 560, 1.5)); c.bg('sideparksnow'); c.tint = SN; c.act('w20act', [(T(44), 2), (q, 3), (q + .7, 4)], 900, G, 800)
    else: c.cyc = .56; c.pan = 900 * (t - q2) - 600; c.cam(960, 600, 1.15); c.bg('sideparksnow'); c.tint = SN; run_(c, 'w20run', 900, G, 780); c.text('RUN!', 1440, 260, 190, at(44, 'run') - .1, None, col=GRN, anim='slam')
    c.fall('snow', 80)
sfx(at(44, 'you', 1) + .5, 'riser', .7); sfx(at(44, 'run') - .05, 'boom', 1.)
@scene(45, 46, 'cut', walk=(.5, 0))
def y45(c, t): a = t - T(45); q = at(45, 'his') - .1; c.cam(960, 560 if t < q else 420, 1); c.scroll('sideparksnow', a * 1900 + 300, blur=31, y0=.4); c.tint = SN; h = 800 if t < q else 1250; run_(c, 'w20run', 900 if t < q else 840, G if t < q else G + 330, h); c.speed(.3, 26); c.fall('snow', 90, 2.); c.text('DAY 301 MODE', 960, 170, 110, at(45, 'three') - .1, q, col=YEL); c.text('EVEN THE\nBAD EAR', 1480, 300, 110, at(45, 'even') - .1, None, col=YEL)
steps(at(44, 'run'), T(46), .26, .9, 'snowstep')
@scene(46, 47, 'cut')
def y46(c, t):
    q, q2 = at(46, 'you') - .1, at(46, 'touches') - .15; c.move(U(t, T(46), T(47)), (1000, 560, 1.05), (1200, 520, 1.65)); c.bg('oaksnow20'); c.tint = SN
    if t < q: c.cyc = .5; run_(c, 'w20run', lerp(200, 930, U(t, T(46), q)), G, 760)
    else: c.spr('w20act', 5, lerp(985, 1075, ease(U(t, q2 - .35, q2))), G, 760, **c.breathe())
    c.fall('snow', 80); c.flash(q2, .25, a=.6); (c.glow(1385, 430, 160, (255, 230, 150), .8) if t > q2 else None)
steps(T(46), at(46, 'you'), .26, .8, 'snowstep'); sfx(at(46, 'touches') - .1, 'ding', 1.3)
@scene(47, 48, 'whip')
def y47(c, t): c.move(U(t, T(47), T(48)), (960, 560, 1.1), (960, 520, 1.3)); c.bg('oaksnow20'); c.tint = SN; c.act('w20act', [(T(47), 6), (T(47) + .5, 7)], 960, G + 40, 690); c.text('BISCUIT WINS', 960, 130, 160, T(47) + .05, None, col=YEL, anim='slam'); confetti(c, T(47) - 1.2, 160)
sfx(T(47) + .1, 'boom', .9); sfx(T(47) + .1, 'crowd:3', 1.); sfx(T(47) + .5, 'bark', .9)
@scene(48, 49, 'cut')
def y48(c, t): q = at(48, "that's") - .1; c.move(U(t, T(48), T(49)), (760, 620, 1.35), (740, 540, 1.75)); c.bg('sideparksnow', blur=2); c.tint = SN; bench(c, t, [(T(48), 7), (q, 6), (q + 1.1, 3)], 720, 700); c.fall('snow', 70); c.text('BEST RACE\nEVER', 1500, 280, 110, at(48, 'best') - .1, None, col=YEL)
# ================= HONEST =================
@scene(49, 50, 'whip', walk=(.6, 900))
def e49(c, t):
    q = at(49, 'you') - .1; q2 = at(49, 'they') - .1; c.bg('sidepark')
    if t < q2:
        c.cam(960, 610, 1.08); c.bg('sidepark'); run_(c, 'f20run', 560, G, 740); k = U(t, q + .4, q + 1.3); dogrun(c, lerp(-400, 1450, out3(k)) if k > 0 else -600, G + 30, 240, .36); (c.speed(.3, 20) if 0 < k < 1 else None); c.text('HONEST PART', 1280, 180, 130, at(49, 'honest') - .05, q, col=YEL); c.text("DOGS ARE\nFASTER.", 1280, 260, 130, at(49, 'outrun') - .1, None, col=RED)
    else: c.pan = 0; c.move(U(t, q2, T(50)), (960, 660, 1.2), (960, 700, 1.4)); c.bg('sidepark'); c.tint = WARM; c.act('f20hug', [(q2, 5), (q2 + .7, 6)], 960, G, 640, sh_w=700)
sfx(at(49, 'honest'), 'pop', .9); sfx(at(49, 'you') + .4, 'whoosh', .9); sfx(at(49, 'they'), 'bark', .6)
@scene(50, 51, 'cut')
def e50(c, t):
    q = at(50, 'is') - .1; r = int((t - T(50)) / .9) % 2 == 0; c.cyc = .6 if r else .95; c.pan = 520 * (t - T(50)) - 900; c.cam(960, 610, 1.08); c.bg('sidepark'); c.tint = WARM; run_(c, 'f20run' if r else 'f20walk', 1180, G, 740); c.text('RUN 1,\nWALK 1', 480, 280, 140, T(50) + .2, q, col=YEL); c.text('REAL', 480, 260, 190, q, at(50, "it's") - .05, col=GRN, anim='slam'); c.text('SAFE\nSTART', 480, 280, 150, at(50, 'safest') - .1, None, col=GRN)
rsteps(T(50), T(51), .7, .35); sfx(at(50, 'is'), 'slam', .8)
@scene(51, 52, 'cut')
def e51(c, t):
    a, b, d, e = at(51, 'one') - .1, at(51, 'two') - .1, at(51, 'ten') - .1, at(51, 'three') - .1; c.cam(960, 540, 1); c.bg('sidepark', blur=22, dark=.5)
    n = 10 if t > d else 1
    for i in range(n):
        if n > 1 and t < d + i * .06: break
        x0, w = (300, 1320) if n == 1 else (260 + (i % 5) * 285, 260); y0, h = (480, 190) if n == 1 else (470 + (i // 5) * 170, 120); k1, k2 = U(t, a, a + .3) if n == 1 else 1, U(t, b, b + .4) if n == 1 else 1
        cv2.rectangle(c.cv, (x0, y0), (x0 + int(w / 3 * k1), y0 + h), (90, 235, 100), -1); cv2.rectangle(c.cv, (x0 + w // 3 + 4, y0), (x0 + w // 3 + 4 + int(max(0, (w * 2 / 3 - 4) * k2)), y0 + h), (40, 200, 255), -1) if k2 > 0 else None
    c.text('1 MIN RUN', 520, 330, 88, a, d, col=GRN); c.text('2 MIN WALK', 1180, 330, 88, b, d, col=YEL); c.text('x10', 960, 250, 190, d, e, col=WHT, anim='slam'); c.text('3 DAYS A WEEK', 960, 250, 150, e, None, col=YEL, anim='slam')
sfx(at(51, 'one'), 'pop', .8); sfx(at(51, 'two'), 'pop', .8); every(at(51, 'ten'), at(51, 'ten') + .6, .06, 'click', .6); sfx(at(51, 'three'), 'slam', .9)
@scene(52, 53, 'cut')
def e52(c, t):
    c.cam(960, 540, 1); c.bg('sidepark', blur=22, dark=.5); u = U(t, T(52) + .2, at(52, 'give') + 1.2) * 10
    for i in range(10):
        k = out3(clamp(u - i)); x = 270 + i * 140
        if k <= 0: break
        H0 = 460; r = int(H0 * (.3 + .07 * i)); y = 850; cv2.rectangle(c.cv, (x, y - int(H0 * k)), (x + 116, y), (40, 200, 255), -1); cv2.rectangle(c.cv, (x, y - int(r * k)), (x + 116, y), (90, 235, 100), -1); c.text(str(i + 1), x + 58, y + 0 - 40, 54)
    c.text('+ RUN', 560, 190, 120, at(52, 'running') - .3, at(52, 'give') - .1, col=GRN); c.text('- WALK', 1340, 190, 120, at(52, 'walking') - .4, at(52, 'give') - .1, col=YEL); c.text('9-10 WEEKS', 960, 200, 160, at(52, 'nine') - .1, None, col=YEL, anim='slam')
every(T(52) + .2, at(52, 'give') + 1.2, .42, 'knock', .6); sfx(at(52, 'nine'), 'slam', .9)
@scene(53, 54, 'cut', walk=(1.0, 260))
def e53(c, t):
    q = at(53, 'puppies') - .1; c.cam(960, 640, 1.15); c.bg('sidepark'); c.tint = WARM; run_(c, 'f20walk', 480, G, 740); dogold(c, 930, G + 20, 260, .8); c.text('START SLOW', 1300, 230, 140, at(53, 'start') - .1, q, col=GRN)
    for i, (w, s) in enumerate((('puppies', 'PUPPIES'), ('old', 'OLD DOGS'), ('short', 'SHORT NOSES'))): c.text(s, 1380, 200 + i * 115, 92, at(53, w) - .1, None, col=YEL)
    c.text('= SHORT WALKS', 1380, 570, 100, at(53, 'need') - .1, None)
words_sfx(53, ['start', 'puppies', 'old', 'short', 'need']); steps(T(53), T(54), .5, .3)
@scene(54, 55, 'cut')
def e54(c, t):
    q = at(54, 'some') - .1
    if t < q: c.move(U(t, T(54), q), (960, 560, 1.1), (960, 500, 1.3)); c.bg('living20', blur=3); c.tint = WARM; c.act('f20act', [(T(54), 6)], 960, G, 720); c.text('PERFECT\nPROGRAM?', 1470, 300, 100, at(54, 'perfect') - .1, None)
    else: c.move(U(t, q, T(55)), (1000, 580, 1.0), (1240, 640, 1.5)); c.bg('oak20', tint=(1.06, .95, .85)); c.tint = WARM; c.act('dog20act', [(q, 0), (at(54, 'waiting') - .1, 4)], 1290, G - 20, 340); c.fall('leaf', 30); c.glow(1500, 400, 700, (255, 220, 140), .25)
sfx(at(54, 'some'), 'reveal', .7)
_sb = at(55, 'subscribe') - .1
@scene(55, 56, 'whip')
def e55(c, t):
    c.move(U(t, T(55), DUR), (960, 600, 1.05), (960, 580, 1.15)); c.bg('oak20'); c.tint = WARM; c.fall('leaf', 26); e = at(55, "don't") - .1; c.act('f20act', [(T(55), 7), (at(55, "who's") - .1, 4), (_sb, 7), (e, 3), (E_(55) + .3, 1), (E_(55) + 1, 7)], 430, G, 760); c.act('dog20act', [(T(55), 0), (at(55, "who's") - .1, 6), (at(55, "who's") + .5, 0), (at(55, 'bacon') - .1, 3), (e, 4), (E_(55) + .4, 6), (E_(55) + .8, 0), (E_(55) + 1.6, 6), (E_(55) + 2, 4)], 850, G, 400, flip=True)
    c.text("WHO'S YOUR\nBISCUIT?", 1400, 250, 120, at(55, "who's") - .1, _sb, col=YEL); c.text('SUBSCRIBE', 1400, 300, 120, _sb, None, box=(225, 30, 40)); z = at(55, 'bacon') - .1
    if t > z: pic(c, 'props20', 0, 1400, 760, 230 * back(U(t, z, z + .3)), world=False); c.text('+1', 1620, 520, 110, z + .2, None, col=GRN)
    c.text("DON'T TELL THE VET", 1400, 440, 62, e, None)
sfx(at(55, "who's"), 'pop', .9); sfx(at(55, "who's") + .1, 'bark', .7); sfx(_sb, 'pop', 1.); sfx(at(55, 'bacon'), 'coin', .9); sfx(E_(55) + .4, 'bark', .8); sfx(E_(55) + 1.6, 'bark', .6)
MUSIC = [(0, T(2), 124, 'maj', 'up'), (T(2), T(3), 124, 'maj', 'epic'), (T(3), T(4), 80, 'am', 'sad'), (T(4), T(12), 118, 'maj', 'warm'), (T(12), T(17), 128, 'maj', 'up'), (T(17), T(22), 122, 'maj', 'warm'), (T(22), T(27), 132, 'maj', 'up'), (T(27), T(29), 132, 'am', 'build'), (T(29), T(30) - .3, 126, 'maj', 'epic'),
         (T(31), T(36), 76, 'am', 'sad'), (T(36), T(42), 84, 'maj', 'love'), (T(42), T(44), 80, 'am', 'sad'), (T(44), T(47), 134, 'am', 'build'), (T(47), T(48) + 1, 120, 'maj', 'epic'), (T(48) + 1, T(49), 84, 'maj', 'love'), (T(49), DUR - 2.4, 122, 'maj', 'up')]
if __name__ == '__main__': main()
