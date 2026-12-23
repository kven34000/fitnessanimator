# NeonFit 31 - What If You Walked 3,000 Miles to Say Sorry to Your Best Friend?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(w31act='mid', th31act='mid', pair31='mid', bike31='mid', people31='feet', props31='mid', tree31='feet')
K.REFH.update(pair31=796)
STORM = (.62, .68, .98); DAWN = (1.06, .93, .85); NT = (.55, .6, .88)
PC = (90, 70, 235)
def walkbg(c, bg, tint=None, dark=0.): c.bg(bg, tint=tint, dark=dark)
def me(c, i, x, h=780, y=G - 10, **k): c.spr('w31act', i, x, y, h, **{**c.breathe(), **k})
def th(c, i, x, h=790, y=G - 10, **k): c.spr('th31act', i, x, y, h, **{**c.breathe(), **k})
def storm(c, dark=0.): c.bg('storm31', dark=dark); c.tint = STORM
def wx(c, bolts=(), n=220): rain(c, n, .3, 46, -26); [lightning(c, b) for b in bolts]
def tent(c, x, y=G - 10, h=360, lit=True): c.shadow(x, y, 560); pic(c, 'props31', 3, x, y, h); (c.glow(x - 20, y - h * .4, 260, (255, 190, 100), .5 + .06 * math.sin(c.t * 5)) if lit else None)
def tree(c, x, y=G - 60, s=1.): c.shadow(x, y, 420 * s); pic(c, 'tree31', 0, x, y + 6, 700 * s)
def chat(c, lines, x=960, y0=230, w=620, t0=None):   # message bubbles that were never sent
    for i, (s, q) in enumerate(lines):
        if c.t < q: continue
        k = pop(c.t, q, .22); y = y0 + i * 120; ww = int(w * k)
        if ww < 60: continue
        cv2.rectangle(c.cv, (int(x - ww / 2), y - 44), (int(x + ww / 2), y + 44), (150, 100, 60), -1); cv2.rectangle(c.cv, (int(x - ww / 2), y - 44), (int(x + ww / 2), y + 44), (240, 220, 200), 4); c.fr(text_fr(s, 46, WHT, 3, F_TITLE, None), x, y, min(1, k), world=False)
def notes(c, t, items, x=960, y=540, h=820, title=None):   # open notebook page with handwriting; items = (text, time, struck time or None)
    w = int(h * .82); x0, y0 = int(x - w / 2), int(y - h / 2); cv2.rectangle(c.cv, (x0 - 10, y0 - 10), (x0 + w + 10, y0 + h + 10), (30, 44, 66), -1); cv2.rectangle(c.cv, (x0, y0), (x0 + w, y0 + h), (206, 232, 244), -1); [cv2.line(c.cv, (x0 + 20, y0 + 110 + k * 78), (x0 + w - 20, y0 + 110 + k * 78), (190, 186, 160), 3) for k in range(int((h - 130) / 78) + 1)]
    for i, (s, q, st) in enumerate(items):
        if t < q: continue
        n = len(s) if t > q + .05 * len(s) else int((t - q) / .05) + 1; f = text_fr(s[:n], 60, (40, 40, 70), 0, F_HAND, None); yy = y0 + 84 + i * 78; c.fr(f, x0 + 40 + f.w / 2, yy, 1, world=False)
        if st and t > st: u = U(t, st, st + .25); g = text_fr(s, 60, (40, 40, 70), 0, F_HAND, None); cv2.line(c.cv, (x0 + 34, yy + 2), (int(x0 + 34 + (g.w + 14) * u), yy - 6), (60, 50, 220), 9, cv2.LINE_AA)
# ---------- ROUTE ----------
MK = [(T(11), 0), (T(12), 8), (T(13), 16), (T(15), 60), (T(17), 480), (T(21), 1000), (T(22), 1150), (T(26), 1500), (T(30), 1500)]
HON = [(T(11) + 1.8, T(16)), (T(17) + 1.8, T(19)), (T(20), T(21)), (T(21) + 1.8, T(23)), (T(27), T(29))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    k = max(i for i, m in enumerate(MK) if t >= m[0]); q0, a = MK[k]; q1, b = MK[k + 1] if k + 1 < len(MK) else (q0 + 1, a); n = lerp(a, b, U(t, q0, q1)); x = 1920 - 620; box(c, x, 36, 580, 150); label(c, f'MILES: {int(n):,}', x + 292, 88, 62, YEL)
    y = 150; cv2.line(c.cv, (x + 70, y), (x + 510, y), (150, 150, 150), 8, cv2.LINE_AA); cv2.line(c.cv, (x + 510, y), (int(x + 510 - 440 * n / 3000), y), (90, 235, 100), 10, cv2.LINE_AA); cv2.circle(c.cv, (int(x + 510 - 440 * n / 3000), y), 15, (40, 140, 255), -1, cv2.LINE_AA); label(c, 'CA', x + 36, y, 34); label(c, 'NY', x + 546, y, 34)
kit.OVER.append(hud)
def stp(t0, t1, cy=1., g=.45, name='step'): every(t0 + cy / 4, t1, cy / 2, name, g)
# ================= HOOK =================
@scene(0, 1, None, walk=(1.0, 270))
def h0(c, t): q = at(0, 'to') - .1; c.cam(960, 580, lerp(1.0, 1.14, U(t, 0, T(1)))); c.bg('sidekansas31'); c.tint = WARM; c.walk('w31walk', 960, G - 20, 690); c.text('3,000 MILES', 960, 125, 150, at(0, 'three') - .1, q, col=YEL, anim='slam'); c.text("TO SAY 'SORRY'", 960, 125, 130, q, None, col=YEL)
stp(0, T(1)); sfx(at(0, 'three'), 'slam', 1.); sfx(at(0, 'sorry'), 'reveal', .7)
@scene(1, 2, 'cut')
def h1(c, t):
    a, b = at(1, 'eleven') - .1, at(1, 'six') - .1; c.move(U(t, T(1), T(2)), (960, 540, 1.05), (960, 540, 1.18)); c.bg('sidekansas31', blur=6, dark=.2); f = sheet('props31').fr[0]; c.fr(f, 960, 1010, 940 / f.h); u = U(t, T(1) + .2, b); P0, P1 = (1230, 330), (700, 640); pts = [(lerp(P0[0], P1[0], k / 30), lerp(P0[1], P1[1], k / 30) + 60 * math.sin(k * .5)) for k in range(int(30 * u) + 1)]
    [cv2.circle(c.cv, tuple(int(v) for v in c.P(*p)), 13, (40, 40, 230), -1, cv2.LINE_AA) for p in pts]; c.text('11 STATES', 380, 250, 100, a, None, col=YEL); c.text('6,000,000\nSTEPS', 1560, 300, 110, b, None, col=GRN)
every(T(1) + .2, at(1, 'six'), .15, 'tick', .6); sfx(at(1, 'eleven'), 'pop', .8); sfx(at(1, 'six'), 'slam', .8)
@scene(2, 3, 'cut')
def h2(c, t): a, b = at(2, 'and') - .1, at(2, 'and', 1) - .1; c.move(U(t, T(2), T(3)), (960, 560, 1.1), (900, 500, 1.35)); c.bg('ny31'); c.tint = WARM; me(c, 2 if t < b else 6, 760, 800); (pic(c, 'props31', 0, 1420, 700, 360, rot=4 * math.sin(t * 3)) if at(2, 'bad') - .1 < t < a else None); say(c, 'HEY THEO, I...', 1400, 280, a, b, size=84, col=(200, 140, 20)); c.text('X', 1400, 290, 240, b, None, col=RED, anim='slam')
sfx(at(2, 'bad'), 'paper', 1.); sfx(a_ := at(2, 'and') - .1, 'pop', .8); sfx(at(2, 'and', 1), 'thud', .9)
@scene(3, 4, 'cut')
def h3(c, t): q = at(3, 'with') - .1; storm(c); c.move(U(t, T(3), T(4)), (960, 560, 1.0), (900, 680, 1.4)); storm(c); (me(c, 5, 900, 760) if t < q else me(c, 4, 900, 600)); wx(c, (T(3) + .3, q)); c.text('MONTH 4', 430, 200, 120, T(3) + .1, q, col=YEL)
sfx(T(3), 'rain:8', 1.); sfx(T(3) + .4, 'thunder', .9); sfx(at(3, 'hole'), 'low', .8)
def light(c, x, y, r=60): c.glow(x, y, r * 4, (255, 240, 180), .8 + .1 * math.sin(c.t * 9)); c.glow(x, y, r, (255, 255, 240), 1.)
@scene(4, 5, 'cut')
def h4(c, t): q = at(4, 'walking') - .1; storm(c, .2); u = U(t, T(4), T(5)); c.move(u, (960, 560, 1.1), (960, 600, 1.35)); storm(c, .2); s = lerp(.25, .42, u); c.spr('th31act', 0, 1000, 660 + 120 * u, 790 * s, flip=True, tint=(.12, .13, .2)); light(c, 960, 560 + 90 * u, 34 + 26 * u); wx(c, (q,), 170)
sfx(T(4), 'mystery', .8); sfx(at(4, 'walking'), 'thunder', .7)
# ================= WHY =================
card(T(5), 'THEO', 'AND YOU', 1.6)
@scene(5, 6, 'whip', walk=(.9, 330))
def a5(c, t): c.cam(960, 620, lerp(1.05, 1.2, U(t, T(5), T(6)))); c.bg('sidetown', tint=(1.05, .95, .85)); c.tint = SUNSET; f = sheet('bike31').fr[int((t / .9 % 1) * 8)]; c.shadow(960, G - 15, 760); c.fr(f, 960, G - 15 - 5 * abs(math.sin(t * 7)), 1.42); say(c, 'LEFT! LEFT!', 1420, 330, at(5, 'gave') - .1, None, size=80, col=(200, 140, 20))
sfx(at(5, 'one'), 'bell', .4); sfx(at(5, 'gave'), 'pop', .8)
@scene(6, 7, 'cut')
def a6(c, t): a, b = at(6, 'you') - .1, at(6, 'you', 1) - .1; c.move(U(t, T(6), T(7)), (960, 540, 1.1), (960, 520, 1.3)); c.bg('sidetown', dark=.05); c.tint = WARM; c.spr('people22', 0, -500, G, 10, shadow=False); (th(c, 7, 960, 800) if t < a else me(c, 2, 960, 800)); c.text('CALIFORNIA', 1420, 250, 100, at(6, 'california') - .1, a, col=YEL); say(c, "I'LL VISIT!", 1420, 250, a, b, size=90, col=(200, 140, 20)); c.text('6 YEARS', 1420, 260, 150, b, None, col=YEL, anim='slam')
sfx(at(6, 'california'), 'pop', .8); sfx(at(6, 'you'), 'pop', .8); sfx(at(6, 'you', 1), 'low', .9)
def phone(c, x, y, h, col=(240, 236, 232)): w = h * .5; [cv2.rectangle(c.cv, (int(x - w / 2 - e), int(y - h / 2 - e)), (int(x + w / 2 + e), int(y + h / 2 + e)), k, -1) for e, k in ((16, (24, 18, 20)), (0, col))]
@scene(7, 8, 'cut')
def a7(c, t):
    a, b = at(7, 'you') - .1, at(7, 'so') - .15; c.move(U(t, T(7), T(8)), (960, 540, 1.1), (960, 540, 1.25)); c.bg('bed23', blur=4 if t > a else 1, dark=.3); c.tint = NT
    if t < a: th(c, 4, 960, 820)
    else: phone(c, 960, 480, 800); label(c, 'THEO', 960, 150, 56, (60, 60, 70)); chat(c, [('SO SORRY.', b), ('CALL YOU', at(7, 'call', 1) - .1), ('TOMORROW.', at(7, 'tomorrow') - .1)], 960, 330, 360); c.text('BUSY', 430, 260, 130, a, b, col=YEL)
sfx(T(7), 'sad', .3) if False else None; sfx(at(7, 'you'), 'low', .7); [sfx(at(7, w, n), 'pop', .7) for w, n in (('so', 0), ('call', 1), ('tomorrow', 0))]
@scene(8, 9, 'cut')
def a8(c, t): c.move(U(t, T(8), T(9)), (960, 540, 1.2), (960, 540, 1.35)); c.bg('bed23', blur=5, dark=.45); c.text("YOU DIDN'T.", 960, 430, 190, T(8) + .1, None, col=YEL)
sfx(T(8) + .1, 'boom', .8)
@scene(9, 10, 'cut')
def a9(c, t): a = at(9, "you've") - .1; b = at(9, 'you') - .1 if False else at(9, 'never') - .3; d = at(9, 'they') - .1; c.move(U(t, T(9), T(10)), (960, 540, 1.1), (960, 540, 1.2)); c.bg('bed23', blur=5, dark=.35); c.text('3 YEARS', 960, 400, 200, T(9) + .1, a, col=YEL, anim='slam'); (chat(c, [('HEY THEO', a), ('LONG TIME NO SEE', a + .3), ('HAPPY BIRTHDAY!', a + .6), ('HEY MAN', a + .9), ('ABOUT YOUR MOM...', a + 1.2)], 960, 180, 700), c.text('40 MESSAGES', 1590, 250, 74, a + .4, b, col=WHT), c.text('SENT: 0', 1570, 260, 110, b, d, col=YEL, anim='slam'), c.text('CHEAP.', 1570, 260, 120, d, None, col=YEL)) if t > a else None
sfx(T(9) + .1, 'slam', .8); [sfx(at(9, "you've") + .3 * k, 'pop', .5) for k in range(5)]; sfx(at(9, 'never'), 'thud', .8); sfx(at(9, 'they'), 'low', .7)
@scene(10, 11, 'cut')
def a10(c, t): q = at(10, 'you', 1) - .1; c.move(U(t, T(10), T(11)), (960, 580, 1.1), (900, 500, 1.35)); c.bg('ny31'); c.tint = WARM; me(c, 6 if t < q else 2, 860, 800); c.text('IF I WALK...', 1400, 240, 96, at(10, 'if') - .1, at(10, "i'll") - .1, col=YEL); c.text("I'LL FIND\nTHE WORDS", 1400, 280, 104, at(10, "i'll") - .1, None, col=GRN)
sfx(at(10, 'shoes'), 'step', .9); sfx(at(10, 'if'), 'pop', .7); sfx(at(10, "i'll"), 'reveal', .8)
# ================= WEEK 1 =================
card(T(11), 'WEEK 1', 'NEW YORK', 1.6)
@scene(11, 12, 'whip')
def b11(c, t): q = at(11, 'you', 1) - .1; c.move(U(t, T(11), T(12)), (960, 560, 1.05), (960, 600, 1.3)); c.bg('ny31'); c.tint = WARM; (c.walk('w31walk', lerp(300, 1100, U(t, T(11), q)), G - 10, 760) if t < q else me(c, 0, 960, 800)); c.text('HERO', 460, 220, 150, at(11, 'hero') - .1, None, col=YEL); (c.flash(at(11, 'picture'), .25) if t > at(11, 'picture') else None)
stp(T(11), at(11, 'you', 1)); sfx(at(11, 'hero'), 'reveal', .7); sfx(at(11, 'picture'), 'click', 1.3)
@scene(12, 13, 'cut')
def b12(c, t): c.move(U(t, T(12), T(13)), (960, 640, 1.2), (980, 700, 1.5)); c.bg('sideohio31'); c.tint = WARM; me(c, 4, 960, 620); c.text('FEET: 0/10', 480, 220, 110, at(12, "don't") - .1, None, col=YEL); [c.glow(1080 + k * 70, 880, 90, (255, 60, 40), .5 + .2 * math.sin(t * 9 + k)) for k in (0, 1)]
sfx(at(12, "don't"), 'low', .8)
_b13 = [at(13, 'three') - .1, at(13, 'a', 1) - .1, at(13, 'a', 2) - .1, at(13, 'on') - .1]
@scene(13, 14, 'cut')
def b13(c, t):
    if t < _b13[3]:
        c.move(U(t, T(13), _b13[3]), (960, 540, 1.05), (960, 540, 1.15)); c.bg('sideohio31', blur=5); [pic(c, *a, rot=3 * math.sin(t * 3 + i)) for i, (a, q) in enumerate(((('props29', 6, 420, 760, 330), _b13[0]), (('props31', 1, 960, 760, 400), _b13[1]), (('props31', 1, 1500, 760, 400), _b13[2]))) if t > q]; [c.text(s, x, 250, 80, q, None, col=col) for s, x, q, col in (('3 BOOKS', 420, _b13[0], WHT), ('A PAN', 960, _b13[1], YEL), ('A 2ND PAN', 1500, _b13[2], YEL))]
    else: c.move(U(t, _b13[3], T(14)), (960, 560, 1.15), (960, 520, 1.35)); c.bg('sideohio31'); c.tint = WARM; me(c, 1, 700, 790); c.spr('people31', 3, 1260, G - 10, 810, flip=True, **c.breathe()); c.text('?!', 1680, 360, 150, at(13, 'surprised') - .1, None, col=YEL)
K.ANCH.update(props29='mid'); [sfx(q, 'clank', .8) for q in _b13[:3]]; sfx(at(13, 'surprised'), 'pop', .9)
_b14 = [T(14) + .7, at(14, 'change') - .1, at(14, 'eat') - .1]
@scene(14, 15, 'cut', walk=(.95, 290))
def b14(c, t): c.cam(960, 600, 1.05); c.bg('sideohio31'); c.tint = WARM; c.walk('w31walk', 560, G - 15, 780); [c.text(s, 1340, 330 + 140 * i, 78, q, None, col=(YEL, WHT, GRN)[i]) for i, (s, q) in enumerate(zip(('1. WALK EARLY', '2. DRY SOCKS AT NOON', '3. EAT BEFORE HUNGRY'), _b14))]
stp(T(14), T(15), .95); [sfx(q, 'pop', .8) for q in _b14]
@scene(15, 16, 'cut', walk=(.85, 340))
def b15(c, t): q = [T(15), at(15, 'twelve') - .1, at(15, 'eighteen') - .1]; k = max(i for i in range(3) if t >= q[i]); c.cam(960, 580, lerp(1.05, 1.2, U(t, T(15), T(16)))); c.bg('sideohio31'); c.tint = WARM; c.walk('w31walk', 1060, G - 15, 780); c.text(('8', '12', '18')[k], 430, 300, 300, q[k], None, col=(WHT, YEL, GRN)[k], anim='slam'); c.text('MILES A DAY', 430, 480, 70, T(15) + .1, None)
stp(T(15), T(16), .85); sfx(at(15, 'twelve'), 'slam', .8); sfx(at(15, 'eighteen'), 'slam', .9)
_16 = [at(16, 'hey') - .1, at(16, 'no') - .1, at(16, 'hey', 1) - .1]
@scene(16, 17, 'cut')
def b16(c, t):
    if t < _16[0] - .3: c.move(U(t, T(16), _16[0]), (960, 580, 1.05), (960, 640, 1.25)); c.bg('sideohio31', tint=(.36, .4, .66)); c.tint = NT; tent(c, 960)
    else: c.cam(960, 540, 1.1); c.bg('sideohio31', tint=(.36, .4, .66), blur=5); notes(c, t, [("Hey Theo, I'm sorry I", _16[0], _16[1]), ('Hey Theo, I was in', _16[2], None), ('the area.', at(16, 'area') - .3, T(17) - .5)])
sfx(at(16, 'tent'), 'pop', .5); sfx(_16[0], 'scribble', .9); sfx(_16[1], 'thud', .7); sfx(_16[2], 'scribble', .9); sfx(at(16, 'area'), 'scribble', .7); sfx(T(17) - .5, 'thud', .6)
# ================= MONTH 2 =================
card(T(17), 'MONTH 2', 'OHIO', 1.6)
@scene(17, 18, 'whip', walk=(.8, 380))
def d17(c, t): c.cam(960, 590, lerp(1.05, 1.18, U(t, T(17), T(18)))); c.bg('sideohio31'); c.tint = WARM; c.walk('w31walk', 960, G - 15, 800); c.glow(970, 850, 200, (90, 255, 130), .35 + .1 * math.sin(t * 6)); c.text('LEGS 2.0', 430, 230, 130, at(17, 'legs') - .1, at(17, 'twenty') - .1, col=GRN); c.text('20 MILES', 430, 230, 130, at(17, 'twenty') - .1, None, col=YEL, anim='slam')
stp(T(17), T(18), .8); sfx(at(17, 'legs'), 'magic', .6); sfx(at(17, 'twenty'), 'slam', .8)
@scene(18, 19, 'cut')
def d18(c, t): a, b = at(18, 'you', 1) - .1, at(18, 'and') - .1; c.move(U(t, T(18), T(19)), (960, 560, 1.05), (1000, 520, 1.25)); c.bg('sideohio31'); c.tint = WARM; me(c, 6 if t < a else 2, 520, 780); [c.spr('people31', n, x, G - 20, h, **c.breathe()) for n, x, h in ((1, 1000, 820), (0, 1290, 740), (6, 1600, 760))]; say(c, 'WHERE TO?', 960, 90, at(18, 'asks') - .1, a, size=62); c.text('...', 800, 170, 170, b, None, col=WHT, anim='fade')
sfx(at(18, 'asks'), 'pop', .8); sfx(at(18, 'quiet'), 'low', .7)
_nm = ['Anna', 'my brother Joe', 'Mrs. Lee', 'Dad', 'Sam from school', 'Grandma Rose', 'Mike', 'my daughter']
@scene(19, 20, 'cut')
def d19(c, t):
    q = at(19, 'everybody') - .1; seq = (7, 2, 4)
    if t < q: k = min(2, int((t - T(19)) / ((q - T(19)) / 3))); c.cam(960, 480, 1.5); c.bg('sideohio31', blur=3); c.tint = SUNSET; c.spr('people31', seq[k], 860, G - 10, 820, **c.breathe()); c.text(('"ANNA"', '"JOE"', '"SAM"')[k], 1450, 330, 130, T(19) + k * (q - T(19)) / 3, None, col=YEL)
    else: c.move(U(t, q, T(20)), (960, 560, 1.05), (960, 560, 1.12)); c.bg('sideohio31'); c.tint = SUNSET; [c.spr('people31', n, 170 + 226 * i, G - 20, 700) for i, n in enumerate((0, 1, 2, 3, 4, 5, 6, 7))]
[sfx(T(19) + k * (at(19, 'everybody') - .1 - T(19)) / 3, 'pop', .7) for k in range(3)]; sfx(at(19, 'everybody'), 'low', .8)
@scene(20, 21, 'cut')
def d20(c, t): q = at(20, 'by') - .1; d = (q - T(20)) / 8; c.cam(960, 540, 1.1); c.bg('sideohio31', blur=6, tint=SUNSET); notes(c, t, [(s, T(20) + .1 + i * d, None) for i, s in enumerate(_nm)], 700); c.text('30', 1450, 420, 330, q, None, col=YEL, anim='slam'); c.text('NAMES', 1450, 600, 100, q, None)
every(T(20) + .1, at(20, 'by'), .35, 'scribble', .5); sfx(at(20, 'thirty'), 'slam', .8)
# ================= MONTH 3 =================
card(T(21), 'MONTH 3', 'MISSOURI', 1.6)
def dog(c, x, h=300, y=G - 15): c.shadow(x, y, 330); pic(c, 'props31', 8, x, y - 12 * abs(math.sin(c.t * 9)), h, rot=2.5 * math.sin(c.t * 9), flip=True)
@scene(21, 22, 'whip', walk=(.9, 320))
def e21(c, t): q = at(21, 'he') - .1; c.cam(960, 600, lerp(1.05, 1.2, U(t, T(21), T(22)))); c.bg('sideohio31', tint=(1.06, .96, .82)); c.tint = WARM; c.walk('w31walk', 1080, G - 15, 780); dog(c, 700); c.text('2 DAYS', 420, 330, 110, at(21, 'two') - .1, q, col=YEL); c.text('NO COMMENT', 440, 330, 90, q, None, col=WHT)
stp(T(21), T(22), .9); sfx(at(21, 'dog'), 'bark', .9); sfx(at(21, 'he') + .3, 'bark', .7)
@scene(22, 23, 'cut', walk=(.9, 320))
def e22(c, t):
    a, b = at(22, 'you') - .1, at(22, 'in', 1) - .1; u = U(t, a, T(23)); c.cam(960, 560, 1.0); k = (1.06 - .02, 1., .92) if t < b else SUNSET; c.bg('sidekansas31', tint=lerp_t((1, 1, 1), (1.1, .78, .62), U(t, b - .3, b + .5))); c.tint = k; tree(c, lerp(1750, 1250, u), G - 90, lerp(.22, .85, u)) if t > a else None; c.walk('w31walk', 620, G - 15, 740); c.text('FLAT.', 440, 220, 160, at(22, 'flat') - .1, a, col=YEL); c.text('8:00 AM', 330, 230, 110, a, b); c.text('7:00 PM', 330, 230, 110, b, None, col=YEL)
def lerp_t(a, b, u): return tuple(lerp(x, y, u) for x, y in zip(a, b))
stp(T(22), T(23), .9); sfx(at(22, 'flat'), 'thud', .8); sfx(at(22, 'tree'), 'pop', .7); sfx(at(22, 'in', 1), 'reveal', .6)
@scene(23, 24, 'cut')
def e23(c, t): a, b = at(23, 'you', 1) - .1, at(23, 'the', 2) - .1; c.move(U(t, T(23), T(24)), (960, 560, 1.05), (1040, 520, 1.25)); c.bg('sidekansas31', tint=(1.08, .84, .7)); c.tint = SUNSET; tree(c, 1320, G - 60, 1.25); me(c, 2, 700, 780); c.text('THEO', 1320, 720, 80, at(23, 'theo') - .1, None, col=YEL, world=True); say(c, "HEY THEO, I'M...", 620, 130, a, b, size=70, col=(200, 140, 20)); c.text('...', 1330, 160, 170, b, None, col=WHT, anim='fade')
sfx(at(23, 'theo'), 'pop', .8); sfx(at(23, 'you', 1), 'pop', .6); sfx(at(23, 'impressed') - .5, 'low', .6)
@scene(24, 25, 'cut')
def e24(c, t): a, b = at(24, 'he') - .1, at(24, 'three') - .1; d = at(24, 'i') - .1; c.move(U(t, T(24), T(25)), (960, 580, 1.1), (960, 680, 1.6)); c.bg('sidekansas31', tint=(.3, .35, .6)); c.tint = NT; tent(c, 960, h=420); c.text("HE WON'T OPEN", 960, 200, 104, a, b, col=YEL); c.text('3 YEARS', 960, 200, 130, b, at(24, 'could') - .2, col=YEL)
sfx(at(24, 'he'), 'low', .8); sfx(at(24, 'three'), 'thud', .7); every(T(24), T(25), .6, 'clock', .5)
@scene(25, 26, 'cut')
def e25(c, t): c.move(U(t, T(25), T(26)), (960, 540, 1.1), (960, 540, 1.2)); c.bg('sidekansas31', tint=(.3, .35, .6), blur=5); u = U(t, T(25), T(26)); X, Y = lerp(200, 1700, u), 520 - 260 * u; cv2.line(c.cv, (100, 540), (int(X), int(Y) + 20), (200, 190, 180), 6, cv2.LINE_AA); plane(c, X, Y); c.text('6 HOURS.', 960, 720, 170, at(25, 'six') - .1, None, col=YEL, anim='slam')
def plane(c, x, y, s=1.3):
    for e, col in ((8, (28, 24, 26)), (0, (238, 236, 232))):
        for pts in (((-120, 0), (90, -14), (130, 4), (90, 18), (-110, 18)), ((-20, 8), (-80, 90), (-40, 92), (40, 10)), ((-108, 6), (-140, -56), (-112, -58), (-74, 2))): p = np.array([[x + a * s, y + b * s] for a, b in pts], np.int32); cv2.fillPoly(c.cv, [p], col, cv2.LINE_AA); (cv2.polylines(c.cv, [p], True, col, 2 * e, cv2.LINE_AA) if e else None)
sfx(T(25), 'engine', .5); sfx(at(25, 'six'), 'slam', .9)
# ================= STORM =================
card(T(26), 'MONTH 4', 'KANSAS', 1.6)
@scene(26, 27, 'whip')
def f26(c, t): q = at(26, 'and') - .1; a = at(26, 'the') - .1; storm(c); c.move(U(t, T(26), T(27)), (960, 560, 1.05), (900, 600, 1.25)); c.tremble(3); storm(c); me(c, 5, 760, 780); u = max(0, t - at(26, 'takes')); (c.shadow(1300, G - 10, 1, 0), pic(c, 'props31', 3, 1200 + 900 * u, G - 20 - 700 * u * min(1, u + .3), 340, rot=200 * u)); wx(c, (T(26) + .2, a), 240); c.text('BYE, TENT', 480, 210, 100, q, None, col=YEL)
sfx(T(26), f'rain:{T(35) - T(26):.0f}', .9); sfx(T(26) + .3, 'thunder', 1.); sfx(at(26, 'takes'), 'whoosh', 1.); sfx(at(26, 'takes') + .3, 'whoosh', .8)
@scene(27, 28, 'cut')
def f27(c, t):
    a, b, d = at(27, "it's") - .1, at(27, "you're") - .1, at(27, 'and') - .1; storm(c, .1)
    if t < a: c.move(U(t, T(27), a), (960, 560, 1.1), (960, 560, 1.3)); c.bg('storm31', blur=6, dark=.2); pic(c, 'props31', 2, 960, 860, 600, rot=4 * math.sin(t * 5))
    elif t < b: c.move(U(t, a, b), (960, 560, 1.2), (960, 540, 1.3)); storm(c, .05); me(c, 5, 900, 800)
    else: c.move(U(t, b, T(28)), (960, 560, 1.0), (960, 560, 1.08)); storm(c, .15); me(c, 6, 960, 560); c.text('1,500 MI\nHOME', 400, 330, 110, b, None, col=YEL); cv2.arrowedLine(c.cv, (760, 700), (560, 700), (90, 220, 255), 16, cv2.LINE_AA, tipLength=.3); (c.text('1,500 MI\nTHEO', 1520, 420, 110, d, None, col=YEL), cv2.arrowedLine(c.cv, (1160, 700), (1360, 700), (90, 220, 255), 16, cv2.LINE_AA, tipLength=.3)) if t > d else None
    wx(c, (a,), 230)
sfx(at(27, 'opens'), 'creak', 1.); sfx(at(27, "it's") + .2, 'thunder', .8); sfx(at(27, "you're"), 'thud', .8); sfx(at(27, 'and'), 'thud', .9)
@scene(28, 29, 'cut')
def f28(c, t): storm(c, .15); c.move(U(t, T(28), T(29)), (960, 640, 1.2), (980, 700, 1.6)); storm(c, .15); me(c, 4, 960, 620); wx(c, (), 230)
sfx(at(28, 'sit'), 'thud', .8); sfx(at(28, 'stupid'), 'low', .9)
@scene(29, 30, 'cut')
def f29(c, t): a = at(29, 'the') - .1; storm(c, .25); c.move(U(t, T(29), T(30)), (960, 560, 1.1), (960, 520, 1.6)); storm(c, .25); k = U(t, a, a + .5); light(c, 960, 590, 10 + 14 * k + 2 * math.sin(t * 12)) if k > 0 else None; wx(c, (), 230); c.text('A LIGHT', 430, 220, 110, a + .3, None, col=YEL)
sfx(at(29, 'light'), 'reveal', .9); sfx(at(29, 'flashlight'), 'click', .9)
@scene(30, 31, 'cut')
def f30(c, t): u = U(t, T(30), T(31)); a = at(30, 'with') - .1; storm(c, .2); c.move(u, (960, 580, 1.1), (960, 600, 1.4)); storm(c, .2); s = lerp(.3, .62, u); c.spr('th31act', 0, 1000, 680 + 200 * u, 790 * s, flip=True, tint=(.16, .17, .26) if t < a else (.34, .37, .55)); light(c, 1000 - 110 * s * 1.6, 680 + 200 * u - 440 * s, 30 + 26 * u); wx(c, (a,), 210); c.text('TERRIBLE HAT', 470, 210, 100, at(30, 'terrible') - .1, None, col=YEL)
stp(T(30), T(31), 1.); sfx(at(30, 'with') + .2, 'thunder', .8); sfx(at(30, 'hat'), 'pop', .8)
@scene(31, 32, 'cut')
def f31(c, t): q = at(31, 'you') - .1; storm(c, .05); c.move(U(t, T(31), T(32)), (960, 560, 1.05), (960, 540, 1.2)); storm(c, .05); c.tint = (.8, .84, 1.05); th(c, 1 if t < q else 1, 1330, 790, flip=True); me(c, 6, 580, 790); wx(c, (q,), 170)
sfx(at(31, 'he'), 'thud', .8); sfx(at(31, 'you'), 'heart', 1.3)
@scene(32, 33, 'cut')
def f32(c, t):
    a, b = at(32, 'he', 1) - .1, at(32, "he's", 1) - .1; storm(c, .1); c.tint = (.86, .88, 1.05)
    if t < b: c.move(U(t, T(32), b), (1000, 460, 1.4), (1000, 360, 1.75)); storm(c, .1); c.tint = (.86, .88, 1.05); th(c, 1, 960, 800); wx(c, (), 150); c.text('A BEARD', 430, 300, 110, a, None, col=YEL)
    else: c.move(U(t, b, T(33)), (960, 740, 1.3), (960, 780, 1.6)); storm(c, .1); c.tint = (.86, .88, 1.05); th(c, 6, 1260, 600, flip=True); me(c, 4, 640, 600); wx(c, (), 150); c.text('SAME HOLE', 960, 200, 130, b + .2, None, col=YEL, anim='slam')
sfx(at(32, 'he', 1), 'pop', .7); sfx(at(32, 'same'), 'boom', .8)
@scene(33, 34, 'cut')
def f33(c, t): a, b, d = at(33, "you've", 1) - .1, at(33, 'you') - .1, at(33, 'and') - .1; b = at(33, 'open') - .3; storm(c, .1); c.move(U(t, T(33), T(34)), (700, 560, 1.2), (640, 380, 1.7)); storm(c, .1); c.tint = (.86, .88, 1.05); me(c, 6, 640, 790); th(c, 1, 1330, 790, flip=True); wx(c, (), 170); c.text('4 MONTHS', 1130, 120, 84, T(33) + .1, a, col=YEL); c.text('PRACTICED ON\nA TREE', 1250, 180, 76, a, b, col=GRN); c.text('0 WORDS', 1450, 230, 130, d, None, col=YEL)
words_sfx(33, ['four', 'practiced']); sfx(at(33, 'and'), 'low', .9)
@scene(34, 35, 'cut')
def f34(c, t): q = at(34, 'i') - .12; storm(c, .05); c.move(U(t, T(34), T(35)), (960, 540, 1.2), (960, 460, 1.5)); storm(c, .05); c.tint = (.9, .92, 1.06); th(c, 1 if t < q else 2, 860, 800); wx(c, (), 130); say(c, 'I WAS IN\nTHE AREA.', 1470, 330, q, None, size=96)
sfx(at(34, 'i'), 'reveal', 1.)
# ================= THE ROAD =================
@scene(35, 36, 'whip')
def g35(c, t): a, b = at(35, 'and') - .1, at(35, 'and', 1) - .1; storm(c); c.move(U(t, T(35), T(36)), (960, 580, 1.1), (960, 520, 1.45)); storm(c); c.tint = (.95, .92, 1.0); c.act('pair31', [(T(35), 2), (a, 1)], 960, G - 10, 800, amp=.02 if t < a else .006, sp=11 if t < a else 2.2); wx(c, (), 90); c.glow(960, 560, 520, (255, 200, 130), .22)
sfx(T(35), 'love', .9); sfx(T(35), 'rain:7', .4)
@scene(36, 37, 'cut')
def g36(c, t): b = at(36, 'you', 1) - .1; q = at(36, 'i') - .1; d = at(36, 'waiting') - .4; e = at(36, "that's") - .1; c.bg('storm31', tint=(1.25, 1.1, 1.15)); c.move(U(t, T(36), T(37)), (960, 620, 1.1), (980, 600, 1.25)); c.bg('storm31', tint=(1.25, 1.1, 1.15)); c.tint = (.85, .8, .95); c.spr('pair31', 3, 960, G - 10, 560 * 796 / 649, **c.breathe()); fire(c, 960, G - 5) if False else None; say(c, '"CALL YOU TOMORROW"', 960, 150, b, q, size=70); say(c, "I COULD'VE CALLED TOO.", 960, 150, q, d, size=70); say(c, 'I WAITED FOR YOU\nTO GO FIRST.', 960, 180, d, e, size=66); say(c, 'STUPID THING\nTO WAIT FOR.', 960, 180, e, None, size=66)
sfx(at(36, 'you', 1), 'pop', .6); sfx(at(36, 'i'), 'pop', .6); sfx(at(36, "that's"), 'low', .5)
@scene(37, 38, 'cut')
def g37(c, t): a = at(37, 'on') - .1; b = at(37, 'he', 1) - .1; c.move(U(t, T(37), T(38)), (960, 540, 1.05), (960, 540, 1.15)); c.bg('sidekansas31', blur=6, dark=.15); \
    (th(c, 5, 960, 820), c.text('ALSO A PAN.', 1480, 260, 100, b, None, col=YEL)) if t > b else (route(c, U(t, T(37), b)), c.text('SAME DAY', 960, 230, 130, a, None, col=YEL))
def route(c, u):
    y = 640; cv2.line(c.cv, (260, y), (1660, y), (230, 230, 230), 12, cv2.LINE_AA); x0, x1 = lerp(1660, 975, ease(u)), lerp(260, 945, ease(u)); cv2.line(c.cv, (1660, y), (int(x0), y), (40, 140, 255), 18, cv2.LINE_AA); cv2.line(c.cv, (260, y), (int(x1), y), (230, 150, 60), 18, cv2.LINE_AA); label(c, 'CALIFORNIA', 300, 760, 60); label(c, 'NEW YORK', 1620, 760, 60); label(c, 'KANSAS', 960, 760, 60, YEL)
    for x, n, fl in ((x0, 'w31walk', True), (x1, 'th31walk', False)): s = sheet(n); f = s.fr[int((c.t / .8 % 1) * 8)]; c.fr(f, x + (40 if fl else -40), y - 10, 300 / s.ref, flip=fl, world=False)
stp(T(37), at(37, 'he', 1), .8, .4); sfx(at(37, 'on'), 'reveal', .7); sfx(at(37, 'pan'), 'clank', .9)
@scene(38, 39, 'cut')
def g38(c, t): a, b, d = at(38, 'it') - .1, at(38, "it's") - .1, at(38, 'i') - .1; c.bg('storm31', tint=(1.3, 1.1, 1.1)); c.move(U(t, T(38), T(39)), (960, 560, 1.2), (900, 520, 1.5)); c.bg('storm31', tint=(1.3, 1.1, 1.1)); c.tint = (.9, .84, .95); c.spr('pair31', 0, 960, G - 10, 800, **c.breathe()); c.text('4 WORDS', 960, 150, 110, b, d, col=YEL); say(c, "I SHOULD'VE\nBEEN THERE.", 420, 230, d, None, col=(200, 140, 20), size=70)
sfx(at(38, "it's"), 'pop', .5); sfx(at(38, 'i'), 'love', .9)
@scene(39, 40, 'cut')
def g39(c, t): a, b, d = at(39, "you're") - .1, at(39, 'in') - .1, at(39, 'nobody') - .1; u = U(t, T(39), T(40)); tn = lerp_t((1.3, 1.1, 1.1), (1.9, 1.5, 1.2), u); c.bg('storm31', tint=tn); c.move(u, (960, 620, 1.1), (960, 600, 1.25)); c.bg('storm31', tint=tn); c.tint = lerp_t((.9, .84, .95), (1.05, .92, .85), u); c.spr('pair31', 3, 960, G - 10, 560 * 796 / 649, **c.breathe()); say(c, "YOU'RE HERE NOW.", 960, 150, a, b, size=84); say(c, 'IN KANSAS.', 960, 150, b, d, size=84); say(c, 'NOBODY DOES THAT\nBY ACCIDENT.', 960, 180, d, None, size=70)
sfx(at(39, "you're"), 'reveal', .7); sfx(at(39, 'nobody'), 'pop', .7)
@scene(40, 41, 'whip')
def g40(c, t):
    a, b = at(40, 'and', 1) - .1, at(40, 'a', 1) - .1; b = at(40, 'hundred') - .2
    if t < a: c.move(U(t, T(40), a), (960, 600, 1.1), (960, 560, 1.35)); c.bg('diner31'); c.tint = WARM; c.spr('people31', 0, 320, G - 20, 720); c.spr('pair31', 5, 1000, G - 10, 1060); c.text('11 PANCAKES', 960, 150, 110, at(40, 'eleven') - .1, None, col=YEL)
    else: c.cam(960, 540, 1.1); c.bg('diner31', blur=6); notes(c, t, [(s, a + .12 * i, None) for i, s in enumerate(_nm)], 700); c.text(f'{int(lerp(1, 106, U(t, b - .6, b + .3)))}', 1450, 420, 320, b - .6, None, col=YEL); c.text('NAMES', 1450, 600, 100, b - .6, None)
sfx(T(40) + .1, 'bell', .4); sfx(at(40, 'eleven'), 'slam', .8); sfx(at(40, 'and', 1), 'paper', 1.); sfx(at(40, 'hundred') + .2, 'ding', .8)
@scene(41, 42, 'cut')
def g41(c, t):
    q = at(41, 'it') - .1
    if t < q: c.move(U(t, T(41), q), (960, 600, 1.2), (960, 560, 1.35)); c.bg('diner31'); c.tint = WARM; c.spr('pair31', 6, 960, G - 10, 1060)
    else: c.cam(960, 540, 1.1); c.bg('diner31', blur=6); notes(c, t, [('Call them.', at(41, 'call') - .1, None), ('We checked.', at(41, 'we') - .1, None), ('It works.', at(41, 'it', 1) - .1, None), ('- Theo + me', T(42) - .9, None)], 960, 540, 640); c.glow(960, 540, 600, (255, 220, 150), .2, world=False)
every(T(41) + .5, at(41, 'it'), .7, 'scribble', .6); [sfx(at(41, w), 'scribble', .8) for w in ('call', 'we')]; sfx(at(41, 'works'), 'love', .9)
# ================= HONEST =================
card(T(42), 'HONEST', 'PART', 1.4)
_42 = [at(42, 'five') - .1, at(42, 'about') - .1, at(42, 'four') - .1]
@scene(42, 43, 'whip', walk=(.9, 320))
def z42(c, t): c.cam(960, 600, 1.05); c.bg('sidekansas31'); c.tint = WARM; c.walk('w31walk', 540, G - 20, 770); [c.text(s, 1340, 330 + 140 * i, 84, q, None, col=(YEL, WHT, GRN)[i]) for i, (s, q) in enumerate(zip(('5-7 MONTHS', '20 MILES A DAY', '4-5 PAIRS OF SHOES'), _42))]
stp(T(42), T(43), .9); [sfx(q, 'pop', .8) for q in _42]
@scene(43, 44, 'cut')
def z43(c, t):
    a = at(43, 'if') - .1; c.move(U(t, T(43), T(44)), (960, 540, 1.05), (960, 540, 1.15)); c.bg('sidekansas31', blur=5, dark=.1)
    if t < a: me(c, 4, 960, 640); c.text('NOBODY STARTS\nWITH 20', 960, 200, 100, at(43, 'nobody') - .1, None, col=YEL)
    else:
        n = 1 + int(7 * U(t, at(43, 'add') - .3, T(44) - .6)); box(c, 400, 330, 1120, 520, .75)
        for i in range(n): h = 60 + 50 * i; cv2.rectangle(c.cv, (470 + 130 * i, 780 - h), (570 + 130 * i, 780), (90, 235, 100), -1); label(c, str(2 + i), 520 + 130 * i, 745, 48)
        c.text('START: 2 MILES', 960, 200, 110, at(43, 'two') - .1, None, col=GRN)
sfx(at(43, 'nobody'), 'pop', .7); sfx(at(43, 'two'), 'ding', .7); every(at(43, 'add') - .3, T(44) - .6, .3, 'pop', .4)
_44 = [at(44, 'half') - .1, at(44, 'heart') - .15, at(44, 'sleep') - .15, at(44, 'head') - .15]
@scene(44, 45, 'cut', walk=(.75, 400))
def z44(c, t): c.cam(960, 600, 1.05); c.bg('sideohio31'); c.tint = WARM; c.walk('w31walk', 540, G - 20, 770); [c.text(s, 1370, 300 + 135 * i, (96, 90, 90, 90)[i], q, None, col=(YEL, GRN, GRN, GRN)[i]) for i, (s, q) in enumerate(zip(('30 MIN, BRISK', '+ HEART', '+ SLEEP', '+ HEAD'), _44))]
stp(T(44), T(45), .75); [sfx(q, 'pop', .8) for q in _44]
@scene(45, 46, 'cut', walk=(1., 270))
def z45(c, t): q = at(45, 'you') - .1; b = at(45, 'not') - .1; c.cam(960, 600, lerp(1.05, 1.15, U(t, T(45), T(46)))); c.bg('sideohio31', tint=(1.05, .95, .85)); c.tint = SUNSET; c.walk('w31walk', 780, G - 20, 690); c.walk('th31walk', 1160, G - 20, 700, x0=200); c.text('EYES ON THE ROAD', 960, 120, 92, at(45, 'road') - .5, None, col=YEL)
stp(T(45), T(46), 1.); sfx(at(45, 'road'), 'pop', .7)
@scene(46, 47, 'cut', walk=(1., 270))
def z46(c, t): a, b = at(46, "don't") - .1, at(46, 'ask') - .1; c.cam(960, 600, 1.05); c.bg('sidetown', tint=(1.05, .97, .88)); c.tint = WARM; c.walk('w31walk', 780, G - 20, 690); c.walk('th31walk', 1160, G - 20, 700, x0=200) if t > b else None; c.text('3,000 MILES', 960, 125, 120, a, b, col=WHT); q = U(t, a + .5, a + .8); (cv2.line(c.cv, (600, 155), (int(600 + 720 * q), int(155 - 60 * q)), (60, 50, 235), 22, cv2.LINE_AA) if q > 0 and t < b else None); c.text('AROUND THE BLOCK', 960, 120, 110, b + .2, None, col=GRN)
stp(T(46), T(47), 1.); sfx(at(46, "don't") + .4, 'whoosh', .7); sfx(at(46, 'ask'), 'ding', .8)
@scene(47, 48, 'cut')
def z47(c, t): a, b = at(47, 'say') - .1, at(47, 'they') - .1; c.move(U(t, T(47), T(48)), (960, 560, 1.1), (960, 560, 1.2)); c.bg('sidekansas31', tint=(1.08, .84, .7)); c.tint = SUNSET; c.act('pair31', [(T(47), 0), (b, 1)], 960, G - 10, 700); c.text('SAY IT ANYWAY', 960, 115, 100, a, b, col=YEL); c.text('THEY REMEMBER: YOU CAME', 960, 115, 80, b, None, col=GRN)
sfx(at(47, 'say'), 'slam', .8); sfx(at(47, 'they'), 'love', .8)
_ze = at(48, "we're") - .1
@scene(48, NP, 'cut')
def z48(c, t):
    a = at(48, 'just') - .1; b = at(48, 'and') - .1; c.move(U(t, T(48), DUR), (960, 560, 1.05), (960, 540, 1.2)); c.bg('sidekansas31', tint=(1.08, .84, .7)); c.tint = SUNSET
    (me(c, 2, 700, 780), th(c, 7, 1200, 790)) if t < _ze else c.spr('pair31', 7, 960, G - 10 - 5 * abs(math.sin(t * 5)), 800 * (1 - .12 * U(t, _ze, DUR)))
    c.text("WHO'S YOUR THEO?", 960, 140, 110, T(48) + .3, a, col=YEL); c.text('SEND IT TO THEM', 960, 140, 110, a, b, col=GRN); c.text('SUBSCRIBE', 960, 140, 120, b, _ze, col=GRN); c.text("WE'RE IN THE AREA.", 960, 140, 110, _ze, None, col=YEL)
sfx(at(48, 'just'), 'pop', .8); sfx(at(48, 'subscribe'), 'ding', .8); sfx(_ze, 'reveal', .8)
MUSIC = [(0, T(3), 122, 'maj', 'up'), (T(3), T(5), 100, 'am', 'mystery'), (T(5), T(7), 108, 'maj', 'warm'), (T(7), T(10), 78, 'am', 'sad'), (T(10), T(16), 120, 'maj', 'up'), (T(16), T(18), 110, 'maj', 'warm'), (T(18), T(21), 84, 'am', 'sad'), (T(21), T(24), 116, 'maj', 'warm'), (T(24), T(26), 78, 'am', 'sad'), (T(26), T(29), 120, 'am', 'build'), (T(29), T(33), 88, 'am', 'mystery'), (T(35), T(40), 84, 'maj', 'love'), (T(40), T(42), 108, 'maj', 'warm'), (T(42), DUR, 114, 'maj', 'up')]
if __name__ == '__main__': main()
