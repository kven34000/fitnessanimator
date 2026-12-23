# NeonFit 27 - What If the Scariest Guy in School Was Secretly Training You for 10 Years?
import os, sys, functools
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
from stairs import stairs
K.ANCH.update(k27act='mid', z27push='right', z27push2='right', z27sit='mid', z27act='feet', x27act='mid', z27teen='mid', x27teen='mid', zx27run='mid', kids27='mid', props27='mid', people22='feet')
K.REFH.update(k27run=760, k27act=780, z27run=780, z27act=800, z27sit=780, z27push=457, z27push2=456, z27run2=764, x27act=850, z27teen=830, x27teen=845, zx27run=700, kids27=835, people22=850, props27=560)
PK = (0, 7, 5, 1, 2, 4, 2, 1, 5, 7); PT = (0, 5, 2, 1, 3, 6, 4, 6, 3, 1, 5)
RK = (0, 1, 2, 3, 4, 5, 6, 7); DUSK = (1.02, .9, .84); BUS = (1.0, .93, .82)
def runk(c, x, y, h, **k): c.walk('z27run', x, y, h, sh_w=h * .5, **k)
def runt(c, x, y, h, **k): c.walk('z27run2', x, y, h, sh_w=h * .5, **k)
def push(c, n, sq, x, y, h, t0, d): c.spr(n, sq[int(((c.t - t0) / d % 1) * len(sq))], x, y, h, sh_w=h * 1.9)
def rst(t0, t1, cy, g=.5): every(t0 + cy / 4, t1, cy / 2, 'step', g)
INK = (150, 70, 30)
@functools.lru_cache(12)
def pagefr(name, lines, big=112):
    im = Image.new('RGBA', (900, 1100), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, 892, 1092), 26, fill=(250, 243, 222, 255), outline=(40, 34, 40, 255), width=8)
    [d.line((40, y, 860, y), fill=(176, 198, 222, 255), width=3) for y in range(210, 1060, 132)]; d.line((130, 12, 130, 1088), fill=(226, 130, 130, 255), width=4)
    d.text((165, 178), name, font=font(F_HAND, 124), fill=(40, 60, 150, 255), anchor='ls'); [d.text((165, (300 + i * 112) if big < 90 else (330 + i * 132)), l, font=font(F_HAND, big), fill=(40, 60, 150, 255), anchor='ls') for i, l in enumerate(lines)]
    return make_fr(np.array(im), 450, 550)
def page(c, name, lines, t0, x=960, y=540, h=900, rot=-2., big=112):
    k = back(U(c.t, t0, t0 + .3)); f = pagefr(name, tuple(lines), big); c.fr(f, x, y, h / 1100 * k, rot=rot + 6 * (1 - k), tint=(1., 1., 1.))
# ---------- YEAR / MILE ----------
YK = [(T(9), 1, '14:00'), (T(11), 2, '12:30'), (T(13), 3, '11:00'), (T(16), 5, '7:50'), (T(20), 8, '6:40'), (T(25), 10, '5:55')]
HON = [(T(9), T(10)), (T(11) + 1.9, T(12)), (T(13) + 1.8, T(15)), (T(16) + 1.8, T(17)), (T(20) + 1.8, at(21, 'take') - .1), (T(25) + 1.8, at(25, 'max') - .1)]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    y, m = [(y, m) for q, y, m in YK if t >= q][-1]; x = 1920 - 540; box(c, x, 36, 500, 150); label(c, f'YEAR {y}', x + 255, 84, 62, YEL); label(c, f'MILE {m}', x + 255, 146, 50, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t): q = at(0, 'secretly') - .1; c.move(U(t, 0, T(1)), (960, 620, 1.05), (1000, 520, 1.3)); c.bg('school'); c.tint = (.92, .9, .95); c.spr('x27act', 0, 1180, G, 820, **c.breathe()); c.spr('z27act', 0, 640, G, 500, **c.breathe(.014, 9)); c.text('SCARIEST GUY\nIN SCHOOL', 470, 200, 100, at(0, 'scariest') - .05, q, col=RED); c.text('SECRET\nCOACH?!', 460, 210, 130, q, at(0, 'for') - .05, col=YEL, anim='slam'); c.text('10 YEARS', 460, 200, 140, at(0, 'for') - .05, None, col=YEL, anim='slam')
sfx(at(0, 'scariest'), 'low', 1.); sfx(at(0, 'secretly'), 'slam', .9); sfx(at(0, 'for'), 'slam', 1.)
@scene(1, 2, 'cut', walk=(.52, 900))
def h1(c, t):
    q = at(1, 'so') - .1
    if t < q: c.pan = 0; c.move(U(t, T(1), q), (900, 640, 1.15), (960, 600, 1.35)); c.bg('bus27'); c.tint = BUS; c.spr('x27act', 6, 960, G, 760); c.text('HIS SEAT', 470, 220, 120, at(1, 'seat') - .1, None, col=RED)
    else: c.cam(960, 600, 1.1); c.bg('sideschool'); c.tint = WARM; runk(c, 960, G, 620); c.speed(.3, 26); c.text('SO YOU RUN', 960, 180, 130, at(1, 'run') - .15, None, col=YEL)
sfx(at(1, 'seat'), 'thud', .8); sfx(at(1, 'so'), 'whoosh', .8); rst(at(1, 'so'), T(2), .52)
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, 'so') - .1; c.move(U(t, T(2), T(3)), (960, 560, 1.05), (960, 520, 1.25)); c.bg('shed27'); c.tint = WARM
    if t < q: u = U(t, T(2) + .3, T(2) + .9); c.spr('x27act', 2, 620, G, 700); pic(c, 'props27', 5, lerp(700, 1000, u), lerp(420, 490, u) - 300 * math.sin(u * 3.14), 170, rot=360 * u)
    else: pic(c, 'props27', 5, 1000, 490, 170); climbk(c, U(t, q, T(3)), 1000); c.text('SO YOU CLIMB', 440, 200, 100, at(2, 'climb') - .15, None, col=YEL)
def climbk(c, u, x=1000, top=640, h=430):
    c.spr('z27act', 3, x + 8 * math.sin(c.t * 9), lerp(G + 20, top + 200, u) + 10 * math.sin(c.t * 18), h, rot=5 * math.sin(c.t * 9), shadow=u < .1)
sfx(T(2) + .3, 'whoosh', .9); sfx(T(2) + .95, 'thud', .9); every(at(2, 'so'), T(3), .35, 'knock', .5)
@scene(3, 4, 'cut')
def h3(c, t): c.move(U(t, T(3), T(4)), (960, 560, 1.15), (960, 520, 1.45)); c.bg('stairs27', tint=(.7, .62, .85)); c.tint = (.85, .8, .95); c.spr('z27act' if t < at(3, 'for') - .1 else 'z27teen', 6 if t < at(3, 'for') - .1 else 5, 760, G, 560 if t < at(3, 'for') - .1 else 760, **c.breathe(.01, 8)); c.text('YOU HATE HIM', 960, 150, 130, at(3, 'hate') - .05, None, col=RED, anim='slam'); c.text('FOR 10 YEARS', 1390, 330, 90, at(3, 'for') - .1, None, col=YEL)
sfx(at(3, 'hate'), 'slam', .9); sfx(at(3, 'for'), 'whoosh', .7)
@scene(4, 5, 'cut')
def h4(c, t):
    q = at(4, 'and', 1) - .1; c.cam(960, 540, 1); c.bg('shed27', blur=12, dark=.35)
    if t < q: c.fr(sheet('props27').fr[0], 960, 960, 1.5 * back(U(t, T(4), T(4) + .4)), rot=-4 + 3 * math.sin(t * 2)); c.glow(960, 560, 520, (120, 190, 255), .3)
    else: k = int((t - q) / .32); page(c, 'You', ['day %d' % (k * 412 + 1), 'you', 'you', 'YOU', 'you again'], q, 960 + 4 * math.sin(k * 9), 540, 960, -2 + (k % 3 - 1) * 1.6); c.text('IT IS ABOUT YOU', 960, 160, 110, at(4, 'your') - .1, None, col=YEL)
sfx(at(4, 'notebook'), 'reveal', .9); every(at(4, 'and', 1), T(5), .32, 'paper', .8)
# ================= GRADE 1 =================
card(T(5), 'YEAR 1', 'SMALLEST KID', 1.7)
@scene(5, 6, 'whip')
def a5(c, t):
    q = at(5, 'when') - .1; c.move(U(t, T(5), T(6)), (960, 560, 1.05), (900, 590, 1.22)); c.bg('shed27' if t > q else 'class26'); c.tint = WARM
    if t < q: c.spr('kids27', 1, 560, G - 20, 640), c.spr('people22', 3, 1400, G - 20, 620); c.spr('z27act', 0, 960, G, 430)
    else: c.spr('t26teach', 4, 640, G, 760); c.spr('z27act', 1, 1030 + 10 * math.sin(t * 9), G - 40 - 24 * abs(math.sin(t * 5)), 430, rot=-10 + 6 * math.sin(t * 7), shadow=False); wind(c, t)
    c.text('WIND: 1\nYOU: 0', 1480, 220, 100, at(5, 'blows') - .1, None, col=YEL)
def wind(c, t):
    r = random.Random(3); lay = c.cv.copy()
    for i in range(16): y = r.uniform(120, 960); L = r.uniform(200, 460); x = (r.uniform(0, 2400) + t * r.uniform(1300, 2200)) % 2600 - 400; cv2.line(lay, (int(x), int(y)), (int(x + L), int(y + 8 * math.sin(t * 3 + i))), (255, 250, 240), 5, cv2.LINE_AA)
    cv2.addWeighted(lay, .55, c.cv, .45, 0, dst=c.cv)
sfx(at(5, 'when'), 'whoosh', 1.); sfx(at(5, 'when') + .9, 'whoosh', .8); sfx(at(5, 'sleeve'), 'pop', .8)
K.ANCH.update(t26teach='feet'); K.REFH.update(t26teach=806)
@scene(6, 7, 'cut')
def a6(c, t): q = at(6, 'refrigerator') - .2; c.move(U(t, T(6), T(7)), (960, 560, 1.05), (960, 540, 1.15)); c.bg('school', blur=2); c.tint = NOON; c.spr('x27act', 0, 860, G, 800, **c.breathe()); c.text('MAX, 7', 1420, 230, 130, at(6, 'max') - .1, q, col=YEL); (fridge(c, 1430, G - 10, 720 * back(U(t, q, q + .3))) if t > q else None); c.text('=', 1180, 560, 160, q, None, world=False)
def fridge(c, x, y, h):
    if h < 20: return
    x0, y0 = c.P(x - h * .24, y - h); x1, y1 = c.P(x + h * .24, y); P_ = lambda a, b: (int(a), int(b)); cv2.rectangle(c.cv, P_(x0, y0), P_(x1, y1), (20, 14, 16), -1); cv2.rectangle(c.cv, P_(x0 + 8, y0 + 8), P_(x1 - 8, y1 - 8), (232, 226, 214), -1); m = y0 + (y1 - y0) * .36; cv2.line(c.cv, P_(x0, m), P_(x1, m), (20, 14, 16), 8); [cv2.rectangle(c.cv, P_(x0 + 34, a), P_(x0 + 52, b), (120, 112, 108), -1) for a, b in ((m - 130, m - 40), (m + 40, m + 210))]; cv2.rectangle(c.cv, P_(x1 - 60, y0 + 8), P_(x1 - 8, y1 - 8), (206, 198, 186), -1)
sfx(at(6, 'max'), 'pop', .8); sfx(at(6, 'refrigerator') - .1, 'boom', .9)
@scene(7, 8, 'cut')
def a7(c, t): a, b = at(7, 'he') - .1, at(7, "that's") - .1; c.move(U(t, T(7), T(8)), (960, 620, 1.1), (900, 600, 1.4)); c.bg('bus27'); c.tint = BUS; c.act('z27sit', [(T(7), 0), (a, 1)], 1180, G, 560); c.spr('x27act', 1 if t > b else 0, lerp(-300, 640, out3(U(t, a - .3, a + .1))), G, 800) if t > a - .3 else None; say(c, "THAT'S MY SEAT.", 1330, 170, b, None, col=(40, 40, 46), size=84)
sfx(at(7, 'he'), 'boom', .9); sfx(at(7, "that's"), 'low', .9)
@scene(8, 9, 'cut')
def a8(c, t): q = at(8, 'he') - .1; c.move(U(t, T(8), T(9)), (960, 520, 1.0), (960, 560, 1.2)); c.bg('bus27'); c.tint = BUS; c.text('30 EMPTY SEATS', 960, 180, 120, at(8, 'thirty') - .1, q, col=YEL); c.spr('x27act', 6, 960, G, 760) if t > q else None; c.text('ALL HIS', 960, 150, 140, at(8, 'all') - .1, None, col=RED, anim='slam')
sfx(at(8, 'thirty'), 'pop', .7); sfx(at(8, 'he'), 'thud', .9); sfx(at(8, 'all'), 'slam', .8)
_bl = at(9, 'you', 1) - .1
@scene(9, 10, 'whip', walk=(.5, 950, _bl, .5))
def a9(c, t):
    if t < _bl: c.cam(960, 600, 1.08); c.bg('sideschool'); c.tint = WARM; runk(c, 960, G, 620); c.speed(.3, 26); c.text('1 MILE', 430, 220, 140, at(9, 'one') - .1, None, col=YEL); c.text('+ BACKPACK', 430, 350, 80, at(9, 'with') - .1, None)
    else: q = at(9, 'and') - .1; c.pan = 0; c.move(U(t, _bl, T(10)), (960, 660, 1.2), (960, 740, 1.7)); c.bg('school'); c.tint = NOON; c.spr('z27act', 5, 960, G, 560, **c.breathe(.03, 9)); sweat(c, 1040, 560, 100, 6); c.text('LATE', 470, 220, 150, at(9, 'bell') - .1, q, col=RED); c.text('FACE: GONE', 470, 220, 110, at(9, "can't") - .1, None, col=YEL)
rst(T(9), _bl, .5); sfx(at(9, 'bell') - .1, 'bell', 1.); sfx(at(9, "can't"), 'pop', .8)
@scene(10, 11, 'cut')
def a10(c, t): c.move(U(t, T(10), T(11)), (960, 600, 1.1), (900, 620, 1.35)); c.bg('room26', tint=(1.1, 1.05, 1.1)); c.spr('z27sit', 5, 900, G, 660, **c.breathe()); c.text('6:50', 1430, 220, 190, at(10, 'ten') - .1, None, col=GRN, anim='slam'); c.text('7:00', 1430, 220, 190, T(10) + .1, at(10, 'ten') - .1)
sfx(T(10) + .1, 'alarm', .6); sfx(at(10, 'ten'), 'slam', .7)
# ================= YEAR 2 =================
card(T(11), 'YEAR 2', 'THE ROOF', 1.6)
@scene(11, 12, 'whip')
def b11(c, t):
    q = at(11, 'puts') + .1; m = at(11, 'every') - .1; o = at(11, "he's") - .1; u = U(t, q, q + .6); c.move(U(t, T(11), T(12)), (960, 560, 1.05), (900, 560, 1.25)); c.bg('shed27'); c.tint = WARM; c.act('x27act', [(T(11), 0), (q, 2), (o, 5)], 620, G, 720); pic(c, 'props27', 5, lerp(700, 1000, u), lerp(420, 490, u) - 300 * math.sin(u * 3.14), 170, rot=360 * u); c.spr('z27act', 2, 1380, G, 440); c.text('EVERY MONDAY', 960, 170, 110, m, o, col=YEL); c.text('VERY ORGANIZED', 900, 150, 90, o, None, col=GRN)
sfx(at(11, 'puts') + .1, 'whoosh', .9); sfx(at(11, 'puts') + .7, 'thud', .9); sfx(at(11, 'every'), 'pop', .8); sfx(at(11, 'organized'), 'pop', .8)
_sp = at(12, 'by') - .1
@scene(12, 13, 'cut')
def b12(c, t):
    q = at(12, 'the') - .1; c.bg('shed27'); c.tint = WARM
    if t < _sp: c.move(U(t, T(12), _sp), (1000, 620, 1.2), (1000, 560, 1.45)); c.bg('shed27'); pic(c, 'props27', 5, 1140, 490, 170); climbk(c, .75 * U(t, T(12), _sp) + .05 * math.sin(t * 5), 1000); sweat(c, 1050, 560, 90, 5); c.text('20 MIN', 440, 220, 130, q, None, col=RED)
    else: c.move(U(t, _sp, T(13)), (960, 520, 1.25), (1000, 420, 1.6)); c.bg('shed27'); pic(c, 'props27', 5, 1140, 490, 170); c.spr('z27act', 4, 980, 540, 430, **c.breathe(.014, 5)); c.text('20 SEC', 440, 220, 130, _sp + .2, None, col=GRN, anim='slam')
every(T(12) + .2, _sp, .42, 'knock', .45); sfx(_sp + .2, 'slam', .8); sfx(at(12, 'sandwich'), 'pop', .8)
# ================= YEAR 3 =================
card(T(13), 'YEAR 3', '4 FLOORS', 1.5)
_st = at(13, 'you') - .1
@scene(13, 14, 'whip')
def b13(c, t):
    if t < _st: c.move(U(t, T(13), _st), (960, 580, 1.1), (900, 560, 1.35)); c.bg('stairs27'); c.tint = WARM; c.spr('x27act', 3, 760, G, 780); c.spr('z27act', 2, 1240, G, 480); say(c, "IT'S BROKEN.", 760, 130, at(13, 'broken') - .3, None, col=(40, 40, 46), size=84)
    else:
        c.cam(960, 560, 1.05); q = (t - _st) / .95; dn = t > at(13, 'down') - .1; stairs(c, 2 * q, 900, 880, 150, 97, up=-1 if dn else 1); c.spr('z27sit', 4, 900, 885 - 26 * abs(math.sin(q * 2 * math.pi)), 560, rot=3 * math.sin(q * 2 * math.pi), shadow=False); n = min(4, 1 + int((t - _st) / .8)); c.text(f'FLOOR {n}', 430, 220, 120, None, None, col=YEL); c.text('ALL DAY', 1450, 330, 110, at(13, 'all') - .1, None)
sfx(at(13, 'closes'), 'knock', 1.2); sfx(at(13, 'broken'), 'pop', .8); every(_st + .2, T(14), .475, 'step', .6)
@scene(14, 15, 'cut')
def b14(c, t):
    a = [at(14, 'he') - .1, at(14, 'he', 1) - .1, at(14, 'he', 2) - .1]; c.move(U(t, T(14), T(15)), (960, 560, 1.05), (860, 480, 1.4)); c.bg('stairs27', blur=2); c.tint = (.95, .92, .92); c.act('x27act', [(T(14), 0), (a[2], 5)], 760, G, 780); [c.text(s, 1400, 270 + i * 160, 96, q, None, col=col) for i, (s, q, col) in enumerate((('NEVER HITS', a[0], WHT), ('NEVER STEALS', a[1], WHT), ('JUST "LONGER"', a[2], YEL)))]
words_sfx(14, ['never']); sfx(at(14, 'never', 1), 'pop', .8); sfx(at(14, 'longer') - .3, 'low', .9)
@scene(15, 16, 'cut')
def b15(c, t): q = at(15, 'because') - .1; c.move(U(t, T(15), T(16)), (960, 680, 1.15), (1020, 720, 1.6)); c.bg('room26', tint=(.85, .85, 1.05)); c.tint = (.9, .9, 1.0); push(c, 'z27push', PK, 960, G, 380, T(15), 1.2); c.text('EVERY NIGHT', 960, 180, 110, at(15, 'every') - .1, q, col=YEL); c.text('I WILL PUSH BACK', 960, 180, 100, q, None, col=RED)
rst(T(15), T(16), 1.2, .4); sfx(at(15, 'push', 1) - .1, 'low', .8)
# ================= YEAR 5 =================
card(T(16), 'YEAR 5', 'FASTER', 1.6)
@scene(16, 17, 'whip', walk=(.46, 1150))
def d16(c, t): q = at(16, "you're") - .1; b = at(16, 'you', 1) - .1; c.cam(960, 600, lerp(1.05, 1.2, U(t, T(16), T(17)))); c.bg('sideschool' if t < q else 'sidetrack'); c.tint = WARM; runt(c, 960, G, 660); c.speed(.45, 34); c.text('UNDER 8:00', 430, 260, 120, at(16, 'eight') - .1, q, col=GRN, anim='slam'); c.text('YOU LIKE\nBEING 1ST', 430, 260, 104, at(16, 'just') - .1, None, col=YEL)
rst(T(16), T(17), .46); sfx(at(16, 'eight'), 'slam', .8); sfx(at(16, 'first'), 'reveal', .7)
_wh = at(17, 'turn') - .1
@scene(17, 18, 'cut')
def d17(c, t):
    b = at(17, 'they') - .1; m = at(17, 'you', 1) - .1 if False else at(17, 'think') - .3; w = at(17, 'walk') - .1; c.move(U(t, T(17), T(18)), (960, 600, 1.1), (960, 560, 1.3)); c.bg('school'); c.tint = NOON; dx = 700 * U(t, w, w + 1.2)
    if t < m: c.act('kids27', [(T(17), 3), (_wh, 5)], 1420 + dx, G, 760); c.act('kids27', [(T(17), 4), (_wh, 6)], 1700 + dx, G - 10, 740); c.spr('z27teen', 6, 640, G, 700, flip=False); (c.spr('x27teen', 0, 200, G - 60, 700, alpha=1.) if b < t else None)
    else: c.spr('z27teen', 2 if False else 0, 860, G, 720, **c.breathe(.015, 6)); c.text('MY NEW MUSCLES!', 960, 160, 104, m, None, col=GRN)
    c.text('ONCE.', 760, 190, 130, at(17, 'once') - .1, b, col=YEL)
sfx(at(17, 'once'), 'pop', .8); sfx(_wh, 'low', 1.); every(at(17, 'walk'), at(17, 'walk') + 1.1, .22, 'step', .6); sfx(at(17, 'muscles') - .4, 'pop', .8)
_mx = at(18, 'just') - .1
@scene(18, 20, 'cut')
def d18(c, t):
    b = at(18, 'far') - .1; e = T(19); c.bg('school')
    if t < _mx: c.move(U(t, T(18), _mx), (960, 560, 1.0), (960, 540, 1.1)); c.bg('school'); c.tint = NOON; c.spr('z27teen', 6, 500, G, 720, flip=True); c.text('NOBODY', 1240, 220, 120, at(18, 'nobody') - .1, None, col=YEL)
    else: c.move(U(t, _mx, T(20)), (960, 560, 1.0), (1330, 740, 2.3)); c.bg('school'); c.tint = NOON; c.spr('x27act', 4, 1330, 850, 260 if False else 300); c.text('TYING HIS SHOE', 500, 220, 96, at(18, 'tying') - .1, e, col=YEL); c.text('AGAIN.', 500, 220, 140, e + .1, None, col=YEL)
sfx(T(18), 'whoosh', .7); sfx(at(18, 'max') - .1, 'low', .7); sfx(at(18, 'tying'), 'pop', .8); sfx(T(19) + .2, 'pop', .8)
# ================= YEAR 8 =================
card(T(20), 'YEAR 8', '+4 INCHES', 1.6)
@scene(20, 21, 'whip')
def e20(c, t): q = at(20, 'your') - .1; c.move(U(t, T(20), T(21)), (960, 560, 1.1), (900, 500, 1.4)); c.bg('stairs27', blur=2); c.tint = WARM; c.spr('z27teen', 0 if t > q else 6, 820, G, lerp(560, 780, ease(U(t, T(20) + .8, T(20) + 1.9))), **c.breathe()); c.text('RIIIP', 1400, 360, 170, at(20, 'give') - .1, None, col=YEL, rot=-8, anim='slam')
sfx(at(20, 'grow'), 'riser', .4); sfx(at(20, 'give'), 'paper', 1.6); sfx(at(20, 'give') + .05, 'snap', .8)
@scene(21, 22, 'cut')
def e21(c, t): a, b = at(21, 'drops') - .05, at(21, 'take') - .1; c.shake(a + .15, 16, .3); c.move(U(t, T(21), T(22)), (960, 600, 1.05), (940, 560, 1.3)); c.bg('stairs27'); c.tint = WARM; (c.act('x27teen', [(T(21), 1), (a + .1, 0), (b, 5)], lerp(300, 620, out3(U(t, T(21), a))), G, 800) if True else None); (c.shadow(960, G, 300), pic(c, 'props27', 2, 960, G + 4, 210)) if t > a + .1 else None; c.spr('z27teen', 6, 1330, G, 760, flip=True); say(c, 'TAKE IT TO THE GYM.', 980, 120, b, at(21, "it's") - .1, col=(40, 40, 46), size=70); say(c, "IT'S HEAVY.", 980, 120, at(21, "it's") - .1, at(21, 'you', 1) - .1, col=(40, 40, 46), size=80); say(c, "YOU WON'T MAKE IT.", 980, 120, at(21, "won't") - .25, None, col=(40, 40, 46), size=74)
sfx(at(21, 'drops') + .1, 'boom', 1.); sfx(at(21, 'take'), 'low', .7)
_gm = at(22, 'the') - .1
@scene(22, 24, 'cut')
def e22(c, t):
    g = at(22, 'are') - .1; n = T(23); s = at(23, 'now') - .1
    if t < _gm: c.move(U(t, T(22), _gm), (960, 600, 1.15), (1000, 600, 1.4)); c.bg('sidetrack'); c.tint = WARM; c.spr('z27teen', 1, lerp(700, 1040, U(t, T(22), _gm)), G - 12 * abs(math.sin(t * 7)), 760); c.text('60 LB', 430, 230, 170, at(22, 'sixty') - .1, None, col=YEL, anim='slam')
    else: c.move(U(t, _gm, T(24)), (960, 580, 1.1), (960, 540, 1.3)); c.bg('track27'); c.tint = WARM; c.spr('kids27', 7, 1330, G, 800, flip=True); c.act('z27teen', [(_gm, 1), (n, 6), (s, 2)], 760, G, 760); say(c, 'ARE YOU ON THE TEAM?', 900, 110, g, n, col=(170, 40, 40), size=64); c.text('NO.', 760, 130, 120, n + .05, s, col=WHT); c.text('YES.', 960, 160, 160, s, None, col=GRN, anim='slam')
sfx(T(22) + .1, 'step', .6); sfx(at(22, 'sixty'), 'slam', .9); sfx(at(22, 'are') - .1, 'whistle', .8); sfx(at(23, 'now'), 'reveal', 1.)
@scene(24, 25, 'cut')
def e24(c, t):
    q, b = at(24, "he's") - .1, at(24, 'next') - .1; c.move(U(t, T(24), T(25)), (960, 600, 1.05), (900, 640, 1.3)); c.bg('stairs27'); c.tint = WARM; c.act('z27teen', [(T(24), 5), (q, 7)], 1250, G, 740, flip=True)
    if t < b: c.text('GONE', 560, 250, 150, q, None, col=YEL)
    else: c.shadow(700, G, 360); k = 1 + .3 * (1 - out3(U(t, b, b + .3))); pic(c, 'props27', 2, 700, G + 4, 250 * k); c.text('70 LB', 700, 250, 170, at(24, 'seventy') - .15, None, col=YEL, anim='slam')
sfx(at(24, "he's"), 'whoosh', .7); sfx(at(24, 'next'), 'thud', 1.); sfx(at(24, 'seventy'), 'boom', .8)
# ================= YEAR 10 =================
card(T(25), 'YEAR 10', 'TODAY IT ENDS', 1.8)
@scene(25, 26, 'whip')
def f25(c, t): q = at(25, 'max') - .15; c.move(U(t, T(25), T(26)), (960, 560, 1.05), (900, 500, 1.55)); c.bg('shed27', tint=DUSK); c.tint = DUSK; c.act('z27teen', [(T(25), 6), (at(25, 'ten'), 0), (q, 5)], 760, G, 800); c.text('10 YEARS', 1400, 230, 130, at(25, 'ten') - .1, q, col=YEL); say(c, 'MAX. NOW.', 1350, 230, q + .1, None, size=130)
sfx(at(25, 'ten'), 'low', 1.); sfx(q_ := at(25, 'max'), 'slam', 1.)
@scene(26, 27, 'cut')
def f26(c, t): q = at(26, "you're") - .1; c.move(U(t, T(26), T(27)), (960, 560, 1.1), (960, 480, 1.4)); c.bg('shed27', tint=DUSK); c.tint = DUSK; c.spr('z27teen', 5, 620, G, 800); c.spr('x27teen', 6, 1290, G, 810, flip=False); cv2.line(c.cv, tuple(map(int, c.P(560, 205))), tuple(map(int, c.P(1360, 205))), (64, 214, 255), 7, cv2.LINE_AA) if t > q else None; c.text('SAME HEIGHT', 960, 110, 90, q, None, col=YEL)
sfx(at(26, "you're"), 'reveal', .6)
@scene(27, 28, 'cut')
def f27(c, t): q = at(27, 'took') - .1; c.move(U(t, T(27), T(28)), (1240, 480, 1.35), (1240, 400, 1.65)); c.bg('shed27', tint=DUSK); c.tint = DUSK; c.act('x27teen', [(T(27), 0)], 1240, G, 810); say(c, 'TOOK YOU LONG ENOUGH.', 540, 230, q, None, col=(40, 40, 46), size=66)
sfx(at(27, 'took'), 'low', .9)
_nb = at(28, 'falls') - .1
@scene(28, 29, 'cut')
def f28(c, t):
    a = at(28, 'old') - .1; X = lerp(1240, 1560, U(t, T(28), a))
    if t < a: c.move(U(t, T(28), a), (1100, 580, 1.08), (1100, 600, 1.2)); c.bg('shed27', tint=DUSK); c.tint = DUSK; c.spr('x27teen', 3, X, G - 90 * U(t, T(28), a), lerp(800, 640, U(t, T(28), a)), rot=1.5 * math.sin(t * 8)); u = U(t, _nb, _nb + .4); (pic(c, 'props27', 0, 1080, lerp(700, G - 10, u * u), 130, rot=lerp(0, 70, u)) if t > _nb else None)
    else: c.cam(960, 540, 1); c.bg('shed27', blur=12, dark=.3); c.fr(sheet('props27').fr[0], 960, 970, 1.6 * back(U(t, a, a + .3)), rot=-4); c.text('YOUR NAME', 960, 530, 100, at(28, 'name') - .2, None, col=(250, 240, 215), rot=-14, f=F_HAND)
every(T(28) + .2, _nb, .45, 'step', .6); sfx(at(28, 'falls') + .25, 'paper', 1.3); sfx(at(28, 'name') - .1, 'reveal', 1.)
@scene(29, 30, 'cut')
def g29(c, t): q = at(29, 'the', 1) - .1; c.cam(960, 540, 1); c.bg('shed27', blur=12, dark=.3); page(c, 'Page 1', ['', "The small kid", "can't run.", '', 'Take the seat.'] if t > at(29, 'take') - .1 else ['', "The small kid", "can't run."] if t > q else [''], T(29), rot=-2); (pic(c, 'z27sit' if False else 'z27act', 0, 1590, G, 460) if t > q else None)
sfx(T(29), 'paper', 1.); sfx(at(29, 'the', 1), 'scribble', 1.); sfx(at(29, 'take'), 'scribble', 1.1)
@scene(30, 31, 'cut')
def g30(c, t):
    q = [at(30, 'fourteen') - .1, at(30, 'he') - .1, at(30, 'roof') - .1]; L_ = ['', '14 minutes.', "He didn't cry.", '', 'Roof on Monday.']; n = 1 if t < q[0] else 2 if t < q[1] else 3 if t < q[2] else 5; c.cam(960, 540, 1); c.bg('shed27', blur=12, dark=.3); page(c, 'Page 2', L_[:n], T(30), rot=1.5); (pic(c, 'z27act', 5, 320, G, 460) if t > q[0] else None); (pic(c, 'props27', 5, 1610, 780, 300, rot=8 * math.sin(t * 3)) if t > q[2] else None)
sfx(T(30), 'paper', 1.); [sfx(at(30, w), 'scribble', .9) for w in ('fourteen', 'he', 'roof')]
@scene(31, 32, 'cut')
def g31(c, t):
    q = [at(31, w) - .1 for w in ('times', 'heights', 'weights', 'what', 'who')]
    if t < q[0]: c.move(U(t, T(31), q[0]), (960, 640, 1.1), (960, 680, 1.45)); c.bg('shed27', tint=DUSK); c.tint = DUSK; c.spr('z27teen', 4, 960, G, 700, **c.breathe()); c.text('10 YEARS\nOF NOTES', 1450, 230, 100, at(31, 'ten') - .1, None, col=YEL)
    else:
        L_ = ['mile: 14:00 ... 5:55', "height: 3'9 ... 6'0", 'weight: 44 ... 175 lb', 'ate: sandwich, 2 eggs', 'bothered by: Rick', 'I talked to Rick.']; n = sum(t >= x for x in q); n = 6 if t > at(31, 'said') - .2 else n; c.cam(960, 540, 1); c.bg('shed27', blur=12, dark=.3); page(c, 'You', L_[:n], q[0], h=960, rot=-1.5, big=84)
sfx(q0 := at(31, 'times'), 'paper', 1.); [sfx(at(31, w), 'scribble', .8) for w in ('times', 'heights', 'weights', 'what', 'who', 'said')]
@scene(32, 33, 'cut')
def g32(c, t):
    q = at(32, 'a', 1) - .1; b = at(32, 'he') - .1; b2 = at(32, 'he', 1) - .1; c.cam(960, 540, 1); c.bg('shed27', blur=14, dark=.4); X = lerp(960, 640, ease(U(t, b2 - .1, b2 + .3))); c.fr(sheet('props27').fr[3], X, 990, 1.6 * back(U(t, T(32) + .2, T(32) + .5)) * lerp(1, 1.05, U(t, T(32), T(33))), rot=-3 + 1.5 * math.sin(t * 1.5)); c.glow(X, 540, 560, (255, 215, 140), .25)
    if t > b2: c.spr('z27act', 2, 1400, 1010, 720 * back(U(t, b2, b2 + .3)), shadow=False); c.text('=', 1060, 560, 170, b2 + .1, None, col=YEL)
    c.text('LIKE MAX...', 1480, 220, 100, b, b2)
sfx(T(32) + .3, 'reveal', .8); sfx(at(32, 'he', 1), 'boom', .8)
RIV = (.95, .86, .92)
@scene(33, 34, 'whip')
def r33(c, t): q = at(33, 'my') - .1; c.move(U(t, T(33), T(34)), (960, 580, 1.0), (840, 640, 1.45)); c.bg('river27'); c.tint = RIV; c.spr('x27teen', 4, 760, G - 40, 760, **c.breathe(.008, 2)); (c.spr('z27teen', 6, 1420, G - 30, 780, flip=True) if t < q + .1 else c.spr('z27teen', 6, 1420, G - 30, 780, flip=True)); say(c, 'MY BROTHER. DANNY.', 620, 190, q, at(33, 'he', 1) - .1, col=(40, 40, 46), size=72); say(c, 'HE WAS THE SMALLEST TOO.', 640, 190, at(33, 'he', 1) - .1, None, col=(40, 40, 46), size=62)
sfx(at(33, 'my'), 'low', .7)
@scene(34, 35, 'cut')
def r34(c, t):
    a, b = at(34, 'but') - .1, at(34, 'there', 1) - .1; c.cam(960, 540, 1); c.bg('river27', blur=10, tint=(.6, .55, .72)); u = U(t, T(34), T(35)); c.fr(sheet('props27').fr[3], 960, lerp(1000, 970, u), 1.55 + .1 * u, rot=-3, tint=(lerp(1, .62, u), lerp(1, .62, u), lerp(1, .74, u))); c.text('HE RAN', 380, 260, 110, at(34, 'he', 1) - .1, a); c.text('NOT FAST\nENOUGH', 400, 260, 100, a, None, anim='fade'); c.fade(.9 * U(t, b + .2, T(35)))
sfx(at(34, 'but'), 'low', 1.); every(at(34, 'he', 1), at(34, 'but'), .3, 'heart', .8)
@scene(35, 36, 'cut')
def r35(c, t):
    q = at(35, 'and') - .1; r_ = at(35, 'and', 1) - .1; 
    if t < q: c.move(U(t, T(35), q), (800, 550, 1.1), (800, 540, 1.25)); c.bg('river27'); c.tint = RIV; c.spr('x27teen', 5, 760, G - 40, 800, **c.breathe())
    elif t < r_: c.move(U(t, q, r_), (960, 620, 1.1), (960, 640, 1.4)); c.bg('sideschool', tint=(1.1, .98, .8)); c.tint = (1.08, .98, .82); c.spr('z27act', 0, 960, G, 560); c.text('SAME JACKET', 430, 260, 92, at(35, 'same') - .1, None, col=YEL); c.text('SAME HAIRCUT', 1480, 260, 88, at(35, 'same', 1) - .1, None, col=YEL)
    else: c.cyc = .7; c.pan = 500 * (t - r_); c.cam(960, 620, 1.2); c.bg('sideschool', tint=(1.1, .98, .8)); c.tint = (1.08, .98, .82); runk(c, 900, G, 560); sweat(c, 960, 560, 100, 6); c.text('MISSED THE BUS', 960, 180, 100, at(35, 'bus') - .3, None)
sfx(at(35, 'and'), 'whoosh', .7); sfx(at(35, 'same'), 'pop', .8); sfx(at(35, 'same', 1), 'pop', .8); rst(at(35, 'and', 1), T(36), .7)
@scene(36, 37, 'cut')
def r36(c, t): q = at(36, "could've") - .3; c.move(U(t, T(36), T(37)), (1300, 560, 1.4), (1300, 520, 1.6)); c.bg('river27'); c.tint = RIV; c.act('z27teen', [(T(36), 6), (q, 7)], 1330, G - 30, 800, flip=True); say(c, "YOU COULD'VE JUST\nBEEN MY FRIEND.", 400, 230, q, None, size=62)
sfx(at(36, "could've") - .2, 'low', .6)
@scene(37, 38, 'cut')
def r37(c, t): q = at(37, 'i') - .1; b = at(37, 'i', 2) - .1; c.move(U(t, T(37), T(38)), (760, 640, 1.35), (760, 580, 1.75)); c.bg('river27'); c.tint = RIV; c.act('x27teen', [(T(37), 4)], 760, G - 40, 780); say(c, "I WAS 7. I DIDN'T KNOW HOW.", 960, 170, q, b, col=(40, 40, 46), size=70); say(c, 'I ONLY KNEW HOW TO\nMAKE YOU FASTER.', 1300, 230, b, None, col=(40, 40, 46), size=70)
@scene(38, 39, 'cut')
def r38(c, t): a, b, d = at(38, 'because') - .1, at(38, 'and', 1) - .1, at(38, 'and', 2) - .1; c.move(U(t, T(38), T(39)), (1330, 560, 1.2), (1330, 480, 1.6)); c.bg('river27'); c.tint = RIV; c.act('z27teen', [(T(38), 6), (at(38, 'angry') - .2, 5), (d, 6)], 1330, G - 30, 800, flip=True); c.text('10 YEARS\nOF HELP', 400, 230, 100, a, None, col=GRN); c.text('10 YEARS\nOF FEAR', 400, 520, 100, b, None, col=RED); c.text('BOTH TRUE', 440, 780, 90, d, None, col=YEL)
sfx(at(38, 'because'), 'pop', .8); sfx(at(38, 'and', 1), 'thud', .9); sfx(at(38, 'both'), 'low', .9)
@scene(39, 40, 'cut')
def r39(c, t): q = at(39, 'sorry') - .1; c.move(U(t, T(39), T(40)), (960, 560, 1.05), (720, 440, 1.6)); c.bg('river27'); c.tint = RIV; c.act('x27teen', [(T(39), 0), (at(39, 'he', 2) - .1, 7), (q, 6)], 700, G - 40, 800); c.spr('z27teen', 6, 1330, G - 30, 790, flip=True); say(c, 'SORRY.', 1430, 230, q, None, col=(40, 40, 46), size=130)
sfx(at(39, 'sorry'), 'reveal', .8)
@scene(40, 41, 'whip')
def v40(c, t):
    a, b = at(40, 'four') - .1, at(40, 'one') - .1; r_ = at(40, "he's") - .1
    if t < a: c.move(U(t, T(40), a), (960, 560, 1.05), (1240, 420, 1.45)); c.bg('river27'); c.tint = RIV; c.spr('z27teen', 7, 620, G - 30, 780); c.spr('x27teen', 6, 360, G - 40, 800); c.text('HEY!', 1400, 260, 120, at(40, 'shouting') - .1, None, col=RED, world=False)
    else: c.cyc = .5; c.pan = 700 * (t - a); c.cam(960, 600, 1.0); c.bg('sideschool', tint=(1.0, .85, .85)); c.tint = DUSK; b_ = 14; [c.spr('kids27', n, x, G - 10 - b_ * abs(math.sin(t * 12 + i)), h, rot=4 * math.sin(t * 12 + i)) for i, (n, x, h) in enumerate(((4, 120, 720), (3, 330, 740), (4, 560, 700), (3, 760, 760)))]; (c.spr('kids27', 0, 1420, G - 18 * abs(math.sin(t * 13)), 500, rot=5 * math.sin(t * 13)) if t > b else None); c.text('4 BIG', 480, 160, 100, a + .05, None, col=RED); c.text('1 SMALL', 1420, 260, 100, b, None, col=YEL)
sfx(at(40, 'hear'), 'crowd:1.5', .8); sfx(at(40, 'four'), 'thud', .8); every(at(40, 'four'), T(41), .25, 'step', .5); sfx(at(40, "he's"), 'riser', .6)
_go = at(41, 'and') - .1
@scene(41, 42, 'cut', walk=(.44, 1250))
def v41(c, t):
    a = at(41, 'max', 1) - .1
    if t < a: c.pan = 0; c.move(U(t, T(41), a), (1330, 420, 1.7), (1330, 420, 1.9)); c.bg('river27'); c.tint = RIV; c.spr('z27teen', 5, 1330, G - 30, 800, flip=True)
    elif t < _go: c.pan = 0; c.move(U(t, a, _go), (700, 420, 1.7), (700, 420, 1.9)); c.bg('river27'); c.tint = RIV; c.spr('x27teen', 6, 700, G - 40, 800)
    else: q = at(41, 'and', 1) - .1; c.cam(960, 600, 1.08); c.bg('sideschool', tint=(1.0, .88, .86)); c.tint = DUSK; c.walk('zx27run', 960, G, 700, sh_w=640); c.speed(.6, 44); c.text('SIDE BY SIDE', 960, 160, 110, at(41, 'side') - .1, q, col=YEL); c.text('YOU ARE FASTER', 960, 160, 120, q, None, col=GRN, anim='slam')
sfx(T(41), 'heart', 1.2); sfx(at(41, 'max', 1), 'heart', 1.2); sfx(_go, 'whoosh', 1.); rst(_go, T(42), .44, .7); sfx(at(41, 'faster'), 'slam', .9)
@scene(42, 43, 'cut')
def v42(c, t):
    a = at(42, 'they') - .1; w = at(42, 'walk') - .1; dx = 800 * U(t, w, w + 1.2); c.move(U(t, T(42), T(43)), (960, 600, 1.0), (960, 580, 1.15)); c.bg('shed27', tint=DUSK); c.tint = DUSK; c.spr('x27teen', 0, 230, G - 70, 800); c.spr('z27teen', 6, 470, G - 60, 780); c.spr('kids27', 1 if t < w + .4 else 2 if False else 1, 760, G, 480)
    [c.spr('kids27', (f1 if t < a else f2), x + dx, G - 10, h) for f1, f2, x, h in ((4, 6, 1180, 720), (3, 5, 1370, 740), (4, 6, 1590, 700), (3, 5, 1790, 760))]; c.text('WHITE.', 1400, 160, 120, at(42, 'white') - .1, w, col=WHT)
sfx(T(42), 'slam', .7); sfx(at(42, 'they'), 'low', 1.); every(at(42, 'walk'), T(43), .22, 'step', .6)
# ================= THE SEAT =================
@scene(43, 44, 'whip')
def w43(c, t): q = at(43, 'he') - .1; c.move(U(t, T(43), T(44)), (960, 600, 1.05), (860, 640, 1.35)); c.bg('bus27'); c.tint = BUS; c.spr('kids27', 1, lerp(520, 760, out3(U(t, T(43), T(43) + 1.4))), G, 480, **c.breathe()); (c.shadow(1330, G, 420), pic(c, 'props27', 6, 1330, G, 520)); pic(c, 'props27', 5, 1330, G - 170, 240); c.text('?', 1000, 300, 200, q + .2, None, col=YEL)
sfx(T(43) + .3, 'bell', .5); sfx(at(43, 'looks'), 'pop', .6)
@scene(44, 45, 'cut')
def w44(c, t):
    q = at(44, 'and') - .1; s = at(44, 'sit') - .1; c.move(U(t, T(44), T(45)), (960, 600, 1.1), (1040, 580, 1.35)); c.bg('bus27'); c.tint = BUS; c.shadow(1130, G, 420); pic(c, 'props27', 6, 1130, G, 540); u = U(t, at(44, 'moves') - .1, at(44, 'moves') + .4); pic(c, 'props27', 5, lerp(1130, 1520, u), lerp(G - 170, G, u) - 120 * math.sin(3.14 * u), 240); c.spr('x27teen', 0, 1720, G, 800) ; c.spr('z27teen', 7, 620, G, 780, flip=True) if t > q else None; (c.spr('kids27', 1, 860, G, 460) if t < s + .5 else c.spr('kids27', 2, 1130, G - 120, 470, shadow=False)); say(c, "SIT HERE. THIS ONE'S YOURS.", 1150, 110, s, None, size=68)
sfx(at(44, 'moves') + .1, 'whoosh', .8); sfx(at(44, 'sit') + .5, 'thud', .7); sfx(at(44, 'yours') - .3, 'reveal', .9)
@scene(45, 46, 'cut', walk=(.46, 1000, at(45, 'and') - .1, .5))
def w45(c, t):
    q = at(45, 'and') - .1
    if t < q: c.cam(960, 600, 1.02); c.bg('sidetrack'); c.tint = WARM; c.walk('zx27run', 760, G - 30, 720, sh_w=640); c.walk('k27run', 1430, G, 500, sh_w=250); c.text('3', 960, 170, 190, at(45, 'three') - .1, None, col=YEL, anim='slam')
    else: c.pan = 0; c.cam(960, 540, 1); c.bg('track27', blur=12, dark=.2); page(c, 'New page', ['', 'Rule 1:', 'ASK HIM', 'FIRST.'] if t > at(45, 'ask') - .1 else [''], q, big=150, rot=-2)
rst(T(45), at(45, 'and'), .46); sfx(at(45, 'three'), 'slam', .8); sfx(at(45, 'and'), 'paper', 1.); sfx(at(45, 'ask'), 'scribble', 1.2)
# ================= HONEST =================
@scene(46, 47, 'whip')
def y46(c, t):
    a, b = at(46, 'bullying') - .1, at(46, 'it', 1) - .1; c.move(U(t, T(46), T(47)), (960, 560, 1.1), (900, 520, 1.3)); c.bg('stairs27', blur=3); c.tint = WARM; c.act('z27teen', [(T(46), 6), (a, 5), (b, 6)], 740, G, 800); [c.text(s, 1390, 270, z, q, e, col=col) for s, z, q, e, col in (('HONEST\nPART', 140, at(46, 'honest') - .05, a, YEL), ('BULLYING IS\nNOT TRAINING', 100, a, b, RED), ('IT HURTS.\nFOR YEARS.', 116, b, None, WHT))]
sfx(at(46, 'honest'), 'pop', .9); sfx(at(46, 'bullying'), 'slam', .9); sfx(at(46, 'hurts'), 'low', .9)
@scene(47, 48, 'cut')
def y47(c, t):
    q = at(47, 'tell') - .1; c.move(U(t, T(47), T(48)), (960, 580, 1.08), (960, 560, 1.2)); c.bg('class26', blur=2); c.tint = WARM; c.spr('kids27', 1, 760, G, 520); (c.spr('t26teach', 3, 430, G, 780) if t > q else None); L_ = (('PARENT', at(47, 'parent')), ('TEACHER', at(47, 'teacher')), ('SOMEONE YOU TRUST', at(47, 'someone'))); c.text('TELL A', 1390, 190, 96, q, None, col=YEL); [c.text(s, 1390, 330 + i * 125, 78 if i > 1 else 100, w - .1, None, col=GRN) for i, (s, w) in enumerate(L_)]; c.text('THEN ANOTHER ONE', 1390, 740, 78, at(47, 'tell', 1) - .1, None, col=YEL)
words_sfx(47, ['parent', 'teacher', 'someone']); sfx(at(47, 'tell', 1), 'pop', .9)
@scene(48, 49, 'cut')
def y48(c, t): a, b = at(48, 'ask') - .1, at(48, 'then') - .1; c.move(U(t, T(48), T(49)), (960, 560, 1.1), (960, 540, 1.3)); c.bg('track27'); c.tint = WARM; c.spr('x27teen', 5, 720, G, 800); c.act('k27act', [(T(48), 2), (a + .5, 4), (b, 1)], 1210, G, 480); c.text('1. ASK', 1150, 170, 120, a, b, col=YEL); c.text('2. HELP', 1150, 170, 120, b, None, col=GRN)
words_sfx(48, ['ask', 'then'])
_li = [T(49)] + [at(49, w, n) - .1 for w, n in (('run', 0), ('climb', 0), ('take', 0), ('carry', 0), ("that's", 0))] + [T(50)]
@scene(49, 50, 'cut')
def y49(c, t):
    k = [i for i in range(6) if t >= _li[i]][-1]; q = _li[k]
    if k in (0, 1): c.cyc = .46; c.pan = 1000 * (t - T(49)); c.cam(960, 600, 1.08); c.bg('sidetrack'); c.tint = WARM; runt(c, 760, G, 680); c.text('1 MILE', 1430, 260, 130, _li[1], None, col=GRN) if k else c.text('THE LIST IS REAL', 960, 170, 110, at(49, 'list') - .2, None, col=YEL)
    elif k == 2: c.move(U(t, q, _li[3]), (960, 560, 1.15), (960, 500, 1.3)); c.bg('shed27'); c.tint = WARM; climbk(c, U(t, q, _li[3]), 900, h=460); c.text('CLIMB', 1430, 230, 140, q, None, col=GRN)
    elif k == 3: c.cam(960, 560, 1.05); s = (t - q) / .7; stairs(c, 2 * s, 860, 880, 150, 97); c.spr('z27sit', 4, 860, 885 - 26 * abs(math.sin(s * 2 * math.pi)), 560, shadow=False); c.text('STAIRS', 1430, 230, 140, q, None, col=GRN)
    elif k == 4: c.move(U(t, q, _li[5]), (900, 600, 1.15), (960, 580, 1.3)); c.bg('sidetrack'); c.tint = WARM; c.spr('z27teen', 1, 800 + 90 * U(t, q, _li[5]), G - 10 * abs(math.sin(t * 7)), 760); c.text('HEAVY BAG', 1430, 230, 104, q, None, col=GRN)
    else: b = at(49, 'nobody') - .1; c.move(U(t, q, T(50)), (960, 580, 1.1), (960, 560, 1.25)); c.bg('track27'); c.tint = WARM; c.spr('z27teen', 2, 960, G, 760, **c.breathe()); c.text('FULL PROGRAM', 960, 100, 110, q, b, col=YEL); c.text('NO FEAR NEEDED', 960, 100, 100, b, None, col=GRN)
[sfx(x, 'whoosh', .5) for x in _li[1:6]]; [sfx(x + .1, 'pop', .8) for x in _li[1:6]]
@scene(50, 51, 'cut', walk=(.46, 950))
def y50(c, t): c.cam(960, 600, 1.06); c.bg('sidetrack'); c.tint = WARM; c.walk('zx27run', 720, G, 720, sh_w=640); c.text('10 MIN A DAY', 1420, 230, 92, at(50, 'ten') - .1, None, col=YEL); c.text('WITH A FRIEND', 1420, 350, 84, at(50, 'friend') - .3, None, col=GRN)
rst(T(50), T(51), .46, .4); words_sfx(50, ['ten', 'friend'])
@scene(51, 52, 'cut')
def y51(c, t):
    q = at(51, "it's") - .1; c.move(U(t, T(51), T(52)), (960, 600, 1.1), (960, 700, 1.5)); c.bg('stairs27' if t < q else 'bus27', blur=2); c.tint = WARM
    if t < q: c.shadow(960, G, 420); pic(c, 'props27', 2, 960, G, 380); c.text('70 LB?', 960, 280, 140, at(51, 'seventy') - .1, None)
    else: c.shadow(960, G, 480); pic(c, 'props27', 6, 960, G, 600); c.glow(960, 640, 420, (255, 225, 150), .45)
sfx(at(51, 'seventy'), 'thud', .9); sfx(at(51, "it's"), 'reveal', 1.)
@scene(52, 53, 'whip')
def y52(c, t):
    a, b = at(52, 'say') - .1, at(52, 'and') - .1; e = at(52, 'this') - .1; c.move(U(t, T(52), DUR), (960, 600, 1.05), (960, 580, 1.14)); c.bg('bus27'); c.tint = BUS; c.shadow(780, G, 420); pic(c, 'props27', 6, 780, G, 540); c.spr('x27teen', 0, 430, G, 800); c.spr('z27teen', 7 if t > e else 6, 1060, G, 780, flip=False); c.spr('kids27', 2, 700, G - 125, 440, shadow=False); c.text('WHO MADE ROOM\nFOR YOU?', 1540, 200, 74, at(52, 'who') - .1, a, col=YEL); c.text('SAY THEIR NAME', 1540, 170, 68, a, None, col=YEL); c.text('SUBSCRIBE', 1550, 310, 84, at(52, 'subscribe') - .1, None, box=(225, 30, 40))
sfx(at(52, 'who'), 'pop', .9); sfx(at(52, 'say'), 'pop', .8); sfx(at(52, 'subscribe'), 'pop', 1.)
MUSIC = [(0, T(3), 128, 'am', 'build'), (T(3), T(5), 86, 'am', 'mystery'), (T(5), T(9), 112, 'maj', 'warm'), (T(9), T(14), 132, 'maj', 'up'), (T(14), T(16), 92, 'am', 'mystery'), (T(16), T(18), 134, 'maj', 'up'), (T(18), T(20), 90, 'am', 'mystery'), (T(20), T(25), 126, 'maj', 'up'), (T(25), T(28), 96, 'am', 'build'), (T(28), T(33), 82, 'am', 'mystery'), (T(33), T(37), 72, 'am', 'sad'),
         (T(37), T(40), 72, 'maj', 'love'), (T(40), T(42) + 1, 140, 'am', 'build'), (T(42) + 1, T(43), 100, 'maj', 'epic'), (T(43), T(46), 88, 'maj', 'love'), (T(46), T(49), 104, 'maj', 'warm'), (T(49), DUR - 2.4, 126, 'maj', 'up')]
if __name__ == '__main__': main()
