# NeonFit 29 - What If Every Time You Unlocked Your Phone, It Cost You 10 Push-Ups?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(j29push='right', o29push='right', p30push='right', o29act='feet', c29act='mid', s29sis='mid', d29dad='mid', w29walt='mid', props29='mid', people30='feet', people22='feet')
AMB = (1.0, .9, .78); MORN = (1.03, .99, .92); NC = (.72, .76, .98)
def push(c, n, x, y, w, t0, d=.8, fl=False): f = sheet(n).fr[cyc8(c.t, t0, d)]; c.shadow(x - w * .15, y, w * .8); c.fr(f, x + w * .03, y, w / 1050., flip=fl)
def reps(t0, t1, d=.8, g=.6): every(t0 + d * .5, t1, d, 'thud', g * .6)
def rrect(c, x0, y0, x1, y1, r, col):
    x0, y0, x1, y1, r = map(int, (x0, y0, x1, y1, r)); cv2.rectangle(c.cv, (x0 + r, y0), (x1 - r, y1), col, -1); cv2.rectangle(c.cv, (x0, y0 + r), (x1, y1 - r), col, -1); [cv2.circle(c.cv, (a, b), r, col, -1, cv2.LINE_AA) for a in (x0 + r, x1 - r) for b in (y0 + r, y1 - r)]
def phone(c, big='10', sub='', x=960, y=480, h=760, col=(48, 40, 235), t0=None, bs=230, ss=64, col2=WHT):
    """big phone drawn by code; col = screen colour (BGR)"""
    k = out3(U(c.t, t0, t0 + .25)) if t0 is not None else 1; y += (1 - k) * 700; w = h * .5; rrect(c, x - w / 2 - 16, y - h / 2 - 16, x + w / 2 + 16, y + h / 2 + 16, 52, (24, 18, 20)); rrect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 40, col); rrect(c, x - 60, y - h / 2 + 14, x + 60, y - h / 2 + 40, 12, (24, 18, 20))
    if big: c.fr(text_fr(big, int(bs * h / 760), col2, 6, F_TITLE, None), x, y + (0 if sub else 40), 1, world=False)
    if sub: c.fr(text_fr(sub, int(ss * h / 760), WHT, 4, F_TITLE, None), x, y + h * .25, 1, world=False)
def ring(c, x, y, t0):
    for k in range(3): q = (c.t * 1.6 + k / 3) % 1; X, Y = c.P(x, y); cv2.circle(c.cv, (int(X), int(Y)), int((60 + 190 * q) * c.z), (120, 220, 255), max(1, int(9 * (1 - q))), cv2.LINE_AA)
def table(c, y=700, x0=330, x1=1590):   # a plain table in front of the feet, drawn by code
    P = lambda a, b: tuple(int(v) for v in c.P(a, b)); [cv2.rectangle(c.cv, P(a - 6, y), P(a + 40, G + 6), (30, 44, 66), -1) for a in (x0 + 60, x1 - 96)]; [cv2.rectangle(c.cv, P(a, y), P(a + 34, G), (62, 98, 146), -1) for a in (x0 + 60, x1 - 96)]; cv2.rectangle(c.cv, P(x0 - 6, y - 6), P(x1 + 6, y + 44), (30, 44, 66), -1); cv2.rectangle(c.cv, P(x0, y), P(x1, y + 38), (84, 130, 188), -1); cv2.rectangle(c.cv, P(x0, y), P(x1, y + 10), (116, 166, 220), -1)
def kn(c, dark=0., blur=0): c.bg('kitchennight', dark=dark, blur=blur); c.tint = AMB
def rm(c, blur=0, dark=0.): c.bg('room19', blur=blur, dark=dark); c.tint = MORN
def of(c, blur=0): c.bg('office29', blur=blur); c.tint = NOON
def lk(c, blur=0): c.bg('lake29', blur=blur); c.tint = WARM
def bs(c, blur=0): c.bg('bus27', blur=blur); c.tint = WARM
def seat(c, x, y=G + 10, w=360):   # simple bus seat so that sitting people sit on something
    P = lambda a, b: tuple(int(v) for v in c.P(a, b)); cv2.rectangle(c.cv, P(x - w // 2 - 8, y - 700), P(x - w // 2 + 74, y), (24, 40, 74), -1); cv2.rectangle(c.cv, P(x - w // 2, y - 692), P(x - w // 2 + 66, y), (54, 92, 158), -1); cv2.rectangle(c.cv, P(x - w // 2 - 8, y - 330), P(x + w // 2 + 8, y - 190), (24, 40, 74), -1); cv2.rectangle(c.cv, P(x - w // 2, y - 322), P(x + w // 2, y - 198), (64, 106, 178), -1)
# ---------- UNLOCKS ----------
YK = [(T(6), 1, 0), (T(9), 1, 4), (T(12), 1, 90), (T(14), 7, 140), (T(17), 7, 140), (at(17, 'becomes') + .1, 7, 90), (at(17, 'ninety', 1) + .4, 7, 60), (T(20), 30, 40), (T(26), 60, 15), (T(32), 90, 0)]
HON = [(T(6) + .2, at(6, 'you') - .1), (T(8), T(11)), (T(12), T(13)), (T(14) + 1.8, T(16)), (T(17), T(18)), (T(20) + 1.8, T(22)), (T(26) + 1.8, T(29))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    k = max(i for i, y in enumerate(YK) if t >= y[0]); q0, d, n = YK[k]; n = n if k + 1 >= len(YK) or d > 1 else int(lerp(n, YK[k + 1][2], U(t, q0, YK[k + 1][0]))); x = 1920 - 570; box(c, x, 36, 530, 150); label(c, f'DAY {d}', x + 268, 84, 62, YEL); label(c, f'UNLOCKS: {n}', x + 268, 146, 52, GRN if n < 61 else WHT)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    q = at(0, 'ten') - .1; a = at(0, 'it') - .1
    if t < a: c.move(U(t, 0, a), (960, 560, 1.1), (960, 500, 1.4)); c.bg('cafe29'); c.tint = WARM; c.spr('o29act', 0, 760, G - 10, 860, **c.breathe()); phone(c, '', 'UNLOCK', 1400, 420, 620, t0=.15)
    else: c.move(U(t, a, T(1)), (960, 640, 1.1), (960, 700, 1.3)); c.bg('cafe29'); c.tint = WARM; push(c, 'o29push', 980, G - 20, 1150, a, .7); c.text('10 PUSH-UPS', 960, 200, 170, q, None, col=YEL, anim='slam')
sfx(.2, 'whoosh', .5); sfx(at(0, 'unlocked'), 'click', 1.); sfx(at(0, 'ten'), 'slam', 1.); reps(at(0, 'it'), T(1), .7)
_n1 = [T(1), at(1, 'now') - .1, at(1, 'wherever') - .1]
@scene(1, 2, 'cut')
def h1(c, t):
    k = 0 if t < _n1[1] else 1; bg = ('cafe29', 'bus27', 'elevator', 'school')[min(3, k + int(max(0, t - _n1[2]) / .4) if t > _n1[2] else k)]; c.cam(960, 640, 1.12); c.bg(bg); c.tint = WARM; push(c, 'o29push', 980, G - 20, 1150, T(1), .6); c.text(('NOT LATER.', 'NOW.')[k] if t < _n1[2] else 'WHEREVER.', 960, 210, 170, _n1[2] if t > _n1[2] else _n1[k] + .02, None, col=WHT if k == 0 else YEL, anim='slam')
sfx(_n1[1], 'slam', .9); [sfx(_n1[2] + .4 * k, 'whoosh', .5) for k in range(3)]
@scene(2, 3, 'cut')
def h2(c, t): q = at(2, 'hundred') - .1; c.move(U(t, T(2), T(3)), (960, 540, 1.1), (960, 540, 1.25)); rm(c, 6); n = int(lerp(1, 140, out3(U(t, at(2, 'unlock') - .1, at(2, 'times'))))); phone(c, str(n), 'UNLOCKS', bs=210); c.text('DAY 1', 420, 220, 150, T(2) + .05, None, col=YEL)
every(at(2, 'unlock'), at(2, 'times'), .07, 'click', .5); sfx(at(2, 'times'), 'ding', .7)
@scene(3, 4, 'cut')
def h3(c, t):
    q = at(3, 'because') - .1
    if t < q: c.move(U(t, T(3), q), (960, 600, 1.1), (960, 660, 1.3)); c.bg('office29'); c.tint = NOON; push(c, 'o29push', 980, G - 20, 1150, T(3), .5); c.text('1,400', 960, 210, 260, at(3, 'one', 0) - .05, None, col=YEL, anim='slam'); c.speed(.3, 26)
    else: c.move(U(t, q, T(4)), (960, 540, 1.3), (960, 500, 1.5)); of(c, 4); c.spr('o29act', 7, 700, G - 10, 840, **c.breathe()); phone(c, '3:07', '', 1330, 440, 640, (90, 70, 50), bs=150)
sfx(at(3, 'one', 0), 'boom', 1.); reps(T(3), at(3, 'because'), .5); sfx(at(3, 'time'), 'pop', .8)
@scene(4, 5, 'cut')
def h4(c, t):
    a, b = at(4, 'and', 1) - .1, at(4, 'and', 2) - .1
    if t < a: c.move(U(t, T(4), a), (960, 560, 1.2), (960, 600, 1.4)); kn(c, .35, 5); c.shake(at(4, 'rings'), 7, 1.2); pic(c, 'props29', 1, 960, 900, 560, rot=1.5 * math.sin(t * 40) * (t > at(4, 'phone'))); ring(c, 960, 640, 0); c.text('DAY 90', 420, 210, 140, T(4) + .1, None, col=YEL)
    else: c.move(U(t, a, T(5)), (960, 560, 1.0), (960, 520, 1.2)); lk(c); c.spr('c29act', 5, 760, G - 10, 720, **c.breathe()); c.spr('d29dad', 5, 1160, G - 10, 730); c.text('NO.', 420, 210, 160, a + .3, b, col=YEL); c.text('BEST DAY EVER', 960, 150, 110, b, None, col=GRN)
[sfx(at(4, 'phone') + k * .5, 'bell', .45) for k in range(3)]; sfx(at(4, 'best'), 'reveal', .8)
# ================= DAY 1 =================
card(T(5), 'DAY 1', 'THE UPDATE', 1.6)
@scene(5, 6, 'whip')
def a5(c, t):
    a, b = at(5, 'you') - .1, at(5, 'nobody') - .1; c.move(U(t, T(5), T(6)), (960, 540, 1.1), (960, 520, 1.25)); rm(c, 5, .1); y = 480; phone(c, '', '', col=(245, 240, 236)); r = random.Random(3); off = 900 * U(t, b, T(6)) if t > b else 0
    for k in range(60):
        yy = y - 300 + k * 17 - off
        if y - 300 < yy < y + 170: cv2.line(c.cv, (800, int(yy)), (800 + r.randint(180, 320), int(yy)), (170, 160, 155), 6)
        else: r.randint(180, 320)
    ok = t > a + .3; rrect(c, 815, y + 210, 1105, y + 310, 26, (90, 200, 80) if ok else (225, 130, 60)); c.fr(text_fr('AGREED' if ok else 'AGREE', 54, WHT, 4, F_TITLE, None), 960, y + 260, 1, world=False); c.text('UPDATE', 960, 160, 60, None, None) if False else None
    c.text('PAGE 1 OF 412', 1480, 260, 76, b, at(5, 'you', 1) - .1, col=YEL); c.text('OOPS.', 1480, 300, 170, at(5, 'you', 1) - .1, None, col=YEL, anim='slam')
sfx(at(5, 'press') + .1, 'click', 1.2); every(at(5, 'nobody'), at(5, 'you', 1), .1, 'tick', .5); sfx(at(5, 'you', 1), 'low', .9)
@scene(6, 7, 'cut')
def a6(c, t):
    a, b = at(6, 'you') - .1, at(6, 'ten') - .15
    if t < b: c.move(U(t, T(6), b), (700, 600, 1.2), (760, 640, 1.4)); rm(c); c.shake(at(6, 'the'), 6, 1.) if t < a else None; c.text('7:00 AM', 1400, 340, 130, T(6) + .05, a, col=YEL); push(c, 'j29push', 900, G - 10, 1050, t) if False else None; pic(c, 'props29', 0, 860, 820 - 160 * ease(U(t, a, a + .4)), 300, rot=8 * math.sin(t * 30) * (t < a)); (ring(c, 860, 660, 0) if t < a else None)
    else: c.move(U(t, b, T(7)), (960, 540, 1.1), (960, 540, 1.2)); rm(c, 6, .15); phone(c, '10', '', t0=b - .15, bs=300)
sfx(at(6, 'alarm') - .1, 'alarm', .8); sfx(at(6, 'alarm') + .5, 'alarm', .8); sfx(at(6, 'ten'), 'gong', .6)
@scene(7, 8, 'cut')
def a7(c, t):
    a, b, d = at(7, 'you', 1) - .1, at(7, 'it', 1) - .1, at(7, 'ten', 1) - .15; q = U(t, a + .1, a + .45); c.move(U(t, T(7), T(8)), (960, 540, 1.1), (960, 540, 1.3)); rm(c, 6, .15); phone(c, '10', '', x=960 + (90 * math.sin(q * 3.14) if q < 1 else 14 * math.sin(t * 60) * math.exp(-(t - a - .45) * 7)), bs=300); X = lerp(840, 1080, q)
    (cv2.arrowedLine(c.cv, (800, 700), (int(X), 700), (255, 255, 255), 14, cv2.LINE_AA, tipLength=.3) if 0 < q < 1 else None); c.text('HA HA.', 430, 240, 120, T(7) + .1, a); c.text('CALM.', 430, 260, 130, at(7, 'calm') - .1, d, col=YEL); c.text('"TEN."', 430, 260, 190, d, None, col=YEL)
    if t > d: c.glow(960, 480, 520, (255, 60, 60), .35, world=False)
sfx(at(7, 'swipe'), 'whoosh', .6); sfx(at(7, 'it', 0), 'thud', .7); sfx(at(7, 'ten', 0), 'gong', .4); sfx(at(7, 'ten', 1), 'gong', .6)
_c8 = at(8, 'click') - .05
@scene(8, 9, 'cut')
def a8(c, t):
    if t < _c8: c.move(U(t, T(8), _c8), (960, 660, 1.15), (960, 700, 1.3)); rm(c); d = (_c8 - T(8)) / 10; push(c, 'j29push', 960, G - 20, 1150, T(8), d * 2); c.text(str(min(10, int((t - T(8)) / d) + 1)), 440, 240, 240, None, None, col=YEL)
    else: q = at(8, 'one') - .1; c.move(U(t, _c8, T(9)), (960, 540, 1.1), (960, 540, 1.22)); rm(c, 6); phone(c, '1', 'NEW MESSAGE', col=(80, 170, 70), bs=260, ss=52); c.text('OPEN!', 420, 260, 130, _c8, q, col=GRN); c.text('THE DENTIST.', 420, 260, 100, at(8, "it's", 1) - .1, None, col=YEL)
reps(T(8), _c8, .55); sfx(_c8, 'click', 1.4); sfx(_c8 + .1, 'ding', .8); sfx(at(8, 'dentist'), 'low', .7)
_n9 = [T(9), at(9, 'in') - .1, at(9, 'in', 1) - .1]; _t9 = [at(9, 'ten', k) - .1 for k in range(3)]
@scene(9, 10, 'cut')
def a9(c, t):
    k = max(i for i in range(3) if t >= _n9[i]); c.cam(960, 640, 1.12); c.bg(('bus27', 'elevator', 'cafe29')[k]); c.tint = WARM if k != 1 else (1., .9, .95)
    if k: [c.spr('people22', n, x, G - 40, h) for n, x, h in (((2, 260, 720), (5, 1650, 720)) if k == 1 else ((0, 1500, 720), (3, 1700, 690)))]
    push(c, 'o29push', 900, G - 20, 1100, _n9[k], .5); c.text(('BUS', 'ELEVATOR', 'COFFEE LINE')[k], 480, 170, 90, _n9[k], None); c.text('TEN.', 960, 370, 170, _t9[k], None, col=YEL, anim='slam')
[sfx(q, 'whoosh', .6) for q in _n9[1:]]; [sfx(q + .05, 'gong', .4) for q in _t9]; reps(T(9), T(10), .5)
@scene(10, 11, 'cut')
def a10(c, t): q = at(10, 'the', 2) - .1; c.move(U(t, T(10), T(11)), (960, 560, 1.05), (1000, 520, 1.3)); of(c); c.spr('people30', 4, 1400, G - 30, 820, flip=True, **c.breathe()); c.act('o29act', [(T(10), 7), (q, 0), (at(10, 'phone') - .1, 1)], 620, G - 10, 840); say(c, 'THE NUMBERS?', 1010, 300, at(10, 'asks') - .1, q, size=84); c.text('10 PUSH-UPS\nEACH', 1010, 300, 76, at(10, 'phone') - .1, None, col=YEL)
sfx(at(10, 'asks'), 'pop', .8); sfx(at(10, 'phone'), 'low', .8)
@scene(11, 12, 'cut')
def a11(c, t):
    a, b = at(11, 'your') - .1, at(11, 'you', 1) - .1; c.move(U(t, T(11), T(12)), (960, 680, 1.2), (960, 720, 1.35)); of(c); c.spr('people30', 4, 1640, G + 40, 860, flip=True, rot=0 if t < a else -9 * ease(U(t, a, a + .4))) if True else None
    (push(c, 'o29push', 900, G, 980, T(11), .6) if t < b else c.spr('o29act', 3, 900, G, 470)); table(c, 520); say(c, 'I DROPPED A PEN.', 900, 200, at(11, 'you', 1) + .3, None, size=88, col=(200, 140, 20))
reps(T(11), at(11, 'you', 1), .6); sfx(at(11, 'boss'), 'creak', .7); sfx(at(11, 'pen'), 'click', 1.)
@scene(12, 13, 'cut')
def a12(c, t):
    a, b = at(12, 'you') - .1, at(12, 'it') - .1; c.move(U(t, T(12), T(13)), (960, 560, 1.15), (960, 480, 1.5)); of(c, 2); c.act('o29act', [(T(12), 4), (a, 2)], 900, G - 10, 840, amp=.012, sp=4); c.text('ARMS: OFFLINE', 440, 200, 84, at(12, 'stop') - .1, a, col=YEL); c.text('NOSE: ACCEPTED', 440, 330, 80, b, None, col=GRN)
sfx(at(12, 'stop'), 'low', .9); sfx(at(12, 'nose'), 'pop', .8); sfx(at(12, 'counts'), 'ding', .7)
@scene(13, 14, 'cut')
def a13(c, t): q = at(13, 'and', 1) - .1; c.move(U(t, T(13), T(14)), (960, 540, 1.1), (960, 540, 1.3)); c.bg('bed23', blur=4, dark=.15); c.tint = NC; phone(c, '140', 'UNLOCKS TODAY', bs=200, ss=46); c.text('YOU REMEMBER:', 420, 260, 74, q, None); c.text('0', 420, 440, 260, at(13, 'single') - .1, None, col=YEL, anim='slam')
sfx(at(13, 'hundred'), 'pop', .7); sfx(at(13, 'single'), 'boom', .8); sfx(T(13), 'clock', .6)
# ================= DAY 7 =================
card(T(14), 'DAY 7', '9,800 PUSH-UPS', 1.7)
@scene(14, 15, 'whip')
def b14(c, t): q = at(14, 'so') - .1; c.move(U(t, T(14), T(15)), (960, 560, 1.15), (960, 460, 1.55)); rm(c); c.spr('o29act', 4 if t < q else 0, 900, G - 10, 840, **c.breathe(.01, 3)); c.text('DO I NEED\nTO OPEN THIS?', 440, 230, 84, at(14, 'do') - .1, None, col=YEL)
sfx(at(14, 'lift'), 'strain', .4); sfx(at(14, 'do'), 'reveal', .7)
@scene(15, 16, 'cut')
def b15(c, t): a, b = at(15, 'you') - .1, at(15, 'it') - .1; c.move(U(t, T(15), T(16)), (960, 540, 1.1), (960, 420, 1.45)); of(c); c.spr('o29act', 0 if t < a else 7, 620, G - 10, 840, **c.breathe()); (rain(c, 90, .1) if t > a + .4 else None); c.text('WEATHER?', 1380, 330, 110, T(15) + .05, b, col=YEL); c.text('RAIN. FREE.', 1380, 330, 110, b, None, col=GRN)
sfx(at(15, "it's") - .8, 'rain:5', .7); sfx(at(15, 'windows'), 'pop', .8)
@scene(16, 17, 'cut')
def b16(c, t):
    a, b = at(16, 'you') - .1, at(16, "it's") - .1
    if t < a: c.move(U(t, T(16), a), (960, 540, 1.2), (960, 500, 1.35)); of(c, 3); c.spr('o29act', 7, 960, G - 10, 840, **c.breathe()); c.text('TIME?', 1440, 220, 130, T(16) + .1, None, col=YEL)
    elif t < b: c.move(U(t, a, b), (960, 600, 1.1), (960, 560, 1.25)); kn(c, .1, 6); pic(c, 'props29', 2, 960, 820, lerp(300, 620, out3(U(t, a, a + .6))), rot=lerp(-20, 4, U(t, a, a + .8))); c.glow(960, 520, 360, (255, 220, 130), .35); c.text("GRANDPA'S", 420, 230, 100, at(16, "grandfather's") - .1, None, col=YEL)
    else: c.move(U(t, b, T(17)), (960, 540, 1.2), (960, 500, 1.4)); of(c, 2); c.spr('o29act', 5, 900, G - 10, 860, **c.breathe()); n = int(1000 * U(t, at(16, 'thousand') - .3, at(16, 'times'))); c.text('FREE' if t < at(16, 'you', 2) - .1 else f'LOOKS: {n}', 1440, 330, 110, b, None, col=GRN)
every(at(16, 'you'), T(17), .5, 'clock', .8); sfx(at(16, 'watch') - .2, 'reveal', .7); every(at(16, 'thousand'), at(16, 'times'), .08, 'tick', .6)
@scene(17, 18, 'cut')
def b17(c, t):
    c.cam(960, 540, 1.05); of(c, 6); k = [at(17, 'ninety') - .1, at(17, 'sixty') - .1]; n = 140 if t < k[0] else 90 if t < k[1] else 60; q = max([T(17)] + [x for x in k if t >= x]); phone(c, str(n), 'UNLOCKS', col=((48, 40, 235), (40, 150, 235), (80, 170, 70))[(140, 90, 60).index(n)], h=760 * (1 + .1 * math.exp(-(t - q) * 9)))
    c.spr('o29act', 5, 420, G + 40, 760); c.text('-50' if n == 90 else '-80' if n == 60 else '', 1440, 420, 200, q, None, col=GRN, anim='slam')
sfx(at(17, 'ninety'), 'pop', 1.); sfx(at(17, 'sixty'), 'pop', 1.)
@scene(18, 20, 'cut')
def b18(c, t):
    q = at(18, 'is') - .1; a = at(18, 'sends') - .1; e = T(19)
    c.move(U(t, T(18), T(20)), (960, 540, 1.1), (960, 540, 1.25)); c.bg('bus27', blur=5); c.tint = WARM; phone(c, '', '', col=(210, 170, 110)); pic(c, 'props29', 7, 960, 760, 400 + 12 * math.sin(t * 9), rot=5 * math.sin(t * 5), world=False)
    c.text('= 10\nPUSH-UPS?', 1470, 300, 120, q, e, col=YEL); 
    if t > e: c.text('NOPE.', 1470, 300, 170, e, None, col=WHT, box=(200, 30, 45), anim='slam'); c.text('(CUTE THOUGH)', 1470, 460, 60, at(19, 'cat') - .1, None)
sfx(at(18, 'sends') - .1, 'ding', .8); sfx(at(18, 'is'), 'pop', .8); sfx(T(19) + .05, 'slam', .9)
# ================= DAY 30 =================
card(T(20), 'DAY 30', '400 A DAY', 1.7)
@scene(20, 21, 'whip')
def d20(c, t): a, b = at(20, 'your') - .1, at(20, 'your', 1) - .1; c.move(U(t, T(20), T(21)), (960, 560, 1.1), (960, 420, 1.55)); of(c); c.spr('o29act', 0 if t < a else 6, 900, G - 10, 860, **c.breathe(.012, 4)); (c.glow(900, 440, 300, (90, 255, 130), .3 + .1 * math.sin(t * 6)) if t > a else None); c.text('SHIRT: TOO SMALL', 400, 700, 62, a + .3, None, col=YEL); c.text('SHOULDERS: HELLO', 400, 800, 62, b + .2, None, col=GRN)
sfx(at(20, 'problem'), 'snap', .9); sfx(at(20, 'opinion'), 'pop', .8)
@scene(21, 22, 'cut')
def d21(c, t): a, b = at(21, 'his') - .1, at(21, "he's") - .1; c.move(U(t, T(21), T(22)), (960, 580, 1.15), (1040, 560, 1.4)); bs(c, 1); c.act('w29walt', [(T(21), 0), (a, 1), (b, 2)], 1160, G + 10, 620); c.spr('o29act', 7, 480 if False else 640, G + 10, 840, **c.breathe()); c.text('WALTER', 1420, 330, 110, a, b, col=YEL); c.text('3 YEARS', 1420, 330, 110, b, None, col=YEL)
sfx(at(21, 'walter'), 'pop', .9); sfx(at(21, 'three'), 'low', .6); sfx(T(21), 'engine', .3)
def dinner(c, sis, me, blur=0, dark=0.): kn(c, dark, blur); c.spr('s29sis', sis, 1330, G - 20, 660, flip=True); c.spr('c29act', me, 600, G - 20, 720, **c.breathe()); 
@scene(22, 23, 'cut')
def d22(c, t): q = at(22, "she's") - .1; c.move(U(t, T(22), T(23)), (960, 580, 1.1), (1220, 620, 1.7)); dinner(c, 0, 7 if False else 1); c.text('DINNER', 420, 190, 100, at(22, 'dinner') - .1, q, col=YEL); (c.glow(1230, 600, 130, (150, 200, 255), .5) if t > q else None)
sfx(at(22, 'dinner'), 'pop', .7); sfx(at(22, 'you', 1), 'low', .9)
@scene(23, 24, 'cut')
def d23(c, t): c.move(U(t, T(23), T(24)), (960, 560, 1.0), (960, 540, 1.12)); dinner(c, 0, 1, dark=.25); c.tint = (.8, .74, .72); cv2.rectangle(c.cv, (0, 0), (1920, 90), (12, 10, 12), -1); c.text('FROM THE OUTSIDE', 960, 170, 80, at(23, 'outside') - .2, None, col=YEL)
sfx(T(23), 'low', .7)
@scene(24, 25, 'cut')
def d24(c, t):
    a, b = at(24, 'not') - .1, at(24, "you're") - .1; b2 = at(24, 'nobody') - .1
    if t < b: c.move(U(t, T(24), b), (1260, 600, 1.4), (1300, 560, 1.7)); dinner(c, 1, 1); c.text('HA HA!', 1540, 180, 84, T(24) + .1, a)
    else: c.move(U(t, b, T(25)), (660, 600, 1.35), (640, 560, 1.75)); dinner(c, 1, 1 if t > b2 else 6); c.text('1 STORY', 1400, 220, 110, at(24, 'story') - .1, b2, col=YEL); c.text('0 LISTENERS', 1400, 220, 100, b2, None, col=YEL)
sfx(T(24) + .1, 'pop', .6); sfx(at(24, 'not'), 'low', .7); sfx(at(24, 'nobody'), 'thud', .8)
@scene(25, 26, 'cut')
def d25(c, t):   # memory: he is on the phone, she waits
    c.move(U(t, T(25), T(26)), (960, 560, 1.1), (960, 540, 1.3)); c.bg('kitchenday', blur=3, tint=(.85, .85, .95)); c.tint = (.8, .8, .92); c.spr('s29sis', 6, 1240, G - 20, 740); c.spr('o29act', 0, 640, G - 20, 820); c.text('HOW\nMANY\nTIMES?', 955, 300, 84, at(25, 'how') - .1, None, col=YEL)
sfx(T(25), 'whoosh', .4); sfx(at(25, 'times'), 'gong', .4)
# ================= DAY 60 =================
card(T(26), 'DAY 60', '15 UNLOCKS', 1.7)
@scene(26, 27, 'whip')
def e26(c, t): q = at(26, 'but') - .1; c.move(U(t, T(26), T(27)), (960, 660, 1.1), (960, 700, 1.25)); c.bg('cafe29'); c.tint = WARM; (push(c, 'o29push', 900, G - 20, 1150, T(26), .5) if t < q else c.spr('o29act', 7, 900, G - 20, 820, **c.breathe())); c.text('100 IN A ROW', 480, 330, 96, at(26, 'hundred') - .1, q, col=GRN); c.text('TOO EXPENSIVE', 480, 330, 92, q, None, col=YEL)
reps(T(26), at(26, 'but'), .5); sfx(at(26, 'hundred'), 'slam', .8); sfx(at(26, 'but'), 'pop', .7)
@scene(27, 28, 'cut')
def e27(c, t): q = at(27, 'you', 1) - .1; c.move(U(t, T(27), T(28)), (960, 560, 1.1), (960, 520, 1.35)); of(c); c.spr('people30', 4, 1380, G - 30, 820, flip=True, **c.breathe()); c.spr('o29act', 5 if t < q else 6, 660, G - 10, 850, **c.breathe()); say(c, 'HOW?!', 1330, 330, at(27, 'asks') - .1, q, size=100); say(c, 'I DROPPED THE PEN\nFOR GOOD.', 1030, 330, at(27, 'i') - .1, None, col=(200, 140, 20), size=50)
sfx(at(27, 'asks'), 'pop', .7); sfx(at(27, 'i'), 'reveal', .7)
@scene(28, 29, 'cut')
def e28(c, t):
    a, b = at(28, 'your') - .1, at(28, 'then') - .1; c.bg('cafe29')
    if t < a: c.move(U(t, T(28), a), (960, 560, 1.1), (960, 540, 1.2)); c.bg('cafe29'); c.tint = WARM; [c.spr('people22', n, x, G - 30, h) for n, x, h in ((0, 500, 740), (3, 960, 700), (5, 1400, 740))]
    else:
        c.cam(960, 640, 1.1 if t < b else 1.0); c.bg('cafe29'); c.tint = WARM; push(c, 'p30push', 960, G - 190, 760 if t < b else 700, a, .62); push(c, 'o29push', 760, G - 20, 1000, a + .1, .62)
        if t > b: push(c, 'b30push', 1560, G - 60, 760, a + .2, .62); push(c, 'p30push', 300, G - 250, 620, a + .3, .62)
    c.text('x2' if t < b else 'THE WHOLE LINE', 720, 200, 120, a if t < b else b, None, col=YEL, anim='slam')
sfx(at(28, 'your'), 'pop', .8); sfx(at(28, 'then'), 'slam', .9); reps(at(28, 'your'), T(29), .62, 1.)
K.ANCH.update(b30push='right')
def buttons(c, t, pick=0):
    phone(c, '', '', col=(245, 240, 236)); c.fr(text_fr('TRIAL PERIOD\nFINISHED', 50, (30, 30, 40), 0, F_TITLE, None), 960, 270, 1, world=False); c.fr(text_fr('BACK TO\nNORMAL?', 56, (30, 30, 40), 0, F_TITLE, None), 960, 430, 1, world=False)
    a, b = at(30, 'yes') - .1, at(30, 'and') - .1
    if t > T(30): [(rrect(c, x0, 560, x0 + 145, 670, 24, col), c.fr(text_fr(s, 58, WHT, 4, F_TITLE, None), x0 + 72, 615, 1 + .12 * (q < t < q + .35), world=False)) for x0, col, s, q in ((800, (90, 200, 80), 'YES', a), (975, (60, 50, 220), 'NO', b))]
@scene(29, 31, 'cut')
def e29(c, t): c.move(U(t, T(29), T(31)), (960, 540, 1.1), (960, 540, 1.3)); of(c, 6); buttons(c, t)
sfx(at(29, 'update'), 'ding', .8); sfx(at(29, 'would'), 'mystery', .8); sfx(at(30, 'yes'), 'pop', .8); sfx(at(30, 'and'), 'pop', .8)
@scene(31, 32, 'cut')
def e31(c, t): q = at(31, 'you', 1) - .1; c.move(U(t, T(31), T(32)), (960, 640, 1.25), (960, 660, 1.5)); kn(c, .1); table(c, 720); pic(c, 'props29', 0, 960, 724, 170, rot=74); c.spr('c29act', 5 if False else 1, 560, G - 20, 720) if False else None; c.text('...', 960, 300, 200, q, None, col=YEL, anim='fade')
sfx(T(31) + .7, 'thud', .7); every(at(31, 'you', 1), T(32), .5, 'clock', .8)
# ================= DAY 90 =================
card(T(32), 'DAY 90', 'SATURDAY', 1.7)
@scene(32, 33, 'whip')
def f32(c, t): q = at(32, 'next') - .1; c.move(U(t, T(32), T(33)), (960, 560, 1.15), (900, 560, 1.4)); kn(c); c.spr('c29act', 0, 860, G - 20, 780, **c.breathe()); (pic(c, 'props29', 2, 1460, 560, 260, rot=6 * math.sin(t * 3), world=False), c.text('THE WATCH', 1460, 640, 60, q, None, col=YEL)) if t > q else None
sfx(at(32, 'drawer'), 'knock', .9); sfx(at(32, 'watch'), 'pop', .6)
@scene(33, 34, 'cut')
def f33(c, t): a, b = at(33, 'you') - .1 if False else at(33, "haven't") - .3, at(33, 'you', 2) - .1; c.move(U(t, T(33), T(34)), (960, 540, 1.0), (960, 560, 1.25)); lk(c); c.spr('d29dad', 5, 1160, G - 10, 740, **c.breathe()); c.spr('c29act', 5, 740, G - 10, 740); c.text('YEARS.', 420, 210, 130, at(33, 'years') - .2, b, col=YEL); c.text('"I\'LL CALL YOU"', 420, 120, 76, at(33, 'said') - .1, None, col=YEL)
sfx(T(33) + .1, 'warm', .6); sfx(at(33, 'years'), 'low', .6)
def boat(c): c.shadow(1000, G - 10, 620); pic(c, 'props29', 5, 1000, G - 10, 330)
@scene(34, 36, 'cut')
def f34(c, t):
    a, b = at(34, "he's") - .1, at(34, 'and') - .1; e = T(35)
    if t < b: c.move(U(t, T(34), b), (960, 600, 1.1), (1080, 600, 1.35)); lk(c); boat(c); c.spr('d29dad', 2 if t < a else 0, 1460, G - 10, 700 if t < a else 560, flip=True, **c.breathe(.012, 4)); c.spr('c29act', 3, 540, G, 560); c.text('STORY No. 1 (AGAIN)', 520, 200, 74, at(34, 'same') - .1, None, col=YEL)
    else: c.move(U(t, b, T(36)), (900, 640, 1.2), (780, 620, 1.55)); lk(c); boat(c); c.spr('d29dad', 1, 1460, G - 10, 560, flip=True, **c.breathe(.02, 7)); c.spr('c29act', 3, 640, G, 600, **c.breathe(.02, 7)); c.text('THE END!', 960, 160, 120, at(34, 'end') - .1, e, col=GRN); c.text('IT HAD AN END?!', 960, 160, 100, e, None, col=YEL)
sfx(T(34) + .2, 'knock', .7); sfx(T(34) + .7, 'knock', .7); sfx(at(34, 'same'), 'pop', .6); sfx(at(34, 'end'), 'love', .8)
@scene(36, 37, 'cut')
def f36(c, t): q = at(36, "aren't") - .1; c.move(U(t, T(36), T(37)), (900, 560, 1.12), (960, 540, 1.25)); lk(c); c.spr('c29act', 5, 700, G - 10, 760, **c.breathe()); c.spr('d29dad', 4, 1200, G - 10, 750, **c.breathe()); say(c, 'NO PICTURE?', 1300, 95, q, None, size=74)
sfx(at(36, 'picture'), 'pop', .7)
@scene(37, 38, 'cut')
def f37(c, t):
    a, b = at(37, 'ten') - .1, at(37, 'no') - .1
    if t < b: c.move(U(t, T(37), b), (960, 560, 1.2), (900, 480, 1.6)); lk(c); c.spr('c29act', 5, 860, G - 10, 760, **c.breathe()); c.text('10 PUSH-UPS', 1440, 220, 90, a, None); c.text('8 SECONDS', 1440, 340, 90, at(37, 'eight') - .1, None, col=GRN)
    else: c.move(U(t, b, T(38)), (960, 560, 1.25), (960, 420, 1.0)); lk(c); c.spr('c29act', 7, 760, G - 10, 740, **c.breathe()); c.spr('d29dad', 5, 1160, G - 10, 740, **c.breathe()); say(c, "I'M LOOKING AT IT.", 960, 150, at(37, "i'm") - .1, None, col=(200, 140, 20), size=90); c.glow(960, 420, 700, (255, 220, 150), .3)
sfx(at(37, 'ten'), 'pop', .6); sfx(at(37, 'eight'), 'tick', .9); sfx(at(37, 'no'), 'love', .8)
@scene(38, 39, 'cut')
def f38(c, t): b = at(38, 'and', 2) - .1; c.move(U(t, T(38), T(39)), (960, 600, 1.1), (960, 620, 1.35)); kn(c, .4, 5); on = at(38, 'phone') < t < b; pic(c, 'props29', 1, 960, 900, 560, rot=1.5 * math.sin(t * 40) * on); (ring(c, 960, 640, 0) if on else None); c.text('...', 960, 220, 200, b + .3, None, col=YEL, anim='fade')
[sfx(at(38, 'phone') + k * .75, 'bell', .4) for k in range(4) if at(38, 'phone') + k * .75 < at(38, 'and', 2)]
@scene(39, 40, 'cut')
def f39(c, t):
    q = at(39, 'forty') - .1; b = at(39, 'the') - .1
    if t < q: c.move(U(t, T(39), q), (960, 660, 1.15), (960, 700, 1.3)); rm(c); push(c, 'j29push', 960, G - 20, 1150, T(39), .5); c.text('SUNDAY', 440, 210, 130, T(39) + .1, None, col=YEL)
    else: c.move(U(t, q, T(40)), (960, 540, 1.1), (960, 540, 1.2)); rm(c, 6); phone(c, '40', 'MESSAGES', col=(80, 170, 70), bs=250); c.text('WORLD: FINE', 420, 260, 100, b, None, col=GRN)
reps(T(39), at(39, 'forty'), .5); sfx(at(39, 'forty'), 'ding', .8); sfx(at(39, 'fine'), 'pop', .8)
@scene(40, 41, 'cut')
def f40(c, t): q = at(40, 'walter') - .15; c.move(U(t, T(40), T(41)), (960, 540, 1.15), (960, 520, 1.3)); rm(c, 6); phone(c, '', '', col=(245, 240, 236)); rrect(c, 795, 330, 1125, 470, 30, (225, 130, 60)) if t > q else None; (c.fr(text_fr('WALTER WHO?', 42, WHT, 4, F_TITLE, None), 960, 400, 1, world=False) if t > q else c.fr(text_fr('SISTER', 56, (40, 40, 50), 0, F_TITLE, None), 960, 260, 1, world=False)); c.spr('w29walt', 4, 1520, G + 40, 700) if t > q + .3 else None
sfx(at(40, 'walter') - .1, 'ding', .9); sfx(at(40, 'who'), 'reveal', .7)
@scene(41, 42, 'cut')
def f41(c, t):
    b = at(41, 'that', 1) - .15
    if t < b:
        q = at(41, 'and') - .1
        def L(c): c.cam(960, 560, 1); rm(c); c.spr('c29act', 4, 520, G - 10, 800, **c.breathe(.014, 5))
        def R(c): c.cam(960, 560, 1); kn(c); c.spr('s29sis', 4 if t < q else 7, 1420, G - 10, 780, **c.breathe(.014, 5))
        split(c, L, R, lerp(2100, 960, out3(U(t, T(41) + .4, T(41) + .8)))); c.text('FREE', 960, 170, 130, at(41, 'free') - .1, None, col=GRN, anim='slam')
    else: c.move(U(t, b, T(42)), (960, 540, 1.1), (960, 540, 1.25)); rm(c, 6); phone(c, 'ON ME.', '', col=(80, 170, 70), bs=110); c.glow(960, 480, 520, (120, 255, 150), .4, world=False)
sfx(at(41, 'call'), 'bell', .4); sfx(at(41, 'free'), 'slam', .7); sfx(at(41, 'that', 1), 'magic', 1.)
# ================= HONEST =================
card(T(42), 'HONEST', 'PART', 1.4)
@scene(42, 43, 'whip')
def z42(c, t): a, b = at(42, 'more') - .1, at(42, 'some') - .1; c.move(U(t, T(42), T(43)), (960, 540, 1.1), (960, 540, 1.2)); of(c, 5); phone(c, '100+' if t < b else '200', 'A DAY', bs=136, ss=64) if t > a else phone(c, '?', '', bs=300); c.spr('o29act', 1, 420, G + 30, 800, **c.breathe())
sfx(at(42, 'hundred'), 'pop', .9); sfx(at(42, 'two'), 'slam', .8)
@scene(43, 44, 'cut')
def z43(c, t):
    a, b, d = at(43, 'if') - .1, at(43, 'start') - .1, at(43, 'or') - .1
    if t < b: c.move(U(t, T(43), b), (960, 560, 1.15), (960, 500, 1.35)); of(c, 2); c.spr('o29act', 4, 900, G - 10, 840, **c.breathe(.012, 4)); c.text('1,000', 1440, 230, 170, at(43, 'thousand') - .1, None); q = U(t, a, a + .3); cv2.line(c.cv, (1230, 270), (int(1230 + 420 * q), int(270 - 90 * q)), (60, 50, 235), 22, cv2.LINE_AA) if q > 0 else None; c.text('CAN HURT YOU', 1440, 380, 72, at(43, 'hurt') - .2, None, col=YEL)
    else: c.move(U(t, b, T(44)), (960, 640, 1.1), (960, 660, 1.2)); of(c); push(c, 'o29push', 900, G - 20, 1100, b, 1.3); c.text('1 UNLOCK = 1 PUSH-UP', 960, 160, 104, b + .2, d, col=GRN); c.text('OR 1 SQUAT', 960, 160, 120, d, None, col=GRN)
sfx(at(43, 'thousand'), 'pop', .8); sfx(at(43, 'if') + .1, 'whoosh', .8); sfx(at(43, 'one', 0), 'ding', .8); sfx(at(43, 'or'), 'pop', .8)
@scene(44, 45, 'cut')
def z44(c, t):
    a = at(44, 'scientists') - .1; b = at(44, 'a', 0) - .1; c.move(U(t, T(44), T(45)), (960, 560, 1.05), (960, 540, 1.15)); of(c, 5); c.text('"EXERCISE SNACKS"', 960, 160, 110, at(44, 'exercise') - .1, None, col=YEL); x0, y0 = 400, 760; box(c, x0 - 60, 270, 1240, 590, .75); n = int(1 + 11 * U(t, T(44) + .3, T(45) - .8))
    for i in range(n): h = 30 + 32 * i; cv2.rectangle(c.cv, (x0 + i * 94, y0 - h + 40), (x0 + i * 94 + 66, y0 + 40), (90, 235, 100) if i < 11 else (64, 214, 255), -1)
    label(c, '8 AM', x0 + 40, 830, 40); label(c, '10 PM', x0 + 1060, 830, 40)
every(T(44) + .3, T(45) - .8, (T(45) - T(44) - 1.1) / 11, 'pop', .5); sfx(at(44, 'exercise'), 'ding', .8)
@scene(45, 46, 'cut')
def z45(c, t): q = at(45, 'and') - .1; c.move(U(t, T(45), T(46)), (960, 580, 1.1), (900, 560, 1.35)); kn(c); c.spr('c29act', 0 if t < q else 5, 860, G - 20, 780, **c.breathe()); c.text('OTHER ROOM', 1420, 200, 100, at(45, 'another') - .1, q, col=GRN); n = int(lerp(0, 9, U(t, q + .8, T(46) - .3))); c.text(f'HAND TO POCKET: {n}', 1480, 330, 60, q + .4, None, col=YEL); c.glow(900, 640, 110, (255, 80, 60), .5 * abs(math.sin(t * 5))) if t > q else None
sfx(at(45, 'another'), 'knock', .8); every(at(45, 'and') + .8, T(46) - .3, .4, 'click', .7)
@scene(46, 47, 'cut')
def z46(c, t): q = at(46, 'a', 1) - .1; c.move(U(t, T(46), T(47)), (960, 560, 1.1), (960, 540, 1.25)); c.bg('office', blur=2); c.tint = (.9, .86, 1.); [c.spr('people22', n, x, G - 10, h) for n, x, h in ((2, 400, 760), (5, 700, 780), (3, 1260, 720), (0, 1540, 760))] if t > q else c.spr('o29act', 7, 640, G - 10, 850, **c.breathe()); (phone(c, '!', '', 970, 420, 420, bs=260) if t > q + .8 else None); c.text('NOT YOUR\nFAULT', 1380, 300, 110, at(46, 'flaw') - .4, q, col=GRN)
sfx(at(46, 'flaw'), 'pop', .7); sfx(at(46, 'smart'), 'low', .8)
@scene(47, 48, 'cut')
def z47(c, t): q = at(47, 'just') - .1; c.move(U(t, T(47), T(48)), (960, 640, 1.1), (960, 660, 1.25)); of(c, 1); push(c, 'o29push', 900, G - 20, 1150, T(47), .9); c.text('MAKE IT COST\nSOMETHING', 960, 190, 110, q, None, col=YEL, anim='slam')
sfx(at(47, 'just'), 'slam', .9); reps(T(47), T(48), .9)
_zt = at(48, "that'll") - .1
@scene(48, NP, 'cut')
def z48(c, t):
    a = at(48, 'write') - .1
    if t < _zt: c.move(U(t, T(48), _zt), (960, 540, 1.1), (960, 540, 1.2)); of(c, 5); phone(c, '?', 'UNLOCKS TODAY', bs=300, ss=46); c.spr('o29act', 7, 400, G + 30, 800, **c.breathe()); c.text('YOUR\nNUMBER?', 1470, 300, 110, T(48) + .3, a, col=YEL); c.text('COMMENT +\nSUBSCRIBE', 1470, 300, 100, a, None, col=GRN)
    else: c.move(U(t, _zt, DUR), (960, 640, 1.1), (960, 680, 1.25)); c.bg('cafe29'); c.tint = WARM; push(c, 'o29push', 900, G - 20, 1150, _zt, .8); c.text("THAT'LL BE 10.", 960, 200, 150, _zt, None, col=YEL, anim='slam')
sfx(at(48, 'subscribe'), 'ding', .8); sfx(_zt, 'gong', .5); reps(_zt, DUR - .5, .8)
MUSIC = [(0, T(4), 126, 'am', 'build'), (T(4), T(5), 90, 'maj', 'love'), (T(5), T(14), 124, 'maj', 'up'), (T(14), T(20), 116, 'maj', 'warm'), (T(20), T(22), 124, 'maj', 'up'), (T(22), T(26), 80, 'am', 'sad'), (T(26), T(29), 128, 'maj', 'up'), (T(29), T(32), 96, 'am', 'mystery'), (T(32), T(42), 96, 'maj', 'love'), (T(42), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
