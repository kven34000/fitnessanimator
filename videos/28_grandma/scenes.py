# NeonFit 28 - What If Your Grandma Was Secretly Training You Your Whole Life?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
from stairs import *
import kit
K.ANCH.update(n28act='feet', props28='mid', t28sled='mid', r28sled='mid', people28='feet', k28act='mid', k28jar='mid', t28act='mid', r28act='mid', n28chair='heel')
AMB = (1.0, .9, .76); MOON = (.6, .66, .92); SNOWN = (.72, .78, 1.0)
SL = (0, 2, 3, 4, 5)
def snow(c, n=90, sp=1.): c.fall('snow', n, sp)
def bliz(c, n=150): c.fall('snow', 90, 2.2); rain(c, n, .06, 16, -42, 620, (255, 250, 245))
def kit_(c, blur=0, dark=0.): c.bg('kitchen28', blur=blur, dark=dark); c.tint = AMB
def gard(c, tint=None, blur=0): c.bg('garden28', blur=blur, tint=tint); c.tint = WARM
def nina(c, i, x, h=620, y=G - 10, **k): c.spr('n28act', i, x, y, h, **{**c.breathe(.007, 2.2), **k})
def glasses(c, x, y, w=120, rot=0): f = sheet('props28').fr[0]; c.fr(f, x, y, w / f.w, rot=rot)
def fallg(c, t0, x, y0, y1): u = in2(U(c.t, t0, t0 + .4)); glasses(c, x + 40 * u, lerp(y0, y1, u) - 60 * abs(math.sin(9 * max(0, c.t - t0 - .4))) * math.exp(-5 * max(0, c.t - t0 - .4)), 130, 200 * u)
def sledboy(c, x, y, w, cy=.7): f = int((c.t / cy % 1) * 8); s = sheet('t28sled').fr[f]; c.shadow(x, y, w); c.fr(s, x, y - 4 * abs(math.sin(c.t * 2 * math.pi / cy)), w / 1000.)
def sledres(c, x, y, w, cy=.9): f = SL[int((c.t / cy % 1) * 5)]; s = sheet('r28sled').fr[f]; c.shadow(x, y, w); c.fr(s, x, y, w / 1000.)
def marks(c, n, x=560, y=150, w=800, h=720):
    lay = c.cv; cv2.rectangle(lay, (x, y), (x + w, y + h), (62, 96, 140), -1); cv2.rectangle(lay, (x, y), (x + w, y + h), (30, 46, 72), 12)
    for k in range(5): cv2.line(lay, (x + 20, y + 80 + k * 140), (x + w - 20, y + 84 + k * 140), (54, 86, 126), 3)
    r = random.Random(3)
    for i in range(int(n)):
        q = i // 5; X = x + 60 + (q % 9) * 78; Y = y + 50 + (q // 9) * 84
        if Y > y + h - 80: break
        k = i % 5
        if k < 4: cv2.line(lay, (X + k * 14, Y + r.randint(-3, 3)), (X + k * 14 + r.randint(-3, 3), Y + 52), (28, 30, 36), 5, cv2.LINE_AA)
        else: cv2.line(lay, (X - 8, Y + 44), (X + 52, Y + 8), (28, 30, 36), 5, cv2.LINE_AA)
# ---------- AGE / REPS ----------
YK = [(T(5), 7, 0), (T(7), 7, 40), (T(8), 7, 160), (T(9), 7, 900), (T(11), 7, 3650), (T(12), 10, 11400), (T(14), 10, 12600), (T(17), 13, 31000), (T(20), 13, 44000), (T(22), 13, 47000), (T(23), 17, 88000), (T(26), 17, 91250)]
HON = [(T(5) + 1.8, T(9)), (T(10), T(12)), (T(12) + 1.8, T(17)), (T(17) + 1.8, at(18, 'and', 0) - .1), (T(20), T(23)), (T(23) + 1.8, T(26))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    k = max(i for i, y in enumerate(YK) if t >= y[0]); q0, y, n = YK[k]; q1, y1, n1 = YK[k + 1] if k + 1 < len(YK) else (q0 + 1, y, n); v = int(lerp(n, n1, U(t, q0, q1))); x = 1920 - 560; box(c, x, 36, 520, 150); label(c, f'AGE {y}', x + 262, 84, 62, YEL); label(c, f'REPS: {v:,}', x + 262, 146, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    q = at(0, 'secretly') - .1; c.move(U(t, 0, T(1)), (960, 560, 1.0), (1080, 600, 1.18)); gard(c); c.walk('k28pump', lerp(120, 900, U(t, 0, T(1))), G - 10, 600, sh_w=330); nina(c, 4, 1420, 680, flip=True)
    c.text('GRANDMA WAS', 960, 130, 96, at(0, 'grandma') - .1, None); c.text('TRAINING YOU', 960, 260, 150, q, None, col=YEL, anim='slam')
steps(0, T(1), .4); sfx(at(0, 'secretly'), 'slam', 1.); sfx(.1, 'clock', .8)
_h1 = [T(1), at(1, 'she', 1) - .1, at(1, 'always') - .1]
@scene(1, 2, 'cut')
def h1(c, t):
    if t < _h1[1]: c.cam(960, 600, 1.12); gard(c); c.walk('k28pump', lerp(500, 1300, U(t, _h1[0], _h1[1])), G - 10, 640, sh_w=330); c.text('PUMPKINS', 480, 200, 120, at(1, 'pumpkins') - .1, None, col=YEL)
    elif t < _h1[2]: c.move(U(t, _h1[1], _h1[2]), (900, 600, 1.2), (900, 560, 1.4)); kit_(c); c.act('n28act', [(_h1[1], 2), (at(1, 'lost') - .1, 0)], 860, G - 10, 700); c.text('EVERY DAY', 1420, 220, 120, at(1, 'every') - .1, None, col=YEL)
    else: c.move(U(t, _h1[2], T(2)), (960, 700, 1.3), (1000, 760, 1.6)); kit_(c); c.act('k28act', [(_h1[2], 0)], 960, G - 10, 560); c.text('ON THE FLOOR', 960, 170, 110, at(1, 'on') - .1, None, col=YEL)
steps(T(1), _h1[1], .4); words_sfx(1, ['pumpkins', 'every', 'on']); sfx(at(1, 'lost'), 'click', 1.); sfx(_h1[2], 'whoosh', .5)
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, 'and') - .1; climb(c, 'k28run', 560 if t < q else 600, .55 if t < q else .45, t0=T(2), tint=AMB); pic(c, 'props28', 7, 1500, 330, 190, rot=4 * math.sin(t * 4), world=False); c.text('SALT', 1500, 420, 100, at(2, 'salt') - .1, None, col=YEL)
    if t > q: pic(c, 'props28', 7, 1720, 330, 190, rot=-4 * math.sin(t * 4), world=False); c.text('THE OTHER SALT', 420, 200, 84, q + .2, None)
stepsfx(T(2), T(3), .5); words_sfx(2, ['salt', 'other'])
@scene(3, 4, 'whip')
def h3(c, t): c.move(U(t, T(3), T(4)), (960, 540, 1.0), (1200, 600, 1.35)); c.bg('bus28'); c.tint = MOON; bliz(c); c.text('11 PEOPLE', 520, 210, 150, at(3, 'eleven') - .1, None, col=YEL, anim='slam'); c.text('IN THE DARK', 520, 350, 90, at(3, 'in', 1) - .1, None)
sfx(T(3), 'rain:30', .5); sfx(at(3, 'eleven'), 'boom', 1.); sfx(T(3), 'low', 1.)
def crowd(c, y=G - 30, dx=0, fl=()): [c.spr('people28', n, x + dx, y, h, flip=n in fl) for n, x, h in ((0, 180, 720), (3, 400, 640), (4, 1500, 690), (6, 1720, 670))]
@scene(4, 5, 'cut')
def h4(c, t):
    q = at(4, 'and') - .1; q2 = at(4, 'looks', 1) - .1; c.bg('house28')
    if t < q: c.move(U(t, T(4), q), (960, 560, 1.0), (960, 600, 1.2)); c.bg('house28'); c.tint = SNOWN; crowd(c); nina(c, 2, 960, 620, G - 10); snow(c)
    else: c.move(U(t, q, T(5)), (960, 600, 1.2), (960, 590, 1.32)); c.bg('house28'); c.tint = SNOWN; nina(c, 5 if t > q2 + .4 else 6, 700, 660, G - 10); c.spr('t28act', 5, 1230, G - 10, 780, flip=True); snow(c)
sfx(q_ := at(4, 'and') - .1, 'low', 1.); sfx(at(4, 'you'), 'reveal', .6)
# ================= AGE 7 =================
card(T(5), 'AGE 7', "GRANDMA'S HOUSE", 1.7)
@scene(5, 6, 'whip')
def a5(c, t):
    a, b, d = at(5, 'every') - .1, at(5, "she's") - .1, at(5, "she's", 1) - .1
    if t < b: c.move(U(t, T(5), b), (960, 560, 1.05), (960, 600, 1.2)); gard(c); c.spr('k28act', 7 if t < a else 5, 700, G - 10, 500, **c.breathe(.01, 3)); nina(c, 1, 1160, 620)
    else: c.move(U(t, b, T(6)), (960, 580, 1.2), (960, 540, 1.45)); kit_(c); nina(c, 1 if t < d else 3, 960, 720); c.text('4 FT 10', 460, 230, 130, b, d, col=YEL, anim='slam'); c.text('50% SOUP', 460, 200, 100, at(5, 'soup') - .1, None, col=YEL); c.text('50% WOOL', 460, 330, 100, at(5, 'wool') - .1, None, col=GRN)
sfx(at(5, 'four'), 'slam', .8); words_sfx(5, ['soup', 'wool'])
@scene(6, 7, 'cut')
def a6(c, t):
    a, b = at(6, 'she') - .05, at(6, 'oh') - .1; c.move(U(t, T(6), T(7)), (960, 620, 1.15), (1010, 660, 1.4)); kit_(c); c.act('n28act', [(T(6), 4), (a, 0)] + [(b, 1)], 820, G - 10, 640); c.spr('k28act', 7, 1330, G - 10, 500, flip=True); c.text('DAY 1', 420, 190, 120, T(6) + .1, a, col=YEL)
    if t > a + .1: fallg(c, a + .1, 1000, 620, G - 25)
    say(c, 'OH DEAR...', 360, 220, b, None, size=76)
sfx(at(6, 'glasses') - .3, 'clank', .7); sfx(at(6, 'oh'), 'pop', .7)
_a7 = [T(7), at(7, 'give') - .15, at(7, 'she') - .1, at(7, 'she', 1) - .1]
@scene(7, 8, 'cut')
def a7(c, t):
    c.move(U(t, T(7), T(8)), (1000, 700, 1.3), (940, 620, 1.2)); kit_(c); c.act('n28act', [(T(7), 1), (_a7[3], 0)], 700, G - 10, 660); c.act('k28act', [(_a7[0], 0), (_a7[1], 1)], 1180, G - 10, 540)
    if t > _a7[3] + .1: fallg(c, _a7[3] + .1, 880, 640, G - 25)
    c.text('AGAIN.', 1440, 340, 140, at(7, 'again') - .1, None, col=YEL, anim='slam')
sfx(_a7[0] + .1, 'step', .7); sfx(_a7[1], 'pop', .7); sfx(_a7[3] + .3, 'clank', .7); sfx(at(7, 'again'), 'slam', .8)
@scene(8, 9, 'cut')
def a8(c, t):
    q = at(8, 'you') - .1 if False else at(8, 'think') - .3
    if t < q: d = .42; k = int((t - T(8)) / d); c.cam(960, 640, 1.25); kit_(c); c.spr('k28act', (0, 1, 0, 1, 2, 1)[k % 6], 960, G - 10, 560); n = min(40, int(lerp(1, 40, U(t, T(8), at(8, 'forty'))))); c.text(f'{n}', 470, 260, 230, None, None, col=YEL); c.text('SQUATS', 470, 420, 90, T(8) + .1, None)
    else: c.move(U(t, q, T(9)), (960, 600, 1.2), (960, 560, 1.5)); kit_(c); nina(c, 7 if t > at(8, 'her') - .1 else 4, 860, 700); c.text('"POOR GRANDMA"', 1400, 330, 84, at(8, 'poor') - .1, None, col=YEL)
every(T(8), at(8, 'think') - .3, .42, 'step', .6); sfx(at(8, 'forty'), 'slam', .9); sfx(at(8, 'poor'), 'pop', .7)
@scene(9, 10, 'cut')
def a9(c, t):
    a, b, d = at(9, 'on') - .5, at(9, 'why') - .1, at(9, 'salt', 2) - .1
    if t < a: c.move(U(t, T(9), a), (960, 600, 1.2), (960, 560, 1.35)); kit_(c); nina(c, 1, 960, 700); c.text('SALT?', 1400, 340, 130, at(9, 'salt') - .1, None, col=YEL)
    elif t < d: climb(c, 'k28run', 560, .6 if t < b else .8, t0=a, tint=AMB); c.text('3RD FLOOR', 1420, 190, 110, at(9, 'third') - .1, b, col=YEL); c.text('WHY?!', 1420, 220, 160, b, None, col=YEL)
    else: c.move(U(t, d, T(10)), (960, 560, 1.3), (960, 520, 1.5)); kit_(c); nina(c, 3, 900, 720); pic(c, 'props28', 7, 1330, 520, 210, rot=5 * math.sin(t * 4)); say(c, 'SALT LIKES THE VIEW.', 960, 140, d, None, size=84)
stepsfx(at(9, 'on') - .4, at(9, 'salt', 2), .6); sfx(at(9, 'why'), 'pop', .8); sfx(at(9, 'salt', 2), 'reveal', .7)
def cook(c): pic(c, 'props28', 3, 215, 275, 105); c.glow(215, 230, 150, (255, 220, 120), .35 + .12 * math.sin(c.t * 5))
@scene(10, 11, 'cut')
def a10(c, t): q = at(10, 'if') - .1; c.move(U(t, T(10), T(11)), (900, 560, 1.1), (700, 480, 1.4)); kit_(c); cook(c); c.spr('k28act', 7 if t < q else 5, 620, G - 30, 470, **c.breathe(.01, 3)); c.text('COOKIES', 1350, 330, 120, at(10, 'cookies') - .1, None, col=YEL)
sfx(at(10, 'cookies'), 'magic', .7); sfx(at(10, 'top'), 'pop', .6)
_au = at(11, 'in') - .1; _ck = at(11, 'get') - .1
@scene(11, 12, 'cut')
def a11(c, t):
    c.cam(720, 560, 1.35); kit_(c); cook(c); d = .85; k = int((t - T(11)) / d); u = ((t - T(11)) / d) % 1; hi = min(330, 170 + 24 * k)
    if t < _ck: up = u < .62; y = 4 * (u / .62) * (1 - u / .62) * hi if up else 0; c.spr('k28act', 3 if up and u > .04 else 2, 480, G - 30 - y, 480, shadow=False); c.shadow(480, G - 30, 200)
    else: c.spr('k28act', 4, 640, G - 30, 560, **c.breathe(.02, 6)); c.glow(640, 640, 260, (255, 220, 120), .35)
    c.text('MISS', 1400, 330, 130, at(11, 'miss') - .1, at(11, 'you', 2) - .1, col=RED); c.text('ALL SUMMER', 1400, 330, 110, at(11, 'all') - .1, _au, col=YEL); c.text('AUGUST', 1400, 330, 130, _au, None, col=GRN, anim='slam')
every(T(11), _ck, .85, 'whoosh', .4); every(T(11) + .55, _ck, .85, 'thud', .6); sfx(_ck + .05, 'magic', 1.); sfx(at(11, 'miss'), 'low', .5)
# ================= AGE 10 =================
card(T(12), 'AGE 10', '10 PUMPKINS', 1.7)
@scene(12, 13, 'whip')
def b12(c, t):
    q = at(12, "can't") - .2; c.move(U(t, T(12), T(13)), (960, 580, 1.05), (900, 620, 1.25)); gard(c); [pic(c, 'props28', 1, 220 + 150 * k, G - 30 + 20 * (k % 2), 170) for k in range(4)]; nina(c, 2 if t < q else 7, 1300, 640); c.act('k28jar', [(T(12), 4), (q, 7)], 960, G - 10, 580)
sfx(at(12, "can't"), 'pop', .7)
@scene(13, 14, 'cut')
def b13(c, t):
    a, b, d = at(13, 'the', 2) - .1 if False else at(13, 'next') - .3, at(13, 'they') - .1, at(13, 'from') - .1
    if t < a: u = (t - T(13)) / 1.25; k = int(u); c.cam(960, 600, 1.08); gard(c); c.walk('k28pump', lerp(250, 1700, u % 1), G - 10, 620, stride=.5, sh_w=330); n = min(10, int(lerp(1, 10.9, U(t, T(13), a - .3)))); c.text(f'{n}/10', 460, 220, 180, None, None, col=YEL)
    elif t < b: c.move(U(t, a, b), (960, 600, 1.2), (960, 560, 1.35)); gard(c, (.92, .92, 1.0)); nina(c, 2, 960, 700); c.text('NEXT DAY', 440, 220, 110, a + .1, None, col=YEL)
    else: c.move(U(t, b, T(14)), (960, 560, 1.35), (960, 540, 1.5)); gard(c); nina(c, 1, 960, 700); say(c, "THEY DON'T LIKE\nTHE CELLAR.", 430, 260, b, None, size=74)
steps(T(13), at(13, 'next') - .3, .3); sfx(at(13, 'next'), 'low', .6); sfx(at(13, 'they'), 'pop', .8)
@scene(14, 15, 'cut')
def b14(c, t): c.cam(960, 600, 1.12); gard(c, SUNSET); c.tint = SUNSET; c.walk('k28pump', lerp(1300, 600, U(t, T(14), T(15))), G - 10, 660, x0=1300, sh_w=330, flip=True); c.text('BACK.', 960, 200, 160, at(14, 'back') - .1, None, col=YEL, anim='slam')
steps(T(14), T(15), .38); sfx(at(14, 'back'), 'slam', .8)
@scene(15, 16, 'cut')
def b15(c, t): q = at(15, 'she') - .1; c.move(U(t, T(15), T(16)), (860, 620, 1.2), (1000, 580, 1.35)); kit_(c); c.act('k28jar', [(T(15), 0)], 760, G - 10, 640); nina(c, 3 if t > q else 1, 1300, 640); c.text('SHE CLOSED IT.', 700, 130, 100, q, None, col=YEL)
sfx(at(15, 'jam'), 'pop', .6); sfx(at(15, 'closed'), 'reveal', .7)
@scene(16, 17, 'cut')
def b16(c, t):
    a, b = at(16, 'turn') - .1, at(16, 'you', 2) - .1; c.move(U(t, T(16), T(17)), (960, 560, 1.25), (960, 600, 1.5)); kit_(c, dark=0 if t < b else .35); c.act('k28jar', [(T(16), 0), (a, 1), (b, 2), (at(16, 'jar') - .1, 3)], 960, G - 10, 680)
    if a < t < b: c.shake(a, 8, 1.); sweat(c, 960, 420)
    c.text('JAR 1 - YOU 0', 480, 200, 90, b + .2, None, col=YEL)
sfx(T(16) + .1, 'creak', .7); sfx(at(16, 'red'), 'strain', .5); sfx(at(16, 'jar'), 'thud', .9)
# ================= AGE 13 =================
card(T(17), 'AGE 13', 'SOMETHING IS WRONG', 1.7)
@scene(17, 18, 'whip')
def d17(c, t): c.move(U(t, T(17), T(18)), (960, 560, 1.2), (960, 500, 1.6)); kit_(c, dark=.15); c.spr('k28jar', 4, 960, G - 10, 700, **c.breathe())
sfx(at(17, 'notice'), 'low', .8)
_d18 = [T(18), at(18, "there's") - .1, at(18, 'and') - .1, at(18, 'there') - .1]
@scene(18, 20, 'cut')
def d18(c, t):
    q = at(19, 'recipes') - .1; e = T(19)
    if t < _d18[1]: c.cam(960, 620, 1.3); kit_(c, blur=5); fallg(c, T(18) + .2, 940, 420, 860); c.text('0 CRACKS', 960, 200, 120, at(18, 'break') - .2, None, col=YEL)
    elif t < _d18[2]: c.move(U(t, _d18[1], _d18[2]), (930, 560, 1.4), (980, 560, 1.9)); kit_(c); nina(c, 4, 960, 760); c.glow(1080, 560, 110, (255, 230, 120), .5 + .2 * math.sin(t * 8))
    elif t < e: kit_(c, blur=6, dark=.3); marks(c, 400 * U(t, at(18, 'there', 1) - .2, at(18, 'hundreds') + .4)); c.text('HUNDREDS', 960, 480, 190, at(18, 'hundreds') - .1, None, col=YEL, anim='slam')
    else: c.move(U(t, e, T(20)), (960, 580, 1.2), (1060, 520, 1.5)); kit_(c); nina(c, 1 if t < q else 3, 1180, 700, flip=True); c.spr('k28jar', 4, 720, G - 10, 620); say(c, 'RECIPES.', 1180, 160, q, None, size=110)
sfx(T(18) + .6, 'clank', .8); every(_d18[1], _d18[2], .5, 'clock', .8); every(at(18, 'there', 1), at(18, 'hundreds') + .3, .09, 'scribble', .22); sfx(at(18, 'hundreds'), 'slam', .9); sfx(at(19, 'recipes'), 'pop', .9)
@scene(20, 21, 'cut')
def d20(c, t):
    a, b = at(20, 'the') - .1, at(20, 'she', 1) - .1
    if t < b: c.move(U(t, T(20), b), (960, 580, 1.15), (900, 560, 1.35)); c.bg('house28', dark=.1); c.tint = SNOWN; nina(c, 1, 960, 680); snow(c); c.text('5:00 AM', 440, 220, 120, at(20, 'at') - .1, None, col=YEL)
    else: c.move(U(t, b, T(21)), (840, 600, 1.05), (700, 640, 1.35)); c.bg('house28'); c.tint = SNOWN; s = sheet('t28sled').fr[0]; c.shadow(960, G - 10, 1300); c.fr(s, 960, G - 10, 1.3); snow(c); c.text('"MY KNEES HURT"', 1400, 330, 80, at(20, 'her') - .1, None, col=YEL)
sfx(at(20, 'five'), 'alarm', .6); sfx(at(20, 'sled'), 'creak', .6); sfx(T(20), 'low', .6)
@scene(21, 22, 'cut', walk=(.7, 330))
def d21(c, t):
    b = at(21, 'and', 1) - .1; c.cam(960 if t < b else lerp(900, 640, ease(U(t, b, b + 1))), 620, 1.05 if t < b else lerp(1.1, 1.4, ease(U(t, b, T(22))))); c.bg('sidemount28', tint=(1.15, 1.15, 1.2)); c.tint = SNOWN; sledboy(c, 960, G, 1400); snow(c); c.text('2 MILES', 1450, 330, 130, at(21, 'two') - .1, b, col=YEL)
    if t > at(21, 'counting') - .5: [c.text(str(k + 1), 480 + 110 * k, 300 - 30 * k, 76, at(21, 'counting') - .4 + .25 * k, None, col=YEL) for k in range(4)]
every(T(21), T(22), .35, 'snowstep', .8); sfx(at(21, 'two'), 'pop', .8); every(at(21, 'counting') - .4, at(21, 'counting') + .5, .25, 'tick', .8)
@scene(22, 23, 'cut')
def d22(c, t): c.move(U(t, T(22), T(23)), (560, 640, 1.8), (520, 600, 2.2)); c.bg('house28', dark=.2); c.tint = SNOWN; s = sheet('t28sled').fr[0]; c.fr(s, 960, G - 10, 1.3); snow(c)
sfx(T(22) + .1, 'mystery', .8); sfx(at(22, 'sled'), 'gong', .4)
# ================= AGE 17 =================
card(T(23), 'AGE 17', '3 PUMPKINS', 1.7)
@scene(23, 24, 'whip')
def e23(c, t):
    a = at(23, 'you', 1) - .1; b = at(23, 'and') - .1; 
    if t < a: c.move(U(t, T(23), a), (960, 560, 1.15), (960, 480, 1.6)); kit_(c); c.spr('t28act', 0, 960, G - 10, 800, **c.breathe()); c.text('2 FINGERS', 1440, 220, 110, at(23, 'two') - .1, None, col=GRN)
    else: c.move(U(t, a, T(24)), (960, 560, 1.05), (1000, 560, 1.2)); gard(c); X = lerp(560, 1160, U(t, a, T(24))); c.spr('t28act', 1, X, G - 10 - 10 * abs(math.sin(t * 7)), 800, rot=1.6 * math.sin(t * 7)); c.text('90 LB', 1500, 330, 130, at(23, 'three') - .1, None, col=YEL, anim='slam')
sfx(at(23, 'two'), 'pop', .9); sfx(at(23, 'jar'), 'click', .9); steps(at(23, 'you', 1), T(24), .45); sfx(at(23, 'three'), 'slam', .8)
@scene(24, 25, 'cut')
def e24(c, t): climb(c, 't28run', 720, .36, t0=T(24), tint=AMB); c.speed(.35, 26); c.text(f'{min(9.0, 9 * U(t, T(24), T(25) - .3)):.1f} S', 1450, 330, 150, None, None, col=YEL)
stepsfx(T(24), T(25), .36, .6); sfx(at(24, 'nine'), 'ding', .8)
@scene(25, 26, 'cut')
def e25(c, t): q = at(25, 'you', 1) - .1; c.move(U(t, T(25), T(26)), (960, 580, 1.1), (900, 540, 1.35)); c.bg('school', blur=2); c.tint = NOON; [c.spr('people22', n, x, G - 10, h) for n, x, h in ((2, 1300, 700), (3, 1560, 680))]; c.spr('t28act', 0 if t < q else 4, 760, G - 10, 800, **c.breathe()); c.text('PROGRAM?', 1420, 330, 90, at(25, 'program') - .1, q); say(c, 'SOUP.', 1150, 300, at(25, 'soup') - .1, None, col=(200, 140, 20), size=120)
sfx(at(25, 'soup'), 'reveal', .8); sfx(at(25, 'program'), 'pop', .6)
@scene(26, 27, 'cut')
def e26(c, t): q = at(26, 'this') - .1; a = at(26, 'under') - .1; c.move(U(t, T(26), T(27)), (960, 660, 1.15), (980, 740, 1.5)); c.bg('room26', dark=.25); c.tint = (.86, .78, .72); c.act('t28act', [(T(26), 2), (q, 7)] if False else [(T(26), 2)], 960, G - 10, 800); c.text('THE BOX', 1450, 200, 120, at(26, 'box') - .1, a, col=YEL); c.text('FOR REAL', 1450, 200, 110, at(26, 'for') - .1, None, col=YEL)
sfx(at(26, 'box'), 'low', .9); sfx(at(26, 'under'), 'knock', .7); sfx(at(26, 'real'), 'pop', .6)
@scene(27, 28, 'cut')
def e27(c, t): a, b = at(27, 'four') - .1, at(27, 'the', 0) - .1; q = at(27, 'one') - .2; c.bg('room26', blur=7, dark=.45); u = U(t, T(27), T(28)); f = sheet('props28').fr[4]; z = 860 / f.h * lerp(1., 1.12, u) * (1.35 if t > q else 1); c.fr(f, 1080, (1010 if t < q else 1330), z, rot=lerp(-3, 1, u)); c.text('4 WOMEN', 370, 260, 100, a, q, col=YEL); c.text('4 FT 10', 330, 260, 110, at(27, 'four', 1) - .1, None, col=YEL, anim='slam')
sfx(T(27) + .1, 'paper', 1.); sfx(at(27, 'four'), 'pop', .8); sfx(at(27, 'four', 1), 'slam', .9); sfx(at(27, 'one'), 'reveal', .7)
@scene(28, 29, 'cut')
def e28(c, t):
    a, b = at(28, 'and') - .1, at(28, 'on') - .1; c.cam(960, 540, 1); c.bg('room26', blur=7, dark=.45)
    if t < a: pic(c, 'props28', 5, 960, 860, 660, rot=5 * math.sin(t * 2.2)); c.glow(960, 620, 300, (255, 220, 110), .4)
    else: pic(c, 'props28', 6, 960, 920, lerp(700, 780, U(t, a, T(29)))); c.text('MOUNTAIN\nRESCUE', 360, 300, 104, at(28, 'mountain') - .1, None, col=YEL, anim='slam'); c.text('CAPTAIN', 1570, 340, 130, at(28, 'captain') - .1, None, col=WHT, anim='slam')
sfx(at(28, 'medal'), 'ding', .8); sfx(at(28, 'and'), 'whoosh', .7); sfx(at(28, 'mountain'), 'boom', .9); sfx(at(28, 'captain'), 'boom', 1.1)
@scene(29, 30, 'cut')
def e29(c, t): a, b = at(29, 'you', 1) - .1, at(29, 'you', 2) - .1; c.move(U(t, T(29), T(30)), (960, 560, 1.2), (960, 520, 1.45)); kit_(c, dark=.15) if t > b else (c.bg('room26', dark=.25), setattr(c, 'tint', (.86, .78, .72))); (c.spr('t28act', 7, 960, G - 10, 800, **c.breathe()) if t < b else (nina(c, 1, 1180, 640, flip=True), c.spr('t28act', 4 if False else 3, 760, G - 10, 800) if False else c.spr('k28act', 1, -900, G, 10, shadow=False), c.spr('t28act', 0, 760, G - 10, 800, **c.breathe()))); c.text('...', 960, 150, 170, b + .3, None, col=YEL, anim='fade')
sfx(at(29, 'close'), 'knock', .8); sfx(at(29, 'find'), 'pop', .5)
# ================= THE NIGHT =================
card(T(30), 'DEC 31', 'THE LAST BUS', 1.7)
@scene(30, 31, 'whip')
def n30(c, t): c.move(U(t, T(30), T(31)), (960, 540, 1.0), (960, 480, 1.2)); c.bg('house28', dark=.15); c.tint = SNOWN; bliz(c); q = at(30, 'the') - .1; crowd(c, dx=0) if t > q else None; bliz(c, 90); c.text("BUS: ---", 960, 170, 130, at(30, "doesn't") - .2, None, col=RED if False else YEL)
sfx(T(30), f'rain:{T(41) - T(30):.0f}', .45); sfx(at(30, "doesn't"), 'low', 1.)
@scene(31, 32, 'cut')
def n31(c, t):
    q = [at(31, 'four') - .1, at(31, 'the', 1) - .1, at(31, 'the', 2) - .1, at(31, 'there') - .1]; c.move(U(t, T(31), T(32)), (900, 500, 1.0), (1260, 620, 1.45)); c.bg('bus28'); bliz(c)
    for k, (s, col) in enumerate((('4 MILES UP', YEL), ('NO ROAD', WHT), ('NO HELICOPTER', WHT))): c.text(s, 480, 200 + 130 * k, 96, q[k], q[3], col=col)
    c.text('11 PEOPLE', 500, 260, 150, q[3], None, col=YEL, anim='slam')
sfx(at(31, 'four'), 'pop', .9); sfx(at(31, 'the', 1), 'thud', .9); sfx(at(31, 'the', 2), 'thud', .9); sfx(at(31, 'eleven'), 'boom', 1.)
@scene(32, 33, 'cut')
def n32(c, t):
    a, b = at(32, 'then') - .1, at(32, "she's") - .1; c.bg('house28', dark=.12)
    if t < a: c.move(U(t, T(32), a), (960, 560, 1.1), (960, 460, 1.3)); c.bg('house28', dark=.12); c.tint = SNOWN; [c.spr('people28', n, x, G - 20, h) for n, x, h in ((0, 330, 760), (2, 640, 680), (4, 960, 730), (7, 1290, 770), (1, 1600, 720))]
    else: c.move(U(t, a, T(33)), (960, 580, 1.15), (960, 620, 1.5)); c.bg('house28', dark=.12); c.tint = SNOWN; crowd(c); nina(c, 2, 960, 640); c.text('79', 1500, 200, 200, b + .1, None, col=YEL, anim='slam')
    bliz(c, 90)
sfx(at(32, 'then'), 'whoosh', .6); sfx(at(32, "she's"), 'slam', .9)
@scene(33, 34, 'cut')
def n33(c, t):
    a, b, d = at(33, 'and') - .1, at(33, 'she', 2) - .1, at(33, 'it', 2) - .1; q = at(33, 'was') - .3; c.move(U(t, T(33), T(34)), (960, 580, 1.1), (980, 600, 1.28)); c.bg('house28', dark=.12); c.tint = SNOWN; c.spr('people28', 0, 260, G - 20, 740); c.spr('people28', 6, 1680, G - 20, 690); nina(c, 5, 860, 680); c.spr('t28act', 5 if t > q - .8 else 4 if False else 5, 1340, G - 10, 800, flip=True) if t > b else None
    if t < a + .2: c.glow(860, 620, 330, (255, 90, 70), .4)
    bliz(c, 80); say(c, 'IT WAS ALWAYS A LITTLE\nBIG FOR ME.', 420, 260, q, None, size=58)
sfx(at(33, 'jacket'), 'whoosh', .8); sfx(at(33, 'holds'), 'riser', .5); sfx(q__ if False else at(33, 'was') - .3, 'reveal', .7)
@scene(34, 35, 'cut')
def n34(c, t): q = at(34, "i'm") - .1; b = at(34, 'i') if False else at(34, 'only') - .3; c.move(U(t, T(34), T(35)), (1000, 560, 1.15), (1080, 520, 1.4)); c.bg('house28', dark=.2); c.tint = SNOWN; c.spr('t28act', 5, 1160, G - 10, 840, **c.breathe(.012, 5)); bliz(c, 80); say(c, "I'M NOT A\nRESCUER.", 440, 260, q, b, col=(200, 140, 20), size=84); say(c, 'I ONLY CARRY\nPUMPKINS.', 440, 260, b, None, col=(200, 140, 20), size=84)
sfx(at(34, 'pumpkins'), 'pop', .7)
@scene(35, 36, 'cut')
def n35(c, t):
    a, b, d = at(35, 'a', 2) - .1, at(35, 'the') - .1, at(35, 'what') - .1
    if t < a: c.move(U(t, T(35), a), (960, 560, 1.4), (960, 540, 1.8)); c.bg('house28', dark=.2); c.tint = SNOWN; nina(c, 4, 960, 760); bliz(c, 60)
    elif t < d:
        c.cyc = .7
        if t < b: c.cam(960, 600, 1.1); gard(c); c.tint = WARM; c.walk('k28pump', lerp(600, 1200, U(t, a, b)), G - 10, 700); c.text('30 LB', 470, 230, 170, at(35, 'thirty') - .1, None, col=YEL, anim='slam')
        else: c.pan = 330 * t; c.cam(960, 600, 1.1); c.bg('sidemount28', tint=(1.15, 1.15, 1.2)); c.tint = SNOWN; sledboy(c, 1000, G, 1400); snow(c); c.text('200 LB', 470, 230, 170, at(35, 'two') - .1, None, col=YEL, anim='slam')
    else: c.move(U(t, d, T(36)), (940, 560, 1.3), (900, 540, 1.6)); c.bg('house28', dark=.2); c.tint = SNOWN; nina(c, 1, 1080, 760); bliz(c, 60); say(c, 'WHAT DID YOU THINK\nI WAS DOING?', 430, 300, d, None, size=60)
sfx(at(35, 'a', 2) - .1, 'whoosh', .6); sfx(at(35, 'thirty'), 'slam', .8); sfx(at(35, 'two'), 'slam', 1.); sfx(at(35, 'what'), 'boom', .9)
_g36 = [T(36), at(36, 'her') - .1, at(36, 'she', 1) - .1]
@scene(36, 37, 'whip', walk=(1.0, 280))
def n36(c, t):
    if _g36[1] <= t < _g36[2]: c.pan = 0; c.move(U(t, _g36[1], _g36[2]), (960, 560, 1.4), (960, 520, 1.7)); kit_(c, dark=.25); nina(c, 6, 960, 740); c.text('ON THE RADIO', 1400, 200, 80, _g36[1] + .1, None, col=YEL)
    else: c.cam(960, 590, 1.12); c.bg('sidemount28', dark=.05); c.tint = MOON; [c.walk('people22', 0, 0, 0) if False else None for _ in ()]; c.walk('r28walk', 1050, G, 780); c.glow(1180, 330, 240, (255, 240, 190), .4); bliz(c, 170); c.text('EVERY STONE', 460, 210, 104, at(36, 'every') - .1, None, col=YEL)
every(T(36), _g36[1], .5, 'snowstep', .8); every(_g36[2], T(37), .5, 'snowstep', .8); sfx(_g36[1], 'click', 1.); sfx(_g36[2], 'click', .8)
@scene(37, 38, 'cut')
def n37(c, t):
    a, b = at(37, 'your') - .1, at(37, "it's") - .1
    if t < a: c.cyc = .9; c.pan = 300 * t; c.cam(960, 560, 1.25); c.bg('sidemount28', dark=.05); c.tint = MOON; c.walk('r28walk', 960, G, 820); bliz(c, 190); c.text('4 MILES', 440, 210, 140, T(37) + .05, None, col=YEL)
    elif t < b: climb(c, 't28run', 720, .5, t0=a, tint=AMB); c.text('YOUR LEGS KNOW', 480, 200, 84, a, None, col=GRN)
    else: c.cyc = .8; c.pan = 340 * t; c.cam(960, 540, lerp(1.3, 1.5, U(t, b, T(38)))); c.bg('sidemount28', dark=.05); c.tint = MOON; c.walk('r28walk', 960, G, 820); bliz(c, 190); c.text('JUST SALT.' if t < at(37, "it's", 1) - .1 else 'A LOT OF SALT.', 480, 220, 110, b, None, col=YEL)
every(T(37), at(37, 'your'), .45, 'snowstep', .8); stepsfx(at(37, 'your'), at(37, "it's"), .5); every(at(37, "it's"), T(38), .4, 'snowstep', .8); sfx(at(37, 'your') - .1, 'magic', .5); sfx(at(37, "it's"), 'pop', .8); sfx(at(37, "it's", 1), 'pop', .8)
@scene(38, 39, 'cut')
def n38(c, t):
    a, b, d = at(38, 'ten') - .1, at(38, 'one') - .1, at(38, "she's") - .1; c.move(U(t, T(38), T(39)), (960, 560, 1.05), (1040, 660, 1.45)); c.bg('bus28'); c.tint = MOON; c.act('r28act', [(T(38), 5), (at(38, 'bus') - .1, 6), (b, 0)], 860 if t < b else 760, G - 10, 780); bliz(c, 130); c.glow(1300, 500, 420, (255, 210, 130), .25)
    c.text('MIDNIGHT', 420, 180, 110, T(38) + .1, a, col=YEL); c.text('10 WALK', 420, 180, 120, a, b, col=GRN); c.text("1 CAN'T", 420, 180, 130, b, None, col=YEL, anim='slam')
sfx(at(38, 'bus'), 'knock', 1.); sfx(at(38, 'ten'), 'pop', .8); sfx(at(38, 'one'), 'low', 1.)
@scene(39, 40, 'cut', walk=(1.0, 210))
def n39(c, t):
    b = at(39, 'and') - .1; c.cam(960, 600, lerp(1.02, 1.16, U(t, T(39), T(40)))); c.tremble(0 if t < b else 4); c.bg('sidemount28', dark=.08); c.tint = MOON; sledres(c, 960, G, 1420, 1.0); bliz(c, 190); c.text('ARMS: DONE', 480, 200, 100, at(39, 'arms') - .1, None, col=YEL); c.text('2 MILES LEFT', 1420, 200, 90, at(39, 'two') - .1, None)
    if t > b: sweat(c, 1240, 520, 80)
every(T(39), T(40), .5, 'snowstep', .9); sfx(at(39, 'arms'), 'strain', .5); sfx(at(39, 'two'), 'pop', .7)
_n40 = at(40, 'one') - .1; _go = [at(40, w, k) - .1 for w, k in (('one', 0), ('two', 0), ('good', 0), ('three', 0), ('four', 0), ('good', 1))]
@scene(40, 41, 'cut')
def n40(c, t):
    if t < _n40 - .5: c.move(U(t, T(40), _n40), (960, 560, 1.4), (960, 500, 1.8)); c.bg('sidemount28', dark=.25); c.tint = MOON; c.spr('r28act', 2, 960, G - 10, 840, **c.breathe(.012, 6)); bliz(c, 150)
    else:
        def L(c): c.cam(960, 600, 1); c.pan = 260 * t; c.cyc = .8; c.bg('sidemount28', dark=.05); c.tint = MOON; sledres(c, 640, G, 1250, .8); c.fall('snow', 90, 2.2)
        def R(c): c.cam(960, 560, 1.); c.pan = 0; kit_(c, dark=.1); nina(c, 6 if t < _go[2] else 4 if t < _go[3] else 6, 1500, 740)
        split(c, L, R, lerp(2100, 1130, out3(U(t, _n40 - .5, _n40 - .15))))
        k = max([i for i, q in enumerate(_go) if t >= q], default=-1)
        if k >= 0: c.text(('1', '2', 'GOOD', '3', '4', 'GOOD')[k], 1500 if False else 520, 240, 230 if k not in (2, 5) else 170, _go[k], None, col=YEL if k not in (2, 5) else GRN, anim='slam')
sfx(T(40) + .1, 'click', 1.); [sfx(q, 'thud' if k not in (2, 5) else 'ding', .8) for k, q in enumerate(_go)]; every(_n40, T(41), .4, 'snowstep', .6)
@scene(41, 42, 'whip')
def n41(c, t):
    a = at(41, 'all') - .1; b = at(41, 'the') - .1; c.move(U(t, T(41), T(42)), (960, 560, 1.0), (960, 560, 1.06)); c.bg('house28'); c.tint = (.85, .85, 1.0); crowd(c); [c.spr('people28', n, x, G - 40, h) for n, x, h in ((7, 620, 700), (5, 1300, 640))]; c.spr('r28act', 7, 960, G, 730, **c.breathe(.014, 5)); snow(c); [c.glow(x, 560, 260, (255, 210, 130), .35 + .1 * math.sin(t * 3 + x)) for x in (180, 400, 1500, 1720)]
    c.text('4:00 AM', 960, 120, 110, T(41) + .1, a, col=YEL); c.text('ALL 11', 960, 120, 150, a, None, col=GRN, anim='slam')
sfx(at(41, 'all'), 'boom', .9); sfx(at(41, 'all') + .2, 'clap', .8); sfx(at(41, 'village'), 'warm', .6)
_n42 = at(42, 'just') - .1
@scene(42, 43, 'cut')
def n42(c, t):
    q = at(42, 'she') - .1; c.move(U(t, T(42), T(43)), (960, 620, 1.3), (980, 640, 1.7)); c.bg('house28', dark=.05); c.tint = (.85, .85, 1.0); c.spr('people28', 0, 320, G - 30, 740); c.spr('people28', 3, 1560, G - 30, 660); c.act('n28act', [(T(42), 2), (q, 4), (_n42 + .1, 0)], 900, G - 10, 700); fallg(c, _n42 + .2, 1080, 640, G - 25) if t > _n42 + .2 else None; snow(c, 60)
sfx(_n42 + .5, 'clank', .9); sfx(at(42, 'slippers'), 'pop', .5)
@scene(43, 44, 'cut')
def n43(c, t): c.move(U(t, T(43), T(44)), (960, 700, 1.3), (960, 640, 1.6)); c.bg('house28', dark=.05); c.tint = (.9, .87, 1.0); nina(c, 7, 700, 680); c.spr('r28act', 0, 1130, G - 10, 780, flip=True, **c.breathe()); glasses(c, 960, G - 20, 120); c.glow(960, G - 60, 220, (255, 220, 130), .5); snow(c, 60)
sfx(T(43) + .2, 'love', .8)
# ================= HONEST =================
card(T(44), 'HONEST', 'PART', 1.4)
@scene(44, 45, 'whip')
def z44(c, t): b = at(44, 'but') - .1; c.move(U(t, T(44), T(45)), (960, 580, 1.1), (960, 560, 1.3)); kit_(c); nina(c, 3 if t < b else 1, 1230, 660, flip=True); c.spr('t28act', 0, 720, G - 10, 800, **c.breathe()); c.text('NOT A CAPTAIN', 1300, 150, 90, at(44, 'captain') - .4, b); c.text('GREAT PLAN', 1300, 150, 110, b + .4, None, col=GRN)
sfx(at(44, 'captain'), 'pop', .7); sfx(at(44, 'plan'), 'ding', .7)
_z = [T(45), at(45, 'climb') - .1, at(45, 'carry') - .1, at(45, "that's") - .1]
@scene(45, 46, 'cut')
def z45(c, t):
    k = max(i for i in range(4) if t >= _z[i])
    if k == 0: c.cam(960, 660, 1.3); kit_(c); c.act('k28jar', [(T(45), 5), (T(45) + .5, 6)], 960, G - 10, 700); pic(c, 'props28', 1, -900, 0, 10)
    elif k == 1: climb(c, 't28run', 720, .5, t0=_z[1], tint=AMB)
    elif k == 2: c.cam(960, 580, 1.15); gard(c); c.spr('t28act', 1, lerp(960, 1260, U(t, _z[2], _z[3])), G - 10 - 10 * abs(math.sin(t * 7)), 800, rot=1.6 * math.sin(t * 7))
    else: c.move(U(t, _z[3], T(46)), (960, 580, 1.15), (960, 540, 1.3)); gard(c); c.spr('t28act', 0, 1240, G - 10, 820, **c.breathe()); c.glow(1240, 600, 360, (90, 255, 130), .3)
    c.text(('1. PICK IT UP', '2. CLIMB', '3. CARRY', 'YOUR BODY WAS\nBUILT FOR THIS')[k], 960 if k < 2 else 500, 140 if k < 2 else 260, 110 if k < 3 else 84, _z[k], None, col=YEL if k < 3 else GRN)
sfx(T(45) + .1, 'pop', .8); sfx(_z[1], 'pop', .8); sfx(_z[2], 'pop', .8); sfx(_z[3], 'ding', .7); stepsfx(_z[1], _z[2], .5)
@scene(46, 47, 'cut')
def z46(c, t):
    a, b = at(46, 'people') - .1, at(46, 'their') - .1; c.move(U(t, T(46), T(47)), (900, 580, 1.1), (900, 560, 1.25)); c.bg('living20', blur=2); c.tint = WARM; c.act('rose22', [(T(46), 0), (b, 1)], 560, G - 10, 700)
    x0 = 1080; box(c, x0, 330, 700, 500, .78); [(cv2.rectangle(c.cv, (x0 + 110 + k * 280, int(770 - h * out3(U(t, q, q + .6)))), (x0 + 270 + k * 280, 770), col, -1), label(c, s, x0 + 190 + k * 280, 800, 40)) for k, (h, col, q, s) in enumerate(((130, (90, 170, 255), at(46, 'did') - .1, 'BEFORE'), (300, (90, 235, 100), b, 'AFTER 8 WEEKS'))) if t > q]
    c.text('AGE 90', 1430, 220, 130, a, None, col=YEL); c.text('x2+', 1640, 430, 120, at(46, 'doubled') - .1, None, col=GRN, anim='slam')
sfx(at(46, 'did'), 'pop', .8); sfx(at(46, 'their'), 'riser', .4); sfx(at(46, 'doubled'), 'slam', .9)
_st = at(47, 'stand') - .1
def chair(c, x, y, s=1.): P = lambda a, b: tuple(int(v) for v in c.P(x + a * s, y + b * s)); [cv2.rectangle(c.cv, P(a, b), P(d, e), col, -1) for a, b, d, e, col in ((-150, -560, -118, 0, (30, 52, 84)), (108, -290, 140, 0, (30, 52, 84)), (-150, -310, 140, -262, (52, 92, 146)), (-150, -560, -110, -300, (52, 92, 146)))]
@scene(47, 49, 'cut')
def z47(c, t):
    e = T(48); c.move(U(t, T(47), T(49)), (960, 580, 1.08), (960, 570, 1.18)); c.bg('living20', blur=2); c.tint = WARM; d = 1.15; 
    if t < e: f = 0 if t < _st else (0, 1, 2, 3, 4, 5, 5, 6)[int(((t - _st) / d % 1) * 8)]; s = sheet('n28chair'); c.shadow(700, G - 10, 460); c.fr(s.fr[f], 700, G - 10, 720 / s.ref, sy=1 + .006 * math.sin(t * 2))
    else: s = sheet('n28chair'); c.shadow(700, G - 10, 460); c.fr(s.fr[5], 700, G - 10, 720 / s.ref)
    q = [at(47, 'sit') - .1, at(47, 'cross') - .1, _st, at(47, 'thirty') - .1]
    for k, s in enumerate(('1. SIT', '2. ARMS CROSSED', '3. STAND UP', '30 SECONDS')): c.text(s, 1390, 220 + 125 * k, 84, q[k], e, col=(WHT, WHT, YEL, GRN)[k])
    c.text('AGE 60', 1390, 230, 100, e + .1, None); c.text('12+ = GOOD', 1390, 370, 120, at(48, 'twelve') - .1, None, col=GRN, anim='slam'); c.text('LESS = START NOW', 1390, 510, 74, at(48, 'if') - .1, None, col=YEL)
sfx(q_a := at(47, 'sit') - .1, 'pop', .8); sfx(at(47, 'cross') - .1, 'pop', .8); sfx(_st, 'pop', .8); every(at(47, 'thirty'), T(48), .5, 'clock', .7); sfx(at(48, 'twelve'), 'ding', .9)
@scene(49, 50, 'cut')
def z49(c, t): a, b = at(49, "she'll") - .1, at(49, 'go') - .1; c.move(U(t, T(49), T(50)), (960, 580, 1.1), (960, 560, 1.35)); gard(c); nina(c, 1 if t < a else 2 if t < b else 7, 1180, 660, flip=True); c.spr('t28act', 5 if t < b else 1, 720, G - 10, 800, **c.breathe()); say(c, 'NO.', 1330, 190, at(49, 'no') - .1, b, size=120); c.text('GO ANYWAY.', 960, 150, 130, b, None, col=GRN, anim='slam')
sfx(at(49, 'no'), 'pop', .8); sfx(at(49, 'go'), 'slam', .8)
_ze = at(50, 'the') - .1
@scene(50, NP, 'cut')
def z50(c, t):
    a = at(50, 'write') - .1
    if t < _ze: c.move(U(t, T(50), _ze), (960, 580, 1.08), (960, 560, 1.2)); kit_(c); nina(c, 1, 1230, 660, flip=True); c.spr('t28act', 1, 720, G - 10, 800, **c.breathe()); c.text('WHAT DID SHE\nMAKE YOU CARRY?', 1330, 190, 76, T(50) + .3, a, col=YEL); c.text('COMMENT +\nSUBSCRIBE', 1330, 190, 84, a, None, col=GRN)
    else: climb(c, 't28run', 720, .5, t0=_ze, tint=AMB); pic(c, 'props28', 7, 1560, 330, 200, rot=5 * math.sin(t * 4), world=False); c.text('THE SALT IS UPSTAIRS', 960, 480 if False else 150, 96, _ze, None, col=YEL)
sfx(at(50, 'subscribe'), 'ding', .8); sfx(_ze, 'magic', .8); stepsfx(_ze, DUR - .5, .5, .4)
MUSIC = [(0, T(5), 118, 'am', 'mystery'), (T(5), T(17), 112, 'maj', 'warm'), (T(17), T(26), 108, 'am', 'mystery'), (T(26), T(30), 90, 'am', 'sad'), (T(30), T(36), 100, 'am', 'mystery'), (T(36), T(41), 128, 'am', 'epic'), (T(41), T(44), 92, 'maj', 'love'), (T(44), DUR, 112, 'maj', 'up')]
if __name__ == '__main__': main()
