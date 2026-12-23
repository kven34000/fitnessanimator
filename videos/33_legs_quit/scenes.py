# NeonFit 33 - What If You Skipped Leg Day for 10 Years, and One Morning Your Legs Quit?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
from stairs import *
import kit
K.ANCH.update(big33='mid', torso33='mid', torso33walk='mid', legs33='mid', legs33run='mid', f33squat='mid', f33act='mid', props33='mid', props31='mid', props36='mid', people22='feet', mom21='feet')
K.REFH.update(big33=780, torso33=832, torso33walk=700, legs33=700, legs33run=600, f33squat=815, f33act=845)
AMB = (1.0, .92, .82); MORN = (1.03, .99, .93); NT = (.62, .66, .92)
def gym(c, tint=None, blur=0, dark=0.): c.bg('gym33', tint=tint, blur=blur, dark=dark); c.tint = NOON
def rm(c, blur=0, dark=0.): c.bg('room19', blur=blur, dark=dark); c.tint = MORN
def kd(c, blur=0): c.bg('kitchenday', blur=blur); c.tint = WARM
def sg(c, blur=0): c.bg('smallgym33', blur=blur); c.tint = (1.02, .9, .82)
def big(c, i, x, h=790, y=G - 10, **k): c.spr('big33', i, x, y, h, **{**c.breathe(), **k})
def tor(c, i, x, h=640, y=G - 10, **k): c.spr('torso33', i, x, y, h, sh_w=h * .5, **{**c.breathe(), **k})
def leg(c, i, x, h=520, y=G - 10, **k): c.spr('legs33', i, x, y, h, sh_w=h * .5, **{**c.breathe(.01, 3), **k})
def fit(c, i, x, h=810, y=G - 10, **k): c.spr('f33act', i, x, y, h, **{**c.breathe(), **k})
def tw(c, x, h=560, cy=.9, y=G - 10): c.cyc = c.cyc or cy; f = int((c.t / cy % 1) * 8); c.spr('torso33walk', f, x, y - 8 * abs(math.sin(c.t * 2 * math.pi / cy)), h, sh_w=h * .7)
def lsq(c, x, h, t0, d, y=G - 10, bar=True):   # the legs squat alone: the barbell lies on the waistband
    q = rep(c.t, t0, d); s = sheet('legs33'); f = s.fr[6 if q > .5 else 8]; k = h / 700; c.shadow(x, y, h * .7); dy = (q - .5) * 60 * k if q > .5 else q * 70 * k; sy = 1 - (.1 * q if q <= .5 else .06 * (q - .5)); c.fr(f, x, y, k, sy=sy)
    if bar: b = s.fr[5]; c.fr(b, x, y - f.h * k * sy + 70 * k, k * 1.05)
def fsq(c, x, h, t0, d, y=G - 10): c.spr('f33squat', cyc8(c.t, t0, d), x, y, h, sh_w=h * .55)
def bus(c, x, y=G - 60, h=330, bob=True): c.shadow(x, y, h * 2.3); pic(c, 'props33', 7, x, y - (3 * abs(math.sin(c.t * 11)) if bob else 0), h)
def dog(c, x, h=330, y=G - 15, fl=False): c.shadow(x, y, 260); pic(c, 'props36', 4, x, y, h, flip=fl)
def postcard(c, i, t0, s='', h=700): k = out3(U(c.t, t0, t0 + .35)); c.fr(sheet('props33').fr[i], 960, 540 + h * .52 + 500 * (1 - k), h * .95 / sheet('props33').fr[i].h, rot=lerp(14, -4, k) + 1.2 * math.sin(c.t * 1.3), world=True)
def back_(c, lines, h=600):   # back of a postcard, written by hand
    w = int(h * 1.5); x0, y0 = 960 - w // 2, 500 - h // 2; cv2.rectangle(c.cv, (x0 - 10, y0 - 10), (x0 + w + 10, y0 + h + 10), (30, 44, 66), -1); cv2.rectangle(c.cv, (x0, y0), (x0 + w, y0 + h), (214, 236, 246), -1); cv2.line(c.cv, (x0 + int(w * .64), y0 + 40), (x0 + int(w * .64), y0 + h - 40), (150, 160, 170), 4); cv2.rectangle(c.cv, (x0 + w - 170, y0 + 40), (x0 + w - 50, y0 + 190), (90, 90, 210), -1); cv2.rectangle(c.cv, (x0 + w - 160, y0 + 50), (x0 + w - 60, y0 + 180), (160, 190, 240), -1); [cv2.line(c.cv, (x0 + int(w * .68), y0 + 300 + 60 * k), (x0 + w - 50, y0 + 300 + 60 * k), (160, 165, 170), 3) for k in range(3)]
    for i, (s, q) in enumerate(lines):
        if c.t < q: continue
        n = min(len(s), int((c.t - q) / .05) + 1); f = text_fr(s[:n], 74, (50, 40, 120), 0, F_HAND, None); c.fr(f, x0 + 50 + f.w / 2, y0 + 130 + i * 110, 1, world=False)
def paper(c, lines, title='', sz=64, h=820, red=False):   # letter / contract on a sheet of paper
    w = int(h * 1.14); x0, y0 = 960 - w // 2, 520 - h // 2; cv2.rectangle(c.cv, (x0 - 10, y0 - 10), (x0 + w + 10, y0 + h + 10), (30, 44, 66), -1); cv2.rectangle(c.cv, (x0, y0), (x0 + w, y0 + h), (206, 232, 244), -1); (c.fr(text_fr(title, 70, (120, 40, 40), 0, F_TITLE, None), 960, y0 + 74, 1, world=False) if title else None)
    for i, (s, q) in enumerate(lines):
        if c.t < q: continue
        n = min(len(s), int((c.t - q) / .045) + 1); f = text_fr(s[:n], sz, (50, 40, 90), 0, F_HAND, None); c.fr(f, x0 + 50 + f.w / 2, y0 + (170 if title else 100) + i * (sz + 32), 1, world=False)
# ---------- YEARS / SKIPPED ----------
YK = [(T(5), 1, 0), (T(7), 1, 1), (at(7, 'headache'), 1, 1), (at(8, 'raining'), 1, 2), (T(9), 1, 52), (T(10), 3, 156), (T(12), 5, 260), (T(13), 10, 520)]
HON = [(T(6), T(9)), (T(9) + .1, T(11)), (T(12) + .1, T(13)), (T(18) + 1.8, T(20)), (T(22) + 1.8, T(24)), (T(27) + 1.8, T(29))]
DK = [(T(18), 1), (T(22), 20), (T(27), 40)]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    x = 1920 - 620
    if t < T(18): y, n = [(y, n) for q, y, n in YK if t >= q][-1]; box(c, x, 36, 580, 150); label(c, f'YEAR {y}', x + 292, 84, 62, YEL); label(c, f'LEG DAYS SKIPPED: {n}', x + 292, 146, 40, WHT)
    else: d = [d for q, d in DK if t >= q][-1]; box(c, x + 120, 36, 460, 150); label(c, f'DAY {d}', x + 352, 84, 62, YEL); label(c, 'LEGS: 0', x + 352, 146, 52, WHT)
kit.OVER.append(hud)
# ================= HOOK =================
_q0 = at(0, 'and') - .1
@scene(0, 1)
def h0(c, t):
    if t < _q0: c.move(U(t, 0, _q0), (960, 560, 1.05), (960, 540, 1.2)); gym(c); big(c, 0, 960, 830); c.text('0 LEG DAYS', 430, 210, 120, at(0, 'leg') - .1, None, col=YEL, anim='slam'); c.text('10 YEARS', 430, 350, 120, at(0, 'ten') - .1, None)
    else: c.move(U(t, _q0, T(1)), (960, 640, 1.15), (960, 680, 1.35)); rm(c); leg(c, 0, 1180, 560, flip=False); tor(c, 7, 640, 760); c.text('YOUR LEGS QUIT', 960, 170, 130, at(0, 'legs') - .1, None, col=YEL, anim='slam')
sfx(at(0, 'leg'), 'slam', .8); sfx(at(0, 'ten'), 'slam', .8); sfx(_q0, 'whoosh', .6); sfx(at(0, 'legs'), 'boom', 1.)
@scene(1, 2, 'cut')
def h1(c, t): a, b = at(1, 'i', 1) - .1, at(1, "there's") - .1; c.move(U(t, T(1), T(2)), (960, 640, 1.2), (1000, 600, 1.35)); rm(c, 0 if t < b else 6); (leg(c, 8, 960, 560) if t < a else leg(c, 0, lerp(960, 1500, U(t, a, b)), 560) if t < b else pic(c, 'props33', 0, 960, 860, 620, rot=3 * math.sin(t * 2))); c.text('WEAK', 450, 230, 150, at(1, 'weak') - .15, a); c.text('GONE.', 450, 230, 170, at(1, 'left') - .15, b, col=YEL, anim='slam')
sfx(at(1, 'left'), 'slam', .8); steps(at(1, 'i', 1), at(1, "there's"), .25); sfx(at(1, 'letter'), 'paper', 1.1)
@scene(2, 3, 'cut')
def h2(c, t): c.move(U(t, T(2), T(3)), (960, 540, 1.1), (960, 540, 1.25)); rm(c, 6, .2); paper(c, [('Dear upper body,', T(2)), ("it's not us.", at(2, "it's") - .1), ("It's you.", at(2, "it's", 1) - .1)], sz=96, h=700)
sfx(T(2), 'scribble', .8); sfx(at(2, "it's"), 'scribble', .8); sfx(at(2, "it's", 1), 'low', .9)
@scene(3, 4, 'cut')
def h3(c, t): q = at(3, 'and') - .1; c.move(U(t, T(3), T(4)), (960, 560, 1.2), (960, 620, 1.45)); rm(c); (tor(c, 5, 960, 800) if t < q else tor(c, 3, 960, 800)); c.glow(960, 640, 260, (255, 220, 130), .4) if t < q else None; c.text('EMPTY PANTS', 1440, 260, 90, at(3, 'two') - .1, None, col=YEL)
sfx(at(3, 'superhero'), 'reveal', .7); sfx(at(3, 'two'), 'pop', .8)
@scene(4, 5, 'cut', walk=(.6, 520))
def h4(c, t): c.cam(960, 640, lerp(1.1, 1.25, U(t, T(4), T(5)))); c.bg('sidetown', tint=(1.05, .95, .85)); c.tint = WARM; bus(c, 960, G - 20, 480); leg(c, 4, 960, 170, G - 180, shadow=False) if False else None; c.text('NO. 9', 960, 170, 110, T(4) + .2, None, col=YEL)
sfx(T(4), 'engine', .8); sfx(at(4, 'bus'), 'bell', .4)
# ================= TEN YEARS =================
card(T(5), 'YEAR 1', 'MONDAY', 1.5)
def bench(c, x=960, y=G - 10): pic(c, 'props33', 4, x, y - 540, None, sc=1.2)
@scene(5, 6, 'whip')
def a5(c, t): c.move(U(t, T(5), T(6)), (960, 580, 1.1), (960, 480, 1.45)); gym(c); big(c, 0, 960, 830); (c.glow(960, 440, 260, (90, 255, 130), .35 + .1 * math.sin(t * 6)) if t > at(5, 'chest') else None); c.text('CHEST DAY', 960, 120, 110, at(5, 'chest') - .1, None, col=GRN) if False else c.text('CHEST DAY', 1480, 240, 96, at(5, 'chest') - .1, None, col=GRN)
sfx(at(5, 'chest'), 'pop', .8)
_6 = [at(6, 'tuesday') - .1, at(6, 'wednesday') - .1, at(6, 'thursday') - .1, at(6, 'friday') - .1]
@scene(6, 7, 'cut')
def a6(c, t):
    c.move(U(t, T(6), T(7)), (960, 560, 1.05), (960, 540, 1.15)); gym(c, blur=2); k = max([i for i in range(4) if t >= _6[i]], default=0); big(c, (5, 0, 5, 1)[k], 1400, 780)
    box(c, 140, 250, 860, 600, .74); [(label(c, d, 330, 320 + 110 * i, 64, WHT), label(c, s, 740, 320 + 110 * i, 64, col) if t >= q else None) for i, (d, s, q, col) in enumerate((('MON', 'CHEST', 0, GRN), ('TUE', 'ARMS', _6[0], GRN), ('WED', 'CHEST', _6[1], GRN), ('THU', 'SHOULDERS', _6[2], GRN), ('FRI', 'LEGS', _6[3], YEL)))]
[sfx(q, 'pop', .8) for q in _6[:3]]; sfx(_6[3], 'low', .8)
@scene(7, 8, 'cut')
def a7(c, t): c.move(U(t, T(7), T(8)), (960, 500, 1.4), (960, 440, 1.7)); gym(c, blur=1); big(c, 1, 960, 820); c.text('OH NO. MY HEAD.', 500, 330, 84, at(7, 'headache') - .2, None, col=YEL)
sfx(at(7, 'headache'), 'low', .7)
@scene(8, 9, 'cut')
def a8(c, t): q = at(8, 'the') - .1; c.move(U(t, T(8), T(9)), (960, 560, 1.15), (960, 540, 1.35)); (c.bg('sidetown', tint=(.7, .75, .85)) if t < q else gym(c)); c.tint = (.85, .88, .95) if t < q else NOON; big(c, 2, 960, 820); (rain(c, 160) if t < q else None); c.text('THE GYM: INSIDE', 1420, 330, 80, q + .2, None, col=YEL)
sfx(T(8), 'rain:3', .7); sfx(at(8, 'inside'), 'pop', .7)
@scene(9, 10, 'cut')
def a9(c, t): q = at(9, 'your', 1) - .1; c.move(U(t, T(9), T(10)), (960, 520, 1.2) if t < q else (960, 820, 1.7), (960, 440, 1.5) if t < q else (960, 800, 1.9)); gym(c); big(c, 0, 960, 820); c.text('JEANS: ???', 420, 260, 110, q + .1, None, col=YEL)
sfx(at(9, 'tight'), 'snap', .8); sfx(at(9, 'your', 1), 'whoosh', .5); sfx(at(9, 'questions'), 'pop', .8)
def cone(c, x, y, s=1.):   # ice cream
    P = lambda a, b: tuple(int(v) for v in c.P(x + a * s, y + b * s)); R = lambda r: max(1, int(r * s * c.z))
    for e, cc in ((10, (24, 24, 34)), (0, (110, 170, 224))): cv2.fillPoly(c.cv, [np.array([P(-95 - e, -330), P(95 + e, -330), P(0, e)], np.int32)], cc, cv2.LINE_AA)
    [cv2.line(c.cv, P(-80 + 40 * k, -326), P(-10 + 14 * k, -40), (80, 130, 190), R(6), cv2.LINE_AA) for k in range(4)]
    for (a, b, r), cc in zip(((-85, -420, 120), (85, -420, 120), (0, -545, 135)), ((200, 190, 250), (190, 235, 250), (120, 150, 235))): cv2.circle(c.cv, P(a, b), R(r + 10), (24, 24, 34), -1, cv2.LINE_AA); cv2.circle(c.cv, P(a, b), R(r), cc, -1, cv2.LINE_AA); cv2.circle(c.cv, P(a - 30, b - 40), R(26), (255, 255, 255), -1, cv2.LINE_AA)
@scene(10, 11, 'cut')
def a10(c, t): a, b = at(10, 'you') - .1, at(10, 'and') - .1; c.move(U(t, T(10), T(11)), (960, 560, 1.05), (960, 580, 1.15)); gym(c, blur=3); big(c, 0, 620, 820); (cone(c, 1330, G - 40, 1.15 * pop(t, at(10, 'ice') - .1, .3)) if t > at(10, 'ice') - .1 else None); (c.glow(620, 900, 150, (255, 80, 60), .6), c.glow(1330, 900, 150, (255, 80, 60), .6)) if t > b else None
sfx(at(10, 'ice'), 'reveal', .8); sfx(at(10, 'stops'), 'thud', .9)
@scene(11, 12, 'cut')
def a11(c, t):
    a, b = at(11, 'they') - .1, at(11, 'they', 1) - .1
    if t < b: c.move(U(t, T(11), b), (960, 760, 1.4), (960, 800, 1.8)); c.bg('stairs27', blur=1); c.tint = NOON; big(c, 6, 960 + (4 * math.sin(t * 40) if t > a else 0), 830); say(c, 'HEY. UP THERE.', 480, 260, T(11) + .4, a, size=70); c.text('*SHAKE SHAKE*', 480, 260, 84, a, None, col=YEL)
    else: c.move(U(t, b, T(12)), (960, 700, 1.3), (960, 720, 1.5)); gym(c, blur=1); big(c, 4, 960, 800); c.text('CRRRK', 450, 260, 150, at(11, 'noise') - .1, None, col=YEL, rot=-6)
sfx(T(11) + .4, 'pop', .7); sfx(at(11, 'they'), 'rattle', .7); sfx(at(11, 'noise'), 'creak', 1.4)
@scene(12, 13, 'cut')
def a12(c, t): a, b = at(12, 'your', 1) - .1, at(12, 'you', 3) - .1; b = at(12, 'you', len([w for w in PW[12] if _y(w[0])]) - 1) - .1; c.move(U(t, T(12), T(13)), (960, 600, 1.1), (960, 640, 1.35)); c.bg('stairs27'); c.tint = NOON; c.shake(a + .4, 16, .4); big(c, 3, 960, 760 if t < a else 760 - 50 * U(t, a, a + .3), sy=1 - .06 * U(t, a, a + .3)); say(c, 'SLIPPERY COUCH!', 480, 280, b, None, size=74, col=(200, 140, 20))
def _y(s): return s.lower().startswith('you')
sfx(at(12, 'knees'), 'snap', .9); sfx(at(12, 'fold'), 'thud', 1.1); sfx(at(12, 'slippery'), 'pop', .8)
@scene(13, 14, 'cut')
def a13(c, t): q = at(13, 'you') - .1; c.move(U(t, T(13), T(14)), (960, 540, 1.05), (960, 540, 1.15)); gym(c, blur=5, dark=.15); c.text(f'{int(lerp(0, 520, out3(U(t, at(13, "five") - .1, at(13, "leg")))))}', 960, 400, 320, at(13, 'five') - .1, q, col=YEL); c.text('LEG DAYS', 960, 600, 120, at(13, 'five') + .3, q); c.text('ATTENDED: 0', 960, 450, 190, q, None, col=WHT, anim='slam'); c.text('10 YEARS', 960, 430, 200, T(13) + .05, at(13, 'five') - .1, col=YEL)
every(at(13, 'five'), at(13, 'leg'), .06, 'click', .5); sfx(at(13, 'you'), 'boom', 1.); sfx(T(13) + .1, 'slam', .8)
# ================= THE LETTER =================
card(T(14), 'FRIDAY', 'LEG DAY 521', 1.6)
@scene(14, 15, 'whip')
def b14(c, t): c.move(U(t, T(14), T(15)), (960, 660, 1.2), (900, 700, 1.4)); rm(c); big(c, 7, 960, 930); c.text('TOO LIGHT.', 1420, 240, 96, at(14, "something's") - .1, None, col=YEL)
sfx(at(14, "something's"), 'mystery', .8)
@scene(15, 16, 'cut')
def b15(c, t):
    a = at(15, 'we') - .1
    if t < at(15, "there's") - .1: c.move(U(t, T(15), a), (900, 680, 1.4), (1060, 760, 1.9)); rm(c); big(c, 7, 960, 930)
    else: c.move(U(t, a, T(16)), (960, 540, 1.1), (960, 540, 1.2)); rm(c, 6, .2); paper(c, [('We asked nicely.', a), ('We asked on the stairs.', at(15, 'we', 1) - .1), ('Goodbye.', at(15, 'goodbye') - .1), ('Left & Right', at(15, 'left') - .1)], sz=80, h=720); [c.fr(sheet('people33foot').fr[0], 0, 0, 1) for _ in ()]
sfx(at(15, 'blanket'), 'whoosh', .6); sfx(at(15, "there's"), 'paper', 1.); [sfx(q, 'scribble', .7) for q in (at(15, 'we'), at(15, 'we', 1), at(15, 'goodbye'), at(15, 'left'))]
@scene(16, 17, 'cut')
def b16(c, t): c.shake(T(16) + .55, 18, .4); c.move(U(t, T(16), T(17)), (960, 700, 1.2), (960, 720, 1.35)); rm(c); u = in2(U(t, T(16), T(16) + .55)); tor(c, 7, lerp(620, 1000, u), 760, lerp(760, G - 10, u), rot=lerp(-40, 0, u), shadow=u >= 1); c.text('EASY.', 1450, 230, 130, at(16, "that's") - .1, None, col=GRN)
sfx(T(16) + .1, 'whoosh', .6); sfx(T(16) + .55, 'drop', .9); sfx(at(16, 'easy'), 'pop', .7)
@scene(17, 18, 'cut')
def b17(c, t):
    q = at(17, 'and') - .1
    if t < q: c.move(U(t, T(17), q), (960, 640, 1.1), (1000, 660, 1.25)); rm(c); tw(c, lerp(620, 1080, U(t, T(17), q)), 600, .8)
    else: b = at(17, 'getting') - .1; c.move(U(t, q, T(18)), (960, 600, 1.05), (1040, 640, 1.2)); c.bg('sidetown', tint=(1.03, .97, .9)); c.tint = WARM; bus(c, 1350, G - 50, 470, False); leg(c, 0, lerp(420, 880, U(t, q, b)) if t < b else 880, 430, G - 8 * abs(math.sin(t * 8)) * (t < b)); c.text('LEFT + RIGHT', 480, 200, 90, at(17, 'two') - .1, None, col=YEL)
steps(T(17), at(17, 'and'), .4, .7, 'thud'); sfx(at(17, 'and'), 'whoosh', .5); steps(at(17, 'two'), at(17, 'getting'), .3); sfx(at(17, 'getting'), 'engine', .7)
# ================= DAY 1 =================
card(T(18), 'DAY 1', 'ONLY ARMS', 1.5)
@scene(18, 19, 'whip')
def d18(c, t): q = at(18, "i've", 1) - .1; c.move(U(t, T(18), T(19)), (960, 580, 1.2), (960, 560, 1.4)); rm(c); tor(c, 5 if t < q else 0, 900, 800); c.text('BEST ARMS\nIN THE CITY', 1430, 330, 92, q, None, col=GRN)
sfx(at(18, 'fine'), 'pop', .7); sfx(at(18, "i've", 1), 'reveal', .7)
_19 = [at(19, 'you', 1) - .1, at(19, 'you', 2) - .1, at(19, 'and') - .1, at(19, 'and', 1) - .1]
@scene(19, 20, 'cut')
def d19(c, t):
    c.move(U(t, T(19), T(20)), (960, 620, 1.08), (960, 600, 1.2)); kd(c); (tw(c, lerp(400, 900, U(t, T(19), _19[0])), 600, .8) if t < _19[0] else tor(c, 0 if t < _19[1] else 1, 900, 760, rot=(3 * math.sin(t * 6) if t > _19[3] else 0)))
    [c.text(s, 1400, 330 + 130 * i, 84, q, None, col=(YEL, WHT, GRN)[i]) for i, (s, q) in enumerate(zip(('HAND 1: CUP', 'HAND 2: FLOOR', 'HAND 3: ???'), _19[1:]))]
steps(T(19), _19[0], .4, .7, 'thud'); [sfx(q, 'pop', .8) for q in _19[1:3]]; sfx(_19[3], 'low', .9)
@scene(20, 21, 'cut')
def d20(c, t): c.shake(T(20) + .5, 14, .4); c.move(U(t, T(20), T(21)), (960, 640, 1.25), (960, 700, 1.4)); kd(c); tor(c, 1 if t < T(20) + .4 else 7, 900, 760, rot=-20 * U(t, T(20), T(20) + .4) if t < T(20) + .4 else 0); (splash_(c, 1150, 940, t - T(20) - .4) if t > T(20) + .4 else None)
def splash_(c, x, y, k):
    r = random.Random(1)
    for i in range(16): a = r.uniform(-2.8, -.3); v = r.uniform(180, 420); X, Y = c.P(x + math.cos(a) * v * k, y + math.sin(a) * v * k + 700 * k * k); (cv2.circle(c.cv, (int(X), int(Y)), int(9 * c.z), (40, 70, 110), -1, cv2.LINE_AA) if Y < c.P(0, 1000)[1] else None)
sfx(T(20) + .42, 'drop', .9); sfx(T(20) + .45, 'clank', 1.)
_21 = [T(21), at(21, 'the', 1) - .1, at(21, 'the', 2) - .1]
@scene(21, 22, 'cut')
def d21(c, t):
    k = max(i for i in range(3) if t >= _21[i]); c.move(U(t, T(21), T(22)), (960, 640, 1.1), (1000, 660, 1.3)); rm(c); tor(c, 0 if k < 2 else 7, 620, 620); (dog(c, 1160, fl=True) if k < 2 else None)
    if k == 2: u = t - _21[2]; c.shadow(1250 + 420 * u, G - 15, 260); pic(c, 'props31', 8, 1250 + 420 * u, G - 15 - 14 * abs(math.sin(t * 9)), 320, flip=True)
    c.text('...', 900, 200, 190, _21[1], _21[2], col=WHT, anim='fade'); c.text('"I GOT THIS."', 960, 180, 100, _21[2], None, col=GRN)
sfx(_21[0] + .3, 'bark', .9); sfx(_21[1], 'low', .5); sfx(_21[2] + .1, 'bark', .7); steps(_21[2], T(22), .2, .4)
# ================= DAY 20 =================
card(T(22), 'DAY 20', 'THE POSTCARDS', 1.6)
@scene(22, 23, 'whip')
def e22(c, t):
    a, b = at(22, 'on') - .1, at(22, 'two') - .1
    if t < a: c.move(U(t, T(22), a), (960, 540, 1.05), (960, 560, 1.2)); rm(c, 5, .1); postcard(c, 2, at(22, 'the', 1) - .1) if t > at(22, 'the', 1) - .1 else None
    else: c.move(U(t, a, T(23)), (960, 540, 1.05), (960, 540, 1.1)); rm(c, 5, .1); back_(c, [('We ran today.', at(22, 'we') - .1), ('Just because.', at(22, 'just') - .1), ('  L + R', T(23) - .5)])
sfx(at(22, 'the', 1), 'paper', 1.1); sfx(a if False else at(22, 'on') - .1, 'paper', .8); sfx(at(22, 'we'), 'scribble', .8); sfx(at(22, 'just'), 'scribble', .8)
@scene(23, 24, 'cut')
def e23(c, t): c.move(U(t, T(23), T(24)), (960, 540, 1.05), (960, 560, 1.2)); rm(c, 5, .1); postcard(c, 3, T(23))
sfx(T(23) + .05, 'paper', 1.1)
_24 = [T(24), at(24, 'who') - .1, at(24, 'who', 1) - .1, at(24, 'who', 2) - .1]
@scene(24, 25, 'cut')
def e24(c, t):
    k = max(i for i in range(4) if t >= _24[i]); sep = lambda: setattr(c, 'tint', (1.0, .9, .74)); c.cyc = .6
    if k == 0: c.move(U(t, T(24), _24[1]), (960, 580, 1.3), (960, 560, 1.4)); rm(c, 2, .1); tor(c, 3, 960, 800)
    elif k == 1: c.pan = 300 * t; c.cam(960, 600, 1.1); c.bg('sideschool', tint=(1.05, .92, .72)); sep(); kidrun(c, 960, 560)
    elif k == 2: c.pan = 900 * t; c.cam(960, 600, 1.1); c.bg('sidetown', tint=(1.05, .92, .72)); sep(); f = sheet('legs33run'); bus(c, 1560, G - 40, 400); c.spr('f33act', 7, 700, G - 10 - 20 * abs(math.sin(t * 10)), 780); c.speed(.3, 24)
    else: c.pan = 0; c.move(U(t, _24[3], T(25)), (960, 580, 1.05), (960, 580, 1.15)); c.bg('town', tint=(.62, .58, .8)); c.tint = (.78, .72, .9); [c.spr('people22', n, x, G - 30, h) for n, x, h in ((0, 380, 760), (5, 640, 760), (1, 1300, 760))]; big(c, 2, 980, 790)
    c.text(('', 'TO SCHOOL', '1,000 BUSES', 'ALL NIGHT')[k], 960, 160, 120, _24[k], None, col=YEL) if k else None
def kidrun(c, x, h): n = 'k27run' if os.path.exists(f'{K.SPR}/k27run/f7.png') else 'k28run'; c.walk(n, x, G - 10, h)
steps(_24[1], _24[3], .3); [sfx(q, 'whoosh', .5) for q in _24[1:]]
@scene(25, 26, 'cut')
def e25(c, t): q = at(25, 'you', 1) - .1; b = at(25, 'in') - .1; c.move(U(t, T(25), T(26)), (960, 520, 1.25), (960, 460, 1.5)); gym(c, (1.05, .95, .8), 1); big(c, 0 if t < q else 5, 960, 820); (([c.spr('people22', n, x, G - 40, 740) for n, x in ((0, 420), (5, 1510))]) if t > b else None); c.text('THANKS, ARMS', 480, 200, 90, T(25) + .3, q, col=YEL) if False else None
sfx(at(25, 'kissed'), 'pop', .9); sfx(at(25, 'in'), 'low', .6)
@scene(26, 27, 'cut')
def e26(c, t): c.move(U(t, T(26), T(27)), (960, 580, 1.3), (960, 560, 1.55)); rm(c, 3, .25); c.tint = (.85, .82, .9); tor(c, 3, 960, 820); c.text('SHOES: NEVER', 1450, 250, 84, at(26, 'shoes') - .4, None, col=YEL)
sfx(at(26, 'shoes'), 'low', .8)
# ================= DAY 40 =================
card(T(27), 'DAY 40', '300 MILES', 1.6)
@scene(27, 28, 'whip', walk=(.9, 230))
def f27(c, t): c.cam(960, 640, lerp(1.05, 1.2, U(t, T(27), T(28)))); c.bg('sideohio31'); c.tint = WARM; tw(c, 960, 640, .9)
steps(T(27), T(28), .45, .7, 'thud')
@scene(28, 29, 'cut', walk=(.9, 230))
def f28(c, t): c.cam(960, 640, 1.1); c.bg('sidekansas31', tint=(1.08, .84, .7)); c.tint = SUNSET; tw(c, 960, 520, .9); c.text('300 MILES', 960, 190, 150, T(28) + .1, None, col=YEL, anim='slam')
steps(T(28), T(29), .45, .7, 'thud'); sfx(T(28) + .1, 'slam', .8)
@scene(29, 31, 'cut')
def f29(c, t):
    q = at(29, "they're") - .1; e = T(30)
    if t < q: c.move(U(t, T(29), q), (960, 560, 1.0), (960, 580, 1.15)); sg(c); tor(c, 0, 420, 560)
    else: c.move(U(t, q, T(31)), (960, 620, 1.1), (960, 660, 1.4)); sg(c); lsq(c, 960, 520, q, 1.3); (c.radial(960, 640, .3), c.glow(960, 700, 420, (255, 215, 120), .35)) if t > e else None; c.text('WOW.', 440, 240, 170, e, None, col=YEL)
sfx(at(29, "they're"), 'reveal', .8); every(q_ := at(29, "they're") + .5, T(31), 1.3, 'thud', .7); sfx(T(30), 'magic', .8)
@scene(31, 32, 'cut')
def f31(c, t): a, b = at(31, 'the', 1) - .1, at(31, 'it', 1) - .1; c.move(U(t, T(31), T(32)), (960, 640, 1.15), (1000, 680, 1.4)); sg(c); tor(c, 5, 360, 600); (leg(c, 8, 960, 520) if t < a else lsq(c, 960, 520, a, 1.1, bar=True)); c.text('LEFT: "HE CAME."', 430, 150, 74, at(31, 'sees') - .1, a, col=GRN); c.text('RIGHT: "7... 8..."', 430, 150, 74, a, b, col=YEL); c.text('STUBBORN.', 430, 150, 96, b, None, col=YEL)
sfx(at(31, 'sees'), 'pop', .7); sfx(at(31, 'the', 1), 'pop', .7); sfx(at(31, 'stubborn'), 'thud', .7)
@scene(32, 33, 'cut')
def f32(c, t): a, b, d, e = at(32, 'headaches') - .4, at(32, 'rain') - .4, at(32, 'and') - .1, at(32, 'i') - .1; c.move(U(t, T(32), T(33)), (760, 600, 1.15), (700, 540, 1.5)); sg(c); tor(c, 5 if t < e else 8, 700, 760 if t < e else 760); leg(c, 4, 1500, 560); say(c, 'THE HEADACHES...', 1330, 200, a, b, size=66, col=(200, 140, 20)); say(c, 'THE RAIN...', 1330, 200, b, d, size=66, col=(200, 140, 20)); say(c, 'I WAS SCARED OF YOU.', 1310, 200, e, at(32, "you're") - .1, size=66, col=(200, 140, 20)); say(c, "YOU'RE HARD.\nARMS ARE EASY.", 1330, 220, at(32, "you're") - .1, None, size=66, col=(200, 140, 20))
sfx(at(32, 'and'), 'low', .8); sfx(at(32, 'i'), 'reveal', .6); sfx(at(32, 'arms'), 'low', .6)
@scene(33, 34, 'cut')
def f33(c, t): q = at(33, 'the') - .1; c.move(U(t, T(33), T(34)), (960, 700, 1.3), (960, 740, 1.6)); sg(c); leg(c, 8 if t < q else 4, 960, 640); c.text('...', 1480, 260, 200, T(33) + .3, None, col=WHT, anim='fade')
every(T(33), T(34), .8, 'clock', .7)
@scene(34, 35, 'cut')
def f34(c, t): q = at(34, 'and', 1) - .1; c.move(U(t, T(34), T(35)), (900, 660, 1.15), (900, 700, 1.4)); sg(c); tor(c, 5, 330, 600); leg(c, 7, lerp(1250, 1120, U(t, T(34) + .5, q)), 640, flip=True); (pic(c, 'props33', 5, 560, 880, 300 * pop(t, q, .3), rot=4), c.glow(560, 740, 220, (255, 220, 130), .4)) if t > q else None; c.text('A NEW CONTRACT', 960, 180, 100, at(34, 'new') - .1, None, col=YEL)
sfx(at(34, 'slowly'), 'creak', .7); sfx(at(34, 'toe'), 'rattle', .5); sfx(at(34, 'and', 1), 'reveal', .9)
# ================= CONTRACT =================
_ct = [('1. Two days a week.', T(35)), ('    In ink.', at(35, 'ink') - .3), ('2. Squats: all the way down.', T(36)), ('3. No chicken jokes.', T(37)), ('4. One day off, after.', T(38))]
@scene(35, 36, 'cut')
def g35(c, t): c.move(U(t, T(35), T(39)), (960, 540, 1.05), (960, 540, 1.05)); sg(c, 6); paper(c, _ct, 'CONTRACT')
@scene(36, 37, 'cut')
def g36(c, t): q = at(36, 'not') - .1; c.cam(960, 620, 1.12); sg(c); (fsq(c, 960, 800, T(36), 1.5) if t < q else c.spr('f33squat', (0, 1, 2, 1)[int((t - q) / .16) % 4], 960, G - 10, 800, sh_w=440)); c.text('ALL THE WAY DOWN', 960, 110, 90, at(36, 'all') - .1, q, col=GRN); c.text('TO THE PHONE', 960, 110, 90, q, None, col=WHT); k = U(t, q + .4, q + .7); cv2.line(c.cv, (620, 130), (int(620 + 680 * k), int(130 - 40 * k)), (60, 50, 235), 18, cv2.LINE_AA) if k > 0 else None
@scene(37, 38, 'cut')
def g37(c, t): c.cam(960, 540, 1.05); sg(c, 6); paper(c, [(s, -9) for s, q in _ct[:3]] + [_ct[3]], 'CONTRACT')
@scene(38, 39, 'cut')
def g38(c, t): q = at(38, 'you') - .1; c.move(U(t, T(38), T(39)), (960, 600, 1.1), (960, 600, 1.2)); sg(c); (fit(c, 8, 960, 760) if t < q else fit(c, 1, lerp(940, 1240, U(t, q, T(39))), 810, rot=5 * math.sin(t * 7))); c.text('SORE: YES', 460, 230, 110, at(38, "we'll") - .1, q, col=YEL); c.text('PENGUIN', 460, 230, 130, q, None, col=YEL)
[sfx(T(k), 'scribble', .8) for k in (35, 37)]; sfx(at(35, 'ink'), 'scribble', .7); sfx(T(36), 'pop', .6); sfx(at(36, 'not') + .4, 'whoosh', .7); sfx(at(38, "we'll"), 'low', .6); steps(at(38, 'you'), T(39), .45)
_cl = at(39, 'click') - .05
@scene(39, 40, 'cut')
def g39(c, t):
    if t < _cl: c.move(U(t, T(39), _cl), (960, 640, 1.2), (960, 660, 1.4)); sg(c); tor(c, 6, 960, 700); 
    else: c.shake(_cl, 14, .3); c.move(U(t, _cl, T(40)), (960, 600, 1.05), (960, 560, 1.25)); sg(c); c.spr('f33squat', 7, -900, G, 10, shadow=False); fit(c, 6, 960, 830); c.radial(960, 540, .35); c.flash(_cl, .25); c.text('6 FEET TALL', 460, 220, 120, at(39, 'six') - .1, None, col=GRN, anim='slam')
sfx(T(39) + .2, 'scribble', .9); sfx(_cl, 'snap', 1.2); sfx(_cl + .05, 'magic', 1.); sfx(at(39, 'six'), 'slam', .8)
@scene(40, 41, 'cut')
def g40(c, t): c.cam(960, 620, 1.12); c.tremble(2); sg(c); fsq(c, 960, 810, T(40), .95); sweat(c, 960, 380); c.text(f'{int(40 * U(t, T(40) + .2, T(41) - .3))} MIN', 450, 230, 140, None, None, col=YEL)
every(T(40) + .45, T(41), .95, 'thud', .6)
_41 = [at(41, 'your') - .1, at(41, 'your', 1) - .1, at(41, 'you', 2) - .1]; _41[2] = at(41, 'run') - .3
@scene(41, 42, 'cut')
def g41(c, t):
    k = max([i for i in range(3) if t >= _41[i]], default=-1)
    if k < 2: c.move(U(t, T(41), _41[2]), (960, 580, 1.05), (960, 560, 1.2)); gym(c); (fsq(c, 700, 800, T(41), 1.2) if k < 1 else fit(c, 6, 700, 820)); c.text('BENCH: +20 LB', 1370, 330, 92, _41[0], None, col=GRN); c.text('BACK PAIN: 0', 1370, 460, 92, _41[1], None, col=YEL)
    else: b = at(41, 'and') - .1; u = t - _41[2]; c.cam(960, 600, 1.08); c.pan = 900 * u; c.bg('sidetown'); c.tint = WARM; bus(c, lerp(1500, 420, U(t, _41[2] + .3, T(42))), G - 50, 400); c.spr('f33act', 7, 960, G - 10 - 24 * abs(math.sin(t * 11)), 800); c.speed(.35, 26); c.text('YOU 1 - BUS 0', 960, 160, 110, b, None, col=GRN)
sfx(_41[0], 'pop', .8); sfx(_41[1], 'ding', .7); sfx(_41[2], 'whoosh', .8); steps(_41[2], T(42), .22); sfx(at(41, 'and'), 'reveal', .7)
@scene(42, 43, 'cut')
def g42(c, t): a, b, d = at(42, "he's") - .1, at(42, 'fourth') - .1, at(42, 'no') - .1; c.move(U(t, T(42), T(43)), (960, 560, 1.05), (960, 560, 1.2)); gym(c, blur=4) if t < a else c.bg('stairs27', blur=1); c.tint = NOON; fit(c, 6, 620, 820) if t < a else (c.shadow(960, G - 20, 760), pic(c, 'props33', 6, 960, G - 20, 420)); c.text('A NEW COUCH', 960, 190, 110, a, b, col=YEL); c.text('4TH FLOOR', 960, 190, 130, b, d, col=YEL); c.text('NO ELEVATOR', 960, 190, 130, d, None, col=WHT, box=(200, 30, 45))
sfx(T(42) + .2, 'bell', .5); sfx(at(42, "he's"), 'pop', .8); sfx(at(42, 'fourth'), 'slam', .8); sfx(at(42, 'no'), 'thud', .9)
@scene(43, 44, 'cut')
def g43(c, t):
    q = at(43, 'and', 1) - .1; n = (t - T(43)) / .55; stairs(c, n, 960, 900, 170, 97); s = sheet('f33act'); f = s.fr[2]; c.fr(f, 1000, 900 - 8 * abs(math.sin(n * math.pi)), 760 / s.ref, flip=True); c.text('THE HEAVY END', 480, 200, 90, at(43, 'heavy') - .1, at(43, 'all') - .1, col=YEL); c.text(f'FLOOR {min(4, 1 + int(4 * U(t, at(43, "and"), q)))}', 480, 200, 120, at(43, 'all') - .1, q, col=GRN); say(c, '*CREAK*', 480, 200, at(43, 'couch') - .3, None, size=90)
steps(T(43), T(44), .55); sfx(at(43, 'couch'), 'creak', 1.4); sfx(at(43, 'heavy'), 'thud', .8)
@scene(44, 45, 'cut')
def g44(c, t): c.move(U(t, T(44), T(45)), (960, 600, 1.05), (900, 640, 1.35)); c.bg('roof'); c.tint = (.92, .84, .98); fit(c, 3, 860, 640); c.text('NEW. GOOD.', 1420, 230, 100, at(44, 'new') - .1, at(44, 'you', 1) - .1, col=YEL)
sfx(at(44, 'shoes'), 'pop', .6); sfx(at(44, 'you', 1), 'love', .8)
@scene(45, 46, 'cut')
def g45(c, t): q = at(45, 'same') - .1; c.move(U(t, T(45), T(46)), (960, 540, 1.1), (960, 540, 1.2)); c.bg('roof', blur=5); back_n(c, q)
def back_n(c, q): x0, y0, w, h = 600, 300, 720, 420; cv2.rectangle(c.cv, (x0 - 10, y0 - 10), (x0 + w + 10, y0 + h + 10), (30, 60, 80), -1); cv2.rectangle(c.cv, (x0, y0), (x0 + w, y0 + h), (120, 226, 250), -1); s = 'Same time Friday?'; n = min(len(s), int(max(0, c.t - q) / .05) + 1) if c.t > q else 0; (c.fr(text_fr(s[:n], 96, (50, 40, 90), 0, F_HAND, None), 960, 500, 1, world=False) if n else None)
sfx(T(45) + .1, 'paper', .9); sfx(at(45, 'same'), 'scribble', .9); sfx(at(45, 'friday'), 'love', .7)
# ================= HONEST =================
card(T(46), 'HONEST', 'PART', 1.4)
@scene(46, 47, 'whip')
def z46(c, t): a = at(46, "that's") - .1; b = at(46, 'they') - .1; c.move(U(t, T(46), T(47)), (960, 660, 1.1), (960, 680, 1.3)); gym(c); leg(c, 4 if t < b else 8, 960, 640); say(c, 'hey...' if t > b else 'HEY!', 1300, 300, a, None, size=100 if t < b else 54)
sfx(at(46, "that's"), 'pop', .8); sfx(at(46, 'quieter'), 'low', .5)
@scene(47, 48, 'cut')
def z47(c, t): q = at(47, 'when') - .1; c.move(U(t, T(47), T(48)), (960, 660, 1.1), (960, 640, 1.2)); gym(c, blur=2); fsq(c, 700, 830, T(47), 1.8); c.glow(700, 830, 260, (90, 255, 130), .45 + .1 * math.sin(t * 6)) if t < q else None; c.text('BIGGEST\nMUSCLES', 1400, 260, 110, at(47, 'biggest') - .1, q, col=GRN); c.text('SKIP = 1/2 YOU', 1380, 260, 96, q, None, col=YEL)
sfx(at(47, 'biggest'), 'pop', .8); sfx(at(47, 'half'), 'slam', .8)
_48 = [at(48, 'getting') - .1, at(48, 'climbing') - .1, at(48, 'catching') - .1]
@scene(48, 49, 'cut')
def z48(c, t):
    k = max([i for i in range(3) if t >= _48[i]], default=-1)
    if k == 1: climb(c, 't28run', 720, .6, t0=_48[1])
    else: c.move(U(t, T(48), T(49)), (960, 580, 1.1), (960, 560, 1.2)); c.bg('living20', blur=1); c.tint = WARM; s = sheet('n28chair'); f = 0 if k < 0 else (0, 1, 2, 3, 4, 5)[min(5, int((t - _48[0]) / .16))] if k == 0 else 5; c.shadow(760, G - 10, 460); c.fr(s.fr[f], 760, G - 10, 720 / s.ref, rot=(9 * math.sin((t - _48[2]) * 7) * math.exp(-(t - _48[2]) * 1.5) if k == 2 else 0))
    c.text(('INDEPENDENT', 'STANDING UP', 'STAIRS', 'NOT FALLING')[k + 1], 1440, 300, 84, T(48) + .3 if k < 0 else _48[k], None, col=YEL)
K.ANCH.update(n28chair='heel', t28run='mid'); [sfx(q, 'pop', .8) for q in _48]; stepsfx(_48[1], _48[2], .6)
_49 = [at(49, 'squats') - .1, at(49, 'lunges') - .1, at(49, 'glute') - .1, at(49, 'calf') - .1]
@scene(49, 50, 'cut')
def z49(c, t):
    k = max([i for i in range(4) if t >= _49[i]], default=-1); c.cam(960, 600, 1.05); gym(c, blur=1)
    if k < 1: fsq(c, 520, 800, T(49), 1.3)
    elif k == 1: q = rep(t, _49[1], 1.3); fit(c, 0, 520, 800, sy=1.0 + .05 * (1 - q))
    elif k == 2: f = 4 if (t - _49[2]) % 1.1 < .6 else 5; c.shadow(560, G - 10, 700); c.fr(sheet('f33act').fr[f], 560, G - 10, 1.05)
    else: fit(c, 6, 520, 800, G - 10 - 34 * rep(t, _49[3], .8))
    c.text('15 MINUTES', 1350, 190, 110, at(49, 'fifteen') - .1, None, col=YEL); [c.text(s, 1350, 340 + 115 * i, 72, q, None, col=(GRN, WHT, GRN, WHT)[i]) for i, (s, q) in enumerate(zip(('SQUATS 3 x 10', 'LUNGES 3 x 8 PER SIDE', 'BRIDGES 3 x 15', 'CALF RAISES: TILL OUCH'), _49))]
sfx(at(49, 'fifteen'), 'slam', .7); [sfx(q, 'pop', .8) for q in _49]
@scene(50, 51, 'cut')
def z50(c, t): a, b = at(50, 'no') - .1, at(50, 'after') - .1; c.cam(960, 600, 1.08); c.bg('living20', blur=1) if t < b else gym(c); c.tint = WARM; (fit(c, 0, 620, 800) if t < b else fsq(c, 620, 820, b, 1.4)); c.text('2x A WEEK', 1370, 280, 120, T(50) + .1, None, col=YEL); c.text('NO GYM', 1370, 420, 110, a, None, col=GRN); c.text('MONTH 2: + WEIGHT', 1370, 560, 80, b, None, col=WHT)
words_sfx(50, ['twice', 'no', 'after'])
@scene(51, 52, 'cut')
def z51(c, t): q = at(51, 'if', 1) - .1; c.move(U(t, T(51), T(52)), (960, 580, 1.1), (960, 580, 1.2)); gym(c, blur=1); fit(c, 1, 620, 820, rot=4 * math.sin(t * 6) if t < q else 0); c.glow(640, 820, 90, (255, 60, 50), .7) if t > q else None; c.text('SORE 2 DAYS: OK', 1370, 300, 88, at(51, 'sore') - .1, None, col=GRN); c.text('JOINT PAIN: STOP', 1370, 440, 88, q + .2, None, col=WHT, box=(200, 30, 45))
sfx(at(51, 'sore'), 'ding', .6); sfx(at(51, 'joint'), 'low', .8)
_ze = at(52, 'same') - .1
@scene(52, NP, 'cut')
def z52(c, t):
    a, b = at(52, "they're") - .1, at(52, 'and') - .1; c.move(U(t, T(52), DUR), (960, 660, 1.08), (960, 660, 1.22)); sg(c)
    if t < _ze: leg(c, 8 if t < a else 4, 960, 620); c.text('YOUR LAST LEG DAY?', 960, 170, 104, T(52) + .3, at(52, 'write') - .1, col=YEL); c.text('WRITE THE DATE', 960, 170, 110, at(52, 'write') - .1, a, col=GRN); c.text("THEY'RE READING.", 960, 170, 110, a, b, col=YEL); c.text('SUBSCRIBE', 960, 170, 130, b, None, col=GRN)
    else: lsq(c, 960, 520, _ze, 1.2); c.text('SAME TIME FRIDAY', 960, 150, 120, _ze, None, col=YEL)
sfx(at(52, 'write'), 'scribble', .8); sfx(at(52, "they're"), 'low', .8); sfx(at(52, 'subscribe'), 'ding', .8); sfx(_ze, 'reveal', .8); every(_ze + .6, DUR - .5, 1.2, 'thud', .5)
MUSIC = [(0, T(5), 122, 'maj', 'up'), (T(5), T(14), 124, 'maj', 'up'), (T(14), T(18), 96, 'am', 'mystery'), (T(18), T(22), 120, 'maj', 'warm'), (T(22), T(27), 80, 'am', 'sad'), (T(27), T(29), 118, 'maj', 'warm'), (T(29), T(32), 116, 'maj', 'up'), (T(32), T(35), 80, 'am', 'sad'), (T(35), T(39), 118, 'maj', 'warm'), (T(39), T(44), 130, 'maj', 'epic'), (T(44), T(46), 88, 'maj', 'love'), (T(46), DUR, 116, 'maj', 'up')]
if __name__ == '__main__': main()
