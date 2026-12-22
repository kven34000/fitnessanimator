# NeonFit 23 - What If Your Future Self Came Back Every Night to Train You?
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(y23act='mid', o23weak='mid', o23act='mid', y23squat='heel', y23sq2='heel', o23squat='heel', aw23='mid', y23bed='mid', y23lift='mid', o23hero='mid', girl23='mid', props23='mid', yo23run='mid')
K.REFH.update(y23act=855, o23weak=835, o23act=860, y23squat=856, y23sq2=867, o23squat=861, aw23=530, y23bed=560, y23lift=840, o23hero=823, girl23=740, props23=690, yo23run=803)
MN = (.62, .66, .98); MT = (.8, .82, 1.02)   # moonlit room / characters in it
SQ = (0, 1, 2, 3, 4, 5, 6, 7)
def room(c, glow=0., tint=MN, **k):
    """the bedroom with the closet; glow 0..1 = the time machine is on"""
    c.bg('bed23', tint=tint, **k)
def closet(c, op=0., x=1240, y=915, h=760, a=1.):
    f = sheet('props23').fr[0 if op > .02 else 1]; T3 = c.tint
    c.fr(f, x, y, h / f.h, alpha=a)
    if op > .02: z = op * (.75 + .25 * math.sin(c.t * 9)); c.glow(x - 40, y - h * .5, 560, (90, 170, 255), .75 * z); c.glow(x - 40, y - h * .5, 230, (210, 240, 255), .8 * z)
def sq(c, n, x, y, h, t0, d, **k): c.spr(n, cyc8(c.t, t0, d, SQ), x, y, h, **k)
# ---------- future strength ----------
NK = [(T(10), 2), (T(15), 2), (T(15) + .5, 40), (T(18), 40), (T(18) + .5, 60), (T(20), 60), (T(20) + .5, 90), (T(29), 90), (T(29) + .5, 120), (T(30), 120), (T(30) + .5, 150), (T(32), 150), (T(32) + .5, 200), (T(33), 200), (T(33) + .5, 300), (T(38), 300)]
HON = [(T(12), T(13)), (T(13) + .2, at(13, 'without') - .15), (T(18) + 1.9, at(18, 'he', 2) - .1), (T(31), T(32))]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    n = next(lerp(x, y, (t - a) / (b - a)) for (a, x), (b, y) in zip(NK, NK[1:]) if a <= t < b); p = clamp(.08 + n / 300 * .92); x, y = 1920 - 640, 36; box(c, x, y, 600, 150); label(c, f'NIGHT {int(n)}', x + 300, y + 44, 56, YEL); cv2.rectangle(c.cv, (x + 40, y + 88), (x + 560, y + 128), (90, 80, 78), -1); cv2.rectangle(c.cv, (x + 40, y + 88), (x + 40 + int(520 * p), y + 128), (90, 235, 100), -1); label(c, 'YOU AT 70', x + 300, y + 108, 34)
kit.OVER.append(hud)
def ztext(c, x, y): [c.text('Z', x + 110 * ((c.t * .5 + i / 3) % 1), y - 220 * ((c.t * .5 + i / 3) % 1), 100, alpha=math.sin(((c.t * .5 + i / 3) % 1) * 3.14), world=True) for i in range(3)]
def bed(c, i, x=520, y=1000, h=620, **k): c.act('y23bed', i if isinstance(i, list) else [(0, i)], x, y, h, sh_w=900, **k)
def heart(c, x, y, s, col=(140, 90, 255)):
    P = np.array([[x + s * 16 * math.sin(a) ** 3 / 16, y - s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16] for a in np.linspace(0, 6.283, 40)], np.int32); cv2.fillPoly(c.cv, [P], col, cv2.LINE_AA); cv2.polylines(c.cv, [P], True, (20, 14, 16), 5, cv2.LINE_AA)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    q = at(0, 'came') - .15; q2 = at(0, 'train') - .3; c.shake(q, 18, .5); c.move(U(t, 0, T(1)), (1000, 560, 1.05), (1160, 560, 1.4)); room(c); c.tint = MT; op = U(t, q - .3, q + .1); closet(c, op)
    if t > q + .1: k = out3(U(t, q + .1, q + .7)); c.act('o23act', [(q, 0), (q2, 7)], lerp(1240, 1000, k), lerp(900, G, k), 800 * lerp(.85, 1, k))
    c.text('MIDNIGHT', 460, 230, 130, at(0, 'midnight') - .1, None, col=YEL, anim='slam')
sfx(.1, 'clock', .7); sfx(at(0, 'came') - .5, 'magic', 1.); sfx(at(0, 'came') - .1, 'boom', .8); sfx(at(0, 'midnight'), 'gong', .7)
@scene(1, 2, 'cut')
def h1(c, t): q, q2 = at(1, 'he') - .1, at(1, 'and') - .1; c.move(U(t, T(1), T(2)), (960, 460, 1.4), (960, 400, 1.95)); room(c, blur=5); c.tint = MT; c.act('o23act', [(T(1), 5), (q, 7), (q2, 0)], 960, G, 860); c.text('70', 380, 330, 230, at(1, 'seventy') - .1, None, col=YEL, anim='slam'); c.text('YOUR EYES', 1540, 260, 90, at(1, 'your') - .1, q2); c.text('ANGRY', 1540, 260, 140, at(1, 'angry') - .1, None, col=RED, anim='slam')
sfx(at(1, 'seventy'), 'slam', .8); sfx(at(1, 'angry'), 'slam', .9)
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, 'again') - .1
    if t < q: c.move(U(t, T(2), q), (960, 580, 1.1), (960, 560, 1.25)); room(c); c.tint = MT; c.act('o23act', [(T(2), 0)], 1200, G, 800); c.act('y23act', [(T(2), 3)], 640, G, 760); c.text('WHY?', 640, 150, 120, at(2, 'why') - .1, None)
    else: c.cam(1000, 420, 2.0); room(c, blur=5); c.tint = MT; c.spr('o23weak', 3, 1050, G, 860); c.text('AGAIN.', 1400, 260, 190, q, None, col=YEL, anim='slam')
sfx(at(2, 'again') - .05, 'boom', .8)
@scene(3, 4, 'cut')
def h3(c, t): q = at(3, 'what') - .1; c.move(U(t, T(3), T(4)), (960, 580, 1.0), (960, 640, 1.5)); room(c); c.tint = MT; closet(c, .4); a = lerp(1, .15, U(t, T(3), T(4) - .3)); c.spr('o23act', 6, 800, G, 800, alpha=a); c.text('THE PRICE', 960, 190, 150, at(3, 'paid') - .1, None, col=RED)
sfx(T(3), 'low', 1.); sfx(at(3, 'paid'), 'reveal', .6)
# ================= NIGHT 1 =================
card(T(4), 'NIGHT 1', '25 YEARS OLD')
@scene(4, 5, 'whip')
def n4(c, t): q = at(4, 'slice') - .3; c.move(U(t, T(4), T(5)), (700, 620, 1.2), (620, 740, 1.75)); room(c); c.tint = MT; bed(c, [(T(4), 1), (q, 0)], 620); (ztext(c, 520, 560) if t < q else None); pic(c, 'props23', 2, 1560, 480, 280 * back(U(t, q, q + .3)), rot=8 * math.sin(t * 4), world=False) if t > q else None
@scene(5, 6, 'cut')
def n5(c, t):
    q = at(5, 'an') - .1; f = at(5, 'falls') + .05; op = U(t, at(5, 'glow') - .4, at(5, 'glow') + .2) if t > at(5, 'glow') - .4 else 0; c.shake(f + .15, 22, .5); c.move(U(t, T(5), T(6)), (1100, 560, 1.1), (1000, 620, 1.35)); room(c); c.tint = MT; closet(c, max(op, .03 if t > at(5, 'starts') else 0)); 
    if t > f - .1: k = U(t, f - .1, f + .2); c.spr('o23weak', 0, lerp(1200, 900, k), lerp(700, G, k * k), 800, rot=lerp(-40, 0, k)); c.dust(f + .2, 900, G, 20, 90, .8)
sfx(T(5) + .1, 'gong', .7); sfx(at(5, 'glow') - .3, 'magic', 1.); sfx(at(5, 'falls') + .2, 'boom', .8); sfx(at(5, 'coats'), 'clank', .5)
@scene(6, 7, 'cut')
def n6(c, t):
    q, q2 = at(6, 'he', 1) - .1, at(6, 'oh') - .1; c.bg('bed23')
    if t < q2: c.move(U(t, T(6), q2), (760, 600, 1.05), (720, 620, 1.25)); room(c); c.tint = MT; closet(c, .3); bed(c, 2, 400, 1000, 600); c.act('o23weak', [(T(6), 1), (q, 2)], 980, G, 800); (pic(c, 'props23', 2, 700, 560, 130, rot=10) if t > q else None)
    else: c.move(U(t, q2, T(7)), (980, 460, 1.7), (980, 420, 2.0)); room(c, blur=5); c.tint = MT; c.spr('o23weak', 2, 980, G, 820, **c.breathe(.01, 4)); say(c, "OH NO. IT'S WORSE\nTHAN I REMEMBER.", 1440, 230, q2 + .1, None, col=(110, 80, 60))
sfx(at(6, 'pizza'), 'pop', .7)
@scene(7, 8, 'cut')
def n7(c, t):
    b, d = at(7, 'he', 1) - .1, at(7, 'he', 2) - .1; c.move(U(t, T(7), T(8)), (960, 460, 1.3), (1000, 430, 1.6)); room(c, blur=4); c.tint = MT; c.act('o23weak', [(T(7), 1), (b, 5), (d, 3)], 1180, G, 840); c.act('y23act', [(T(7), 7), (b, 3), (d, 1)], 560, G if t < d else G - 40, 780)
    c.text('SAME SCAR', 960, 130, 100, at(7, 'scar') - .1, b, col=YEL); c.text('PIN: ****', 960, 130, 110, b, d, col=GRN); c.text('THE HAMSTER?!', 960, 130, 120, at(7, 'hamster') - .15, None, col=RED, anim='slam')
sfx(at(7, 'scar'), 'pop', .8); sfx(at(7, 'bank'), 'coin', .8); sfx(at(7, 'hamster'), 'slam', .8)
@scene(8, 9, 'cut')
def n8(c, t): q = at(8, 'do') - .1; c.move(U(t, T(8), T(9)), (960, 560, 1.15), (900, 440, 1.7)); room(c, blur=3); c.tint = MT; c.act('y23act', [(T(8), 3), (at(8, 'you') - .1, 7), (q, 2)], 900, G, 800); say(c, 'DO WE STILL\nHAVE HAIR?', 1430, 270, q, None)
sfx(at(8, 'do'), 'pop', .9)
@scene(9, 10, 'cut')
def n9(c, t): q, q2 = at(9, 'get') - .1, at(9, 'squat') - .1; c.shake(q2, 14, .3); c.move(U(t, T(9), T(10)), (960, 480, 1.4), (960, 430, 1.7)); room(c, blur=4); c.tint = MT; c.act('o23weak', [(T(9), 4), (q, 3)], 960, G, 840); c.text('GET UP.', 1450, 260, 120, q, q2); c.text('SQUAT.', 1450, 270, 170, q2, None, col=YEL, anim='slam')
sfx(at(9, 'squat'), 'slam', 1.)
# ================= NIGHTS 2-20 =================
card(T(10), 'NIGHT 2', 'WARM-UP', 1.5)
@scene(10, 11, 'whip')
def m10(c, t):
    a, b = at(10, 'ten', 1) - .1, at(10, 'stand') - .1; b2 = at(10, 'brush') - .1; c.move(U(t, T(10), T(11)), (960, 600, 1.1), (960, 580, 1.25)); room(c); c.tint = MT; closet(c, .25); c.spr('o23weak', 5 if int(t * 1.6) % 2 else 2, 1330, G, 740)
    if t < a: pic(c, 'props23', 6, 560, G, 430); sq(c, 'y23sq2', 610, G, 740, T(10), 1.1); c.text('10 TO A CHAIR', 620, 170, 90, at(10, 'ten') - .1, None, col=GRN)
    elif t < b: k = rep(t, a, 1.); cv2.rectangle(c.cv, tuple(map(int, c.P(905, 0))), tuple(map(int, c.P(960, G))), (130, 118, 120), -1); c.spr('y23sq2', 5, 520 + 40 * k, G, 740, rot=8 + 5 * k); c.text('10 ON THE WALL', 620, 170, 90, a, None, col=GRN)
    else: c.spr('y23act', 4, 620 + 8 * math.sin(t * 7), G, 780, rot=3 * math.sin(t * 6)); c.text('1 LEG' if t < b2 else '1 LEG + TEETH', 620, 170, 100, b, None, col=GRN)
every(T(10) + .5, at(10, 'ten', 1), 1.1, 'step', .5); words_sfx(10, ['stand', 'brush'])
@scene(11, 12, 'cut')
def m11(c, t):
    q = at(11, 'lasers') - .1; q2 = at(11, 'this') - .1; c.move(U(t, T(11), T(12)), (960, 560, 1.15), (900, 500, 1.4)); room(c, blur=2); c.tint = MT; c.act('y23act', [(T(11), 3), (at(11, 'you') - .1, 2), (q2, 5)], 860, G, 800); c.text("THAT'S ALL?", 1420, 260, 100, T(11) + .1, q)
    if q < t < q2: [cv2.line(c.cv, (0, int(200 + 170 * i + 60 * math.sin(t * 9 + i))), (W, int(900 - 170 * i + 60 * math.cos(t * 8 + i))), ((60, 60, 255), (90, 255, 110), (255, 120, 220), (60, 230, 255))[i], 9, cv2.LINE_AA) for i in range(4)]; c.text('LASERS!', 1400, 280, 170, q, q2, col=GRN, anim='slam')
    c.text('GRANDMA MODE', 1400, 270, 90, at(11, 'grandma') - .1, None, col=YEL)
sfx(at(11, 'lasers'), 'alarm', .5); sfx(at(11, 'grandma'), 'pop', .8)
@scene(12, 13, 'cut')
def m12(c, t): q = at(12, 'i') - .1; q2 = at(12, 'so') - .1; c.move(U(t, T(12), T(13)), (960, 480, 1.35), (960, 430, 1.75)); room(c, blur=4); c.tint = MT; c.act('o23weak', [(T(12), 2), (q, 5), (q2, 3)], 800, G, 840); c.text('TONIGHT: YOU', 1440, 300, 84, T(12) + .2, q2); c.text('TOMORROW: ME', 1440, 430, 84, q, q2, col=YEL); c.text('PROPERLY!', 1420, 380, 130, q2, None, col=RED, anim='slam')
words_sfx(12, ['everything', 'i']); sfx(at(12, 'so'), 'slam', .7)
@scene(13, 14, 'cut')
def m13(c, t):
    q = at(13, 'and', 1) - .1; q2 = at(13, 'without') - .15; c.move(U(t, T(13), T(14)), (1060, 580, 1.1), (1060, 560, 1.3)); room(c); c.tint = MT
    if t < q: closet(c, .6); u = U(t, T(13) + .5, q); c.spr('o23weak', 6, lerp(900, 1200, u), lerp(G, 930, u), lerp(800, 700, u)); c.spr('y23act', 7, 470, G, 760)
    else: closet(c, .8); c.act('o23weak', [(q, 1)], 1000, G, 800) if t < q2 else c.act('o23act', [(q2, 0)], 1000, G, 800); c.spr('y23act', 3, 470, G, 760); c.text('NO CANE!', 1480, 200, 130, q2, None, col=GRN, anim='slam'); c.flash(q2, .25)
sfx(at(13, 'closet') - .2, 'magic', .7); sfx(at(13, 'without'), 'reveal', 1.)
@scene(14, 15, 'cut')
def m14(c, t):
    q = at(14, 'lands') - .1; split(c, lambda c: (c.cam(960, 590, 1.15), room(c), setattr(c, 'tint', MT), sq(c, 'y23sq2', 480, G, 780, T(14), .9)), lambda c: (c.cam(960, 590, 1.15), c.bg('lakeday23', blur=3), c.act('o23act', [(T(14), 2 if t > q else 0)], 1420, G, 800), c.glow(1420, 600, 480, (90, 255, 130), .5 * U(t, q, q + .2) * (.7 + .3 * math.sin(t * 8))) if t > q else None))
    c.text('25', 420, 200, 200, T(14) + .1, None, col=YEL); c.text('70', 1500, 200, 200, q, None, col=GRN)
    if t > q - .2: k = ease(U(t, q - .2, q + .3)); cv2.arrowedLine(c.cv, (640, 330), (int(lerp(660, 1260, k)), 330), (40, 214, 255), 20, cv2.LINE_AA, 0, .12)
every(T(14) + .45, T(15), .9, 'step', .5); sfx(at(14, 'lands') - .1, 'whoosh', .8); sfx(at(14, 'seventy'), 'reveal', .8)
# ================= NIGHT 40 =================
card(T(15), 'NIGHT 40', 'REAL SQUATS', 1.7)
@scene(15, 16, 'whip')
def p15(c, t):
    q = at(15, 'he') - .1; q2 = at(15, 'slipper') - .35; c.shake(q2 + .1, 10, .2); c.move(U(t, T(15), T(16)), (900, 600, 1.1), (900, 580, 1.35)); room(c); c.tint = MT; closet(c, .25); sq(c, 'y23squat', 640, G, 790, T(15), 1.05); c.spr('o23act', 7, 1230, G, 800) if t < q2 - .4 else c.spr('o23weak', 7, 1190 - (120 if 0 < t - q2 < .2 else 0), G, 810)
    n = 1 + int((t - T(15)) / 1.05); c.text(str(n), 1230, 190, 170, q, q2, col=YEL); c.text('BACK STRAIGHT!', 900, 800, 100, q2, None, col=RED, anim='slam')
every(T(15) + .5, T(16), 1.05, 'march', .7); sfx(at(15, 'slipper') - .25, 'knock', 1.3)
@scene(16, 17, 'cut')
def p16(c, t):
    a, b, d = at(16, 'louder') - .1, at(16, 'smaller') - .1, at(16, 'squat') - .1; c.move(U(t, T(16), T(17)), (960, 520, 1.25), (960, 480, 1.45)); room(c, blur=3); c.tint = MT; c.act('y23act', [(T(16), 2)], 500, G, 780); c.act('o23act', [(T(16), 0), (a, 7), (b, 5), (d, 0)], 1040, G, 840); [c.text(s, 1540, 240, z, q, e, col=col) for s, z, q, e, col in (('LOUDER\nMUSIC', 100, a, b, WHT), ('SMALLER\nFLATS', 100, b, d, WHT), ('SQUAT.', 150, d, None, YEL))]
words_sfx(16, ['louder', 'smaller']); sfx(at(16, 'squat'), 'slam', .9)
@scene(17, 18, 'cut')
def p17(c, t):
    a, b, d = at(17, 'he') - .1, at(17, 'then') - .1, at(17, 'squat') - .1; c.move(U(t, T(17), T(18)), (960, 500, 1.3), (1000, 430, 1.7)); room(c, blur=4); c.tint = MT; c.act('o23act', [(T(17), 0), (a, 5), (b, 0)], 1000, G, 840); c.text('WHO DO\nI MARRY?', 420, 290, 110, at(17, 'marry') - .3, a); (c.glow(1000, 330, 330, (255, 170, 190), .45), [heart(c, 620 + 170 * i + (0 if i < 2 else 170), 330 + 40 * math.sin(t * 4 + i), 46 + 8 * math.sin(t * 7 + i)) for i in range(4)]) if a < t < b else None; c.text('...', 1440, 300, 190, b, d); c.text('SQUAT.', 1540, 280, 140, d, None, col=YEL, anim='slam')
sfx(at(17, 'he'), 'reveal', .7); sfx(at(17, 'squat'), 'slam', .9)
# ================= NIGHT 60 =================
card(T(18), 'NIGHT 60', 'STRAIGHT BACK', 1.7)
@scene(18, 19, 'whip')
def p18(c, t):
    a, b, d, e = at(18, "he's", 1) - .1, at(18, 'he', 2) - .1, at(18, 'looks') - .1, at(18, 'starts') - .1; room(c)
    if t < b: c.move(U(t, T(18), b), (1060, 560, 1.1), (1040, 540, 1.25)); room(c); c.tint = MT; closet(c, .7); k = back(U(t, a, a + .4)) if t > a else 0; c.spr('o23act', 0, 1000, G, lerp(740, 860, k)); c.text('TALLER!', 470, 260, 130, a, None, col=GRN)
    else: c.move(U(t, b, T(19)), (960, 520, 1.3), (960, 420, 1.8)); room(c, blur=4); c.tint = MT; c.act('o23act', [(b, 1), (d, 2), (e, 4)], 960, G, 860); (pic(c, 'props23', 3, 1500, 760, 380 * back(U(t, b, b + .3)), world=False) if t < e else None); c.text('*POP!*', 1500, 270, 100, at(18, 'pickles') - .1, d, col=YEL)
sfx(at(18, "he's", 1), 'reveal', .8); sfx(at(18, 'pickles'), 'pop', 1.4); sfx(at(18, 'cry'), 'low', .5)
@scene(19, 20, 'cut')
def p19(c, t): c.move(U(t, T(19), T(20)), (960, 580, 1.1), (960, 540, 1.25)); room(c); c.tint = MT; c.act('o23act', [(T(19), 5)], 1180, G, 840, amp=.02, sp=11); c.act('y23act', [(T(19), 3)], 620, G, 780); pic(c, 'props23', 3, 900, G, 250, rot=6 * math.sin(t * 9)); c.text('PICKLES!!!', 960, 170, 130, at(19, 'pickles') - .2, None, col=GRN)
sfx(at(19, 'happy'), 'reveal', .7)
# ================= NIGHT 90 =================
BL = (.42, .46, .78); BT = (.62, .66, .92)
card(T(20), 'NIGHT 90', 'BAD DAY', 1.7)
@scene(20, 21, 'whip')
def q20(c, t): q = at(20, 'you', 2) - .1; c.move(U(t, T(20), T(21)), (960, 560, 1.15), (900, 480, 1.5)); room(c, tint=BL); c.tint = BT; c.act('y23act', [(T(20), 6), (q, 5)], 860, G, 800); c.text('NO.', 1420, 300, 240, at(20, 'no') - .1, None, col=RED, anim='slam')
sfx(at(20, 'no'), 'thud', 1.2)
@scene(21, 22, 'cut')
def q21(c, t): q = at(21, "it's") - .1; c.move(U(t, T(21), T(22)), (700, 660, 1.25), (680, 740, 1.6)); room(c, tint=BL); c.tint = BT; bed(c, [(T(21), 3), (q, 4)], 640); say(c, "IT'S MY BODY. I'LL TRAIN\nWHEN I'M 40.", 1300, 200, q, None)
@scene(22, 24, 'cut')
def q22(c, t): c.move(U(t, T(22), T(24)), (960, 600, 1.15), (1020, 520, 1.75)); room(c, tint=BL, blur=2); c.tint = BT; c.spr('o23act', 3, 1040, G, 800, **c.breathe(.006, 2)); c.text("THAT'S WHAT\nI SAID.", 420, 280, 110, T(23) + .05, None, col=YEL)
sfx(T(23), 'low', 1.1)
@scene(24, 25, 'cut')
def q24(c, t): c.move(U(t, T(24), T(25)), (1040, 500, 1.6), (1050, 440, 2.1)); room(c, tint=BL, blur=4); c.tint = BT; c.spr('o23act', 3, 1040, G, 800, **c.breathe(.006, 2)); c.text('A TUESDAY', 480, 260, 120, at(24, 'tuesday') - .1, None)
OLD = (.86, .78, .66)
def lake(c, **k): c.bg('lakeday23', **k)
@scene(25, 26, 'whip')
def q25(c, t):
    a, b, d, e = at(25, 'his') - .1, at(25, 'fell') - .1, at(25, 'it') - .1, at(25, 'ten') - .1; lake(c, tint=OLD)
    if t < a: c.move(U(t, T(25), a), (900, 600, 1.0), (640, 620, 1.35)); lake(c, tint=OLD); c.tint = OLD; c.spr('o23hero', 0, 560, G - 30, 640); c.text('68', 1330, 250, 210, at(25, 'sixty') - .1, None, col=YEL)
    elif t < d: c.move(U(t, a, d), (1300, 620, 1.3), (1450, 640, 1.6)); lake(c, tint=OLD); c.tint = OLD; X = lerp(1100, 1500, U(t, a, b)); k = U(t, b, b + .5); c.act('girl23', [(a, 0), (a + .15, 1), (a + .3, 0), (a + .45, 1), (a + .6, 0), (b - .1, 3), (b + .1, 4)], X + 70 * k, lerp(760, 880, k * k), 230, shadow=t < b, alpha=1 if k < 1 else 0); splash(c, b + .45, 1590, 830)
    else: c.move(U(t, d, T(26)), (960, 600, 1.05), (960, 600, 1.15)); lake(c, tint=OLD); c.tint = OLD; c.spr('o23hero', 1, 560, G - 30, 640); c.text('4 FEET DEEP', 1300, 230, 110, at(25, 'four') - .1, None); c.text('10 STEPS AWAY', 1300, 370, 110, e, None, col=YEL)
def splash(c, t0, x, y, n=26, R=230):
    k = (c.t - t0) / .8
    if not 0 <= k < 1: return
    r = random.Random(7)
    for i in range(n): an = r.uniform(-2.7, -.45); v = R * r.uniform(.5, 1.2); X, Y = c.P(x + math.cos(an) * v * k * 1.5, y + math.sin(an) * v * k * 2.2 + 420 * k * k); cv2.circle(c.cv, (int(X), int(Y)), int(r.uniform(6, 17) * c.z * (1 - .5 * k)), (255, 235, 190), -1, cv2.LINE_AA)
sfx(at(25, 'fell') + .4, 'splash', 1.); sfx(at(25, 'ten'), 'low', .8)
@scene(26, 27, 'cut')
def q26(c, t): c.tremble(3); c.move(U(t, T(26), T(27)), (560, 640, 1.6), (560, 600, 2.0)); lake(c, tint=(.7, .6, .58), blur=2); c.tint = (.8, .7, .68); c.spr('o23hero', 1, 560 + 4 * math.sin(t * 40), G - 30, 660); c.text("CAN'T\nGET UP", 1590, 260, 116, at(26, "couldn't") - .1, None, col=RED, anim='slam')
sfx(at(26, "couldn't"), 'heart', 1.); sfx(at(26, "couldn't") + .7, 'heart', 1.)
@scene(27, 28, 'cut')
def q27(c, t):
    q = at(27, 'but') - .1; c.bg('bed23')
    if t < q: c.move(U(t, T(27), q), (1040, 480, 1.6), (1050, 440, 1.8)); room(c, tint=BL, blur=4); c.tint = BT; c.spr('o23act', 3, 1040, G, 800, **c.breathe(.006, 2)); c.text("SHE'S FINE", 470, 260, 110, at(27, "she's") - .1, None, col=GRN)
    else: c.move(U(t, q, T(28)), (960, 600, 1.4), (960, 520, 2.3)); lake(c, tint=OLD, blur=6); c.tint = OLD; c.spr('girl23', 5, 960, G, 700); c.text('LOOKING\nAT ME', 400, 280, 120, at(27, 'looking') - .1, None)
sfx(at(27, 'but'), 'low', 1.1)
@scene(28, 29, 'cut')
def q28(c, t): q, q2 = at(28, 'how') - .1, at(28, 'all') - .1; c.shake(q2, 20, .5); c.move(U(t, T(28), T(29)), (960, 560, 1.15), (960, 480, 1.4)); room(c); c.tint = MT; c.act('y23act', [(T(28), 7)], 600, G, 800); (c.spr('o23act', 3, 1290, G, 720) if t < q2 else c.spr('o23act', 0, 1290, G, 840)); say(c, 'HOW MANY?', 960, 140, q, q2, size=80); c.text('ALL\nOF THEM.', 960, 280, 130, q2, None, col=YEL, anim='slam')
sfx(at(28, 'standing') - .2, 'whoosh', .8); sfx(at(28, 'all'), 'boom', 1.1)
# ================= TRAINING =================
card(T(29), 'NIGHT 120', 'HEAVY STUFF', 1.5)
@scene(29, 30, 'whip')
def r29(c, t):
    a, b, d = at(29, 'deadlifts') - .1, at(29, 'carries') - .1, at(29, 'getting') - .1; c.move(U(t, T(29), T(30)), (900, 600, 1.1), (900, 590, 1.25)); room(c); c.tint = MT; c.spr('o23act', 0 if int(t) % 2 else 7, 1420, G, 780)
    if t < b: u = rep(t, a, 1.5); c.spr('y23lift', 0 if u < .33 else 1 if u < .7 else 2, 720, G, 780); c.text('DEADLIFTS', 1050, 230, 100, a, None, col=GRN)
    elif t < d: c.spr('y23lift', 3, lerp(520, 900, U(t, b, d)), G - 12 * abs(math.sin(t * 8)), 780, rot=2 * math.sin(t * 8)); c.text('CARRIES', 1080, 230, 100, b, None, col=GRN)
    else: u = (t - d) % 1.7; c.act('y23lift', [(0, 7)], 720, G, 780) if u < .5 else c.spr('y23lift', 4, 720, G, 780) if u < .95 else c.spr('y23act', 7, 720, G, 790); c.text('NO HANDS', 1070, 230, 100, d, None, col=GRN)
sfx(at(29, 'deadlifts') + .7, 'clank', 1.); steps(at(29, 'carries'), at(29, 'getting'), .4, .7); sfx(at(29, 'getting'), 'pop', .8)
card(T(30), 'NIGHT 150', 'TWO OF YOU', 1.5)
@scene(30, 31, 'whip')
def r30(c, t):
    a, b, d = at(30, 'you') - .1, at(30, 'you', 1) - .1, at(30, 'you', 2) - .1
    if t < d: c.move(U(t, T(30), d), (960, 580, 1.05), (960, 580, 1.2)); c.bg('lakenight23'); c.tint = MT; k = clamp((t - a) / max(.3, b + .1 - a)); c.spr('y23lift', 5 if a < t < b + .1 else 6 if t < b + .7 else 6, 960, G - 330 * math.sin(k * math.pi) if a < t < b + .1 else G, 800); c.text('JUMP!', 460, 260, 160, a, b, col=YEL); c.text('LAND!', 1450, 260, 160, b, None, col=GRN); c.dust(b + .1, 960, G, 18, 80, .7) if t > b else None
    else: c.cyc = .56; c.pan = 950 * (t - d) - 900; c.cam(960, 600, 1.05); c.bg('sidelakenight'); c.tint = MT; c.walk('yo23run', 960, G, 800); c.text('TO THE LAKE AND BACK', 960, 150, 96, at(30, 'lake') - .1, None, col=YEL)
sfx(at(30, 'jump') - .1, 'whoosh', .8); sfx(at(30, 'land'), 'thud', 1.2); steps(at(30, 'you', 2), T(32), .28, .6)
@scene(31, 32, 'cut', walk=(.56, 1000))
def r31(c, t): c.move(U(t, T(31), T(32)), (1000, 560, 1.3), (1040, 440, 1.7)); c.bg('sidelakenight'); c.tint = MT; c.walk('yo23run', 960, G, 820); c.text("HE'S RUNNING!", 470, 300, 100, at(31, 'running', 1) - .1, None, col=GRN)
sfx(at(31, 'laughing'), 'reveal', .8)
card(T(32), 'NIGHT 200', 'YOU vs YOU', 1.5)
@scene(32, 33, 'whip')
def r32(c, t):
    a, b = at(32, 'lose') - .15, at(32, "you've") - .1; c.shake(a, 22, .4); c.move(U(t, T(32), T(33)), (960, 640, 1.15), (960, 620, 1.35)); room(c); c.tint = MT; j = 3 * math.sin(t * 50) if t < a else 0; c.act('aw23', [(T(32), 0), (T(32) + 1.6, 1), (at(32, 'you') + .2, 3), (a, 5), (a + .5, 7), (b + .3, 8)], 960 + j, G, 640, sh_w=900); c.text('LOST', 960, 170, 180, a, b, col=RED, anim='slam'); c.text('PROUD', 960, 170, 180, at(32, 'proud') - .1, None, col=GRN, anim='slam')
sfx(at(32, 'lose') - .1, 'thud', 1.3); sfx(at(32, 'proud'), 'reveal', .9)
# ================= LAST NIGHT =================
card(T(33), 'NIGHT 300', 'HE IS LATE', 1.7)
def ghost(c, i, x, a, h=840, n='o23act'): c.spr(n, i, x, G, h, alpha=a, tint=(.8, .92, 1.15)); c.glow(x, 580, 420, (120, 190, 255), .22)
@scene(33, 34, 'whip')
def l33(c, t): q = at(33, 'and') - .1; c.move(U(t, T(33), T(34)), (1060, 580, 1.05), (1130, 540, 1.45)); room(c); c.tint = MT; closet(c, .5); ghost(c, 6, 1190, .55 if t > q else .7)
sfx(at(33, 'you'), 'magic', .5)
@scene(34, 35, 'cut')
def l34(c, t): q, q2 = at(34, 'when') - .1, at(34, "there's") - .1; c.move(U(t, T(34), T(35)), (1000, 480, 1.35), (1000, 420, 1.75)); room(c, blur=3); c.tint = MT; ghost(c, 7 if t < q else 5 if t < q2 else 6, 1000, lerp(.6, .45, U(t, T(34), T(35))), 860); c.text('ONE WAY', 420, 280, 140, at(34, 'one') - .1, q2, col=YEL); c.text('NOBODY LEFT\nTO COME BACK', 430, 290, 96, at(34, 'nobody') - .1, None, col=RED)
sfx(at(34, 'one'), 'pop', .7); sfx(at(34, 'nobody'), 'low', 1.)
@scene(35, 36, 'cut')
def l35(c, t): c.move(U(t, T(35), T(36)), (960, 580, 1.1), (960, 560, 1.25)); room(c); c.tint = MT; c.spr('y23act', 7, 560, G, 790); ghost(c, 6, 1250, lerp(.45, .3, U(t, T(35), T(36)))); c.text('THE PRICE:\nHIM', 900, 280, 110, at(35, 'price') - .1, None, col=RED)
sfx(at(35, 'price'), 'low', 1.2)
@scene(36, 37, 'cut')
def l36(c, t): q = at(36, 'again') - .1; c.move(U(t, T(36), T(37)), (700, 540, 1.3), (620, 440, 1.8)); room(c, blur=3); c.tint = MT; c.act('y23act', [(T(36), 5), (q, 3)], 620, G, 800); say(c, 'AGAIN?', 1470, 260, q, None, size=120)
sfx(at(36, 'again'), 'pop', .9)
_sv = at(37, 'on') - .1
@scene(37, 38, 'cut')
def l37(c, t):
    c.move(U(t, T(37), T(38)), (960, 600, 1.1), (900, 580, 1.4)); room(c); c.tint = MT; d = (_sv - T(37)) / 6; n = min(7, 1 + int((t - T(37)) / d)); a = lerp(.4, .22, U(t, T(37), _sv - .3)) * (1 - U(t, _sv - .5, _sv + .1)); sq(c, 'y23sq2', 500, G, 790, T(37), d if t < _sv else 1.3)
    if a > .01: c.spr('o23squat', cyc8(t, T(37), d, SQ), 1050, G, 830, alpha=a, tint=(.8, .92, 1.15)); c.glow(1180, 600, 420, (120, 190, 255), .5 * a)
    c.text(str(n), 960, 200, 230, None, None, col=YEL if n < 7 else WHT)
    if t > _sv: pic(c, 'props23', 4, 1160, lerp(300, G, U(t, _sv, _sv + .7) ** 2), 130, rot=lerp(-40, 0, U(t, _sv, _sv + .7)))
for _j in range(6): sfx(T(37) + (_j + .5) * (_sv - T(37)) / 6, 'march', .7)
sfx(_sv - .4, 'magic', .7); sfx(_sv + .7, 'step', .6)
@scene(38, 39, 'cut')
def l38(c, t):
    q = at(38, 'and') - .1; q2 = at(38, 'you') - .1; c.move(U(t, T(38), T(39)), (1000, 780, 1.6), (960, 640, 1.9) if t > q else (1000, 800, 2.0)); room(c, blur=3); c.tint = MT
    if t < q: c.shadow(1000, 900, 380); pic(c, 'props23', 4, 1000, 900, 220)
    else: c.cam(960, 560, lerp(1.0, 1.15, U(t, q, T(39)))); room(c, blur=16, dark=.3); c.glow(960, 560, 640, (255, 220, 150), .35); pic(c, 'props23', 5, 960, 900, 660 * back(U(t, q, q + .35)), rot=-4 + 2 * math.sin(t * 1.6)); c.text('WHO IS SHE?', 960, 140, 100, q2, None, col=YEL)
sfx(at(38, 'and'), 'paper', 1.); sfx(at(38, 'photo'), 'reveal', .7)
# ================= 45 YEARS LATER =================
card(T(39), '45 YEARS LATER', 'A TUESDAY', 2.4)
@scene(39, 40, 'whip')
def z39(c, t): q = at(39, 'and') - .1; c.move(U(t, T(39), T(40)), (960, 580, 1.0), (640, 620, 1.55)); lake(c); c.tint = WARM; c.spr('o23hero', 0, 560, G - 30, 640, **c.breathe(.006, 2)); c.text('KNEES: GREAT', 1330, 250, 110, at(39, 'great') - .3, None, col=GRN); (c.glow(690, 740, 90, (90, 255, 130), .7 + .2 * math.sin(t * 7)) if t > at(39, 'knees') - .1 else None)
_sl = at(40, 'and') + .15
@scene(40, 41, 'cut')
def z40(c, t):
    q = at(40, 'she') - .1; c.move(U(t, T(40), T(41)), (1350, 640, 1.25), (1500, 660, 1.75)); lake(c); c.tint = WARM; X = lerp(1000, 1500, U(t, T(40), q)); k = U(t, _sl + .15, _sl + .7)
    c.act('girl23', loop(T(40), q - .05, [0, 1], .16) + [(q, 2), (_sl, 3), (_sl + .2, 4)], X + 80 * k, lerp(770, 890, k * k), 250, shadow=t < _sl, alpha=1 if k < 1 else 0); splash(c, _sl + .65, 1590, 830); c.text('HI GRANDPA!', 1500, 440, 66, q, _sl, world=True)
steps(T(40), at(40, 'she'), .16, .5); sfx(at(40, 'wave'), 'pop', .8); sfx(_sl, 'alarm', .3); sfx(_sl + .62, 'splash', 1.2)
@scene(41, 42, 'whip')
def z41(c, t):
    a, b = at(41, 'you', 1) - .2, at(41, 'and') - .1; lake(c)
    if t < a:
        k = U(t, T(41) + .1, a); c.move(k, (700, 620, 1.3), (1300, 600, 1.15)); lake(c, blur=2); c.tint = WARM; c.speed(.3, 26)
        c.spr('o23hero', 1, 560, G - 30, 640) if t < T(41) + .15 else c.spr('o23hero', 2 if int(t * 9) % 2 else 2, lerp(620, 1330, U(t, T(41) + .15, a - .35)), G - 60 - 26 * abs(math.sin(t * 16)), 660) if t < a - .35 else c.spr('o23hero', 3, lerp(1330, 1620, U(t, a - .35, a)), lerp(900, 820, U(t, a - .35, a)), 640, shadow=False)
    elif t < b: c.move(U(t, a, b), (960, 560, 1.1), (960, 560, 1.4)); cv2.rectangle(c.cv, (0, 0), (W, H), (150, 96, 34), -1); c.glow(960, 100, 1100, (120, 220, 255), .5); r = random.Random(3); [cv2.circle(c.cv, (int(r.uniform(0, W)), int((r.uniform(0, H) - (t - a) * r.uniform(200, 500)) % H)), int(r.uniform(5, 26)), (255, 235, 190), 3, cv2.LINE_AA) for _ in range(60)]; c.tint = (.6, .85, 1.1); c.spr('o23hero', 3, 860, 830, 800, shadow=False, rot=14)
    else: c.move(U(t, b, T(42)), (960, 560, 1.25), (960, 470, 1.6)); lake(c, blur=3); c.tint = WARM; c.spr('o23hero', 4, 960, G + 30, 860, shadow=False, **c.breathe(.006, 3)); splash(c, b, 960, 900, 40, 420)
sfx(T(41) + .1, 'whoosh', 1.); steps(T(41) + .15, at(41, 'you', 1) - .5, .13, .9); sfx(at(41, 'you', 1) - .2, 'splash', 1.3); sfx(at(41, 'and') - .1, 'splash', 1.)
@scene(42, 43, 'cut')
def z42(c, t): a, b, d = T(42) + .1, at(42, 'ten') - .1, at(42, 'three') - .1; c.move(U(t, T(42), T(43)), (960, 560, 1.15), (960, 520, 1.35)); lake(c, blur=5, dark=.12); c.tint = WARM; c.spr('o23hero', 5, 960, G, 720); c.text('4 FEET', 380, 260, 100, a, None); c.text('10 STEPS', 380, 390, 100, b, None); c.text('3 SECONDS', 1500, 300, 130, d, None, col=GRN, anim='slam')
words_sfx(42, ['four', 'ten']); sfx(at(42, 'three'), 'boom', .9)
@scene(43, 44, 'cut')
def z43(c, t): q = at(43, 'grandpa') - .1; c.move(U(t, T(43), T(44)), (960, 640, 1.3), (960, 560, 1.75)); lake(c, blur=4); c.tint = WARM; c.act('girl23', [(T(43), 5), (at(43, 'and', 1) - .1, 6)], 960, G, 640); say(c, 'HOW DID YOU GET\nHERE SO FAST?', 1430, 250, q, None, col=(210, 110, 50))
@scene(44, 45, 'cut')
def z44(c, t): q = at(44, 'i') - .1; c.move(U(t, T(44), T(45)), (960, 580, 1.25), (900, 480, 1.65)); lake(c, blur=2); c.tint = WARM; c.act('o23hero', [(T(44), 6), (at(44, 'annoying') - .1, 7)], 900, G, 760); say(c, 'A REALLY\nANNOYING COACH.', 1420, 250, q, None, col=(110, 80, 60)); (pic(c, 'props23', 4, 420, 380, 150, rot=6 * math.sin(t * 2), alpha=.8, world=False) if t > q else None)
sfx(at(44, 'coach'), 'reveal', .9)
# ================= HONEST =================
@scene(45, 46, 'whip')
def e45(c, t): q, q2 = at(45, "nobody's") - .1, at(45, 'if') - .1; c.move(U(t, T(45), T(46)), (960, 580, 1.1), (1000, 560, 1.25)); c.bg('bed23', tint=(1.25, 1.2, 1.1)); c.tint = WARM; closet(c, 0); c.act('y23act', [(T(45), 7), (q, 3), (q2, 2)], 700, G, 790); c.text('HONEST PART', 480, 170, 110, at(45, 'honest') - .05, q, col=YEL); c.text('NOBODY IN THERE', 1240, 150, 72, q, q2, col=GRN); c.text('CALL THE POLICE', 1290, 130, 90, at(45, 'call') - .1, None, col=RED)
sfx(at(45, 'honest'), 'pop', .9); sfx(at(45, 'call'), 'alarm', .5)
@scene(46, 47, 'cut')
def e46(c, t):
    q = at(46, 'strength') - .1; q2 = at(46, 'unless') - .1; c.cam(960, 540, 1); c.bg('lakeday23', blur=22, dark=.45)
    if t < q: c.bg('lakeday23', blur=4); c.tint = WARM; u = (t - T(46)) / 1.0; sq(c, 'y23sq2', 420, G, 740, T(46), 1.); sq(c, 'o23squat', 1200, G, 760, T(46), 1.); c.text('TODAY', 560, 160, 100, at(46, 'today') - .1, None, col=YEL); c.text('AT 70', 1380, 160, 100, at(46, 'seventy') - .1, None, col=GRN)
    else:
        x0, x1, yb = 300, 1620, 830; cv2.line(c.cv, (x0, yb), (x1, yb), (255, 255, 255), 5, cv2.LINE_AA)
        for s_, f_, col, tt in ((0, lambda k: 470 - 330 * k ** 1.4, (64, 52, 255), q), (1, lambda k: 470 + 60 * math.sin(k * 3) - 120 * k, (110, 255, 90), q2)):
            u = U(t, tt, tt + 1.4); P = [(int(lerp(x0, x1, k / 60)), int(yb - f_(k / 60))) for k in range(int(60 * u) + 1)]
            if t > tt and len(P) > 1: cv2.polylines(c.cv, [np.array(P)], False, (20, 14, 16), 24, cv2.LINE_AA); cv2.polylines(c.cv, [np.array(P)], False, col, 14, cv2.LINE_AA)
        c.text('NO TRAINING', 1300, 770, 70, q + 1., None, col=RED); c.text('TRAINING', 1300, 300, 90, q2 + .8, None, col=GRN); c.text('STRENGTH', 480, 190, 80, q, None); c.text('AGE', 1660, 890, 60, q, None)
every(T(46) + .5, at(46, 'strength'), 1., 'step', .5); sfx(at(46, 'unless'), 'reveal', .7)
@scene(47, 48, 'cut')
def e47(c, t):
    a, b, d = at(47, 'people') - .1, at(47, 'eight') - .1, at(47, 'their', 1) - .1; c.cam(960, 540, 1); c.bg('lab', blur=20, dark=.5); c.text('FAMOUS STUDY', 960, 170, 110, T(47) + .9, a); c.text('NEVER TOO LATE', 960, 480, 130, T(47) + .1, a, col=GRN); c.text('ABOUT 90 YEARS OLD', 960, 170, 110, a, b, col=YEL); c.text('8 WEEKS', 960, 170, 150, b, d, col=YEL); c.text('STRENGTH x2+', 960, 170, 150, d, None, col=GRN, anim='slam'); c.spr('grandpa2', 0, 420, G, 640) if t > a else None
    if t > b: k = ease(U(t, d, d + .8)); cv2.rectangle(c.cv, (960, 870 - 210), (1160, 870), (120, 120, 130), -1); cv2.rectangle(c.cv, (1330, int(870 - lerp(210, 210 * 2.74, k))), (1530, 870), (90, 235, 100), -1); c.text('BEFORE', 1060, 915, 50, b); c.text('AFTER', 1430, 915, 50, b)
words_sfx(47, ['people', 'eight']); sfx(at(47, 'doubled') - .3, 'riser', .5); sfx(at(47, 'doubled'), 'slam', .9)
@scene(48, 49, 'cut')
def e48(c, t): q = at(48, 'it') - .1; c.move(U(t, T(48), T(49)), (960, 540, 1.2), (900, 470, 1.5)); c.bg('lakeday23', blur=4); c.tint = WARM; c.act('o23act', [(T(48), 0), (at(48, 'so') - .1, 7)], 780, G, 830); c.text('90!', 1430, 280, 220, T(48) + .05, q, col=YEL); c.text("IT ISN'T AGE", 1430, 290, 110, q, None, col=GRN)
sfx(T(48) + .05, 'slam', .7); sfx(at(48, 'it'), 'pop', .8)
@scene(49, 50, 'cut')
def e49(c, t): q, q2 = at(49, 'ten') - .1, at(49, "that's") - .1; c.move(U(t, T(49), T(50)), (900, 600, 1.1), (900, 580, 1.25)); c.bg('bed23', tint=(1.25, 1.2, 1.1)); c.tint = WARM; pic(c, 'props23', 6, 620, G, 430); sq(c, 'y23sq2', 670, G, 760, T(49), 1.25); c.text('TRY THIS\nTONIGHT', 1380, 260, 110, T(49) + .1, at(49, 'without') - .1, col=YEL); c.text('NO HANDS', 1380, 250, 120, at(49, 'without') - .1, None); c.text('x10', 1380, 430, 200, q, None, col=GRN, anim='slam')
every(T(49) + .6, T(50), 1.25, 'step', .6); sfx(at(49, 'without'), 'pop', .8); sfx(at(49, 'ten'), 'slam', .9)
@scene(50, 51, 'cut')
def e50(c, t):
    q = at(50, "that's", 1) - .1; a = at(50, 'big') - .2; c.cam(960, 540, 1); c.bg('gym19', blur=20, dark=.45); D = 'MTWTFSS'
    for i in range(7): on = i in (1, 4) and t > T(50) + .3 + (.2 if i == 4 else 0); x = 330 + i * 210; cv2.rectangle(c.cv, (x - 85, 420), (x + 85, 640), (90, 235, 100) if on else (96, 88, 86), -1); cv2.rectangle(c.cv, (x - 85, 420), (x + 85, 640), (255, 255, 255), 5); c.text(D[i], x, 530, 120)
    c.text('2 DAYS A WEEK', 960, 230, 140, T(50) + .1, a, col=GRN); c.text('ALL BIG MUSCLES', 960, 230, 130, a, q, col=YEL); c.text('LESS THAN 1 MOVIE', 960, 230, 130, q, None, col=GRN)
sfx(T(50) + .3, 'pop', .9); sfx(T(50) + .5, 'pop', .9); sfx(at(50, "that's", 1), 'pop', .9)
_sb = at(51, 'subscribe') - .1
@scene(51, 52, 'whip')
def e51(c, t):
    a = at(51, 'fell') - .1; c.move(U(t, T(51), DUR), (960, 600, 1.05), (960, 580, 1.14)); c.bg('bed23', tint=(1.1, 1.08, 1.12)); c.tint = WARM; op = U(t, a - .3, a) if t > a - .3 else 0; closet(c, op, x=1130); c.act('y23act', [(T(51), 7), (at(51, 'what') - .1, 2), (_sb, 3), (E_(51) + .5, 7)], 390, G, 780)
    if t > a: k = out3(U(t, a, a + .4)); c.act('o23act', [(a, 0), (_sb, 7), (at(51, 'he', 1) - .1, 5), (E_(51) + .8, 0)], lerp(1120, 800, k), G, 830)
    c.text("WHAT WOULD\nYOU SAY?", 1480, 250, 96, at(51, 'what') - .1, _sb, col=YEL); c.text('SUBSCRIBE', 1450, 290, 116, _sb, None, box=(225, 30, 40)); c.text('HE SAID SO', 1450, 450, 80, at(51, 'he', 1) - .1, None, col=GRN)
sfx(at(51, 'what'), 'pop', .8); sfx(at(51, 'fell') - .3, 'magic', .9); sfx(at(51, 'fell'), 'thud', .9); sfx(_sb, 'pop', 1.)
MUSIC = [(0, T(4), 116, 'am', 'mystery'), (T(4), T(12), 118, 'maj', 'warm'), (T(12), T(15), 108, 'am', 'mystery'), (T(15), T(20), 126, 'maj', 'up'), (T(20), T(28), 78, 'am', 'sad'), (T(28), T(33), 132, 'maj', 'up'), (T(33), T(37), 80, 'am', 'sad'), (T(37), T(39), 76, 'maj', 'love'),
         (T(39), _sl, 104, 'maj', 'warm'), (T(41), T(42), 144, 'am', 'build'), (T(42), T(43), 122, 'maj', 'epic'), (T(43), T(45), 84, 'maj', 'love'), (T(45), DUR - 2.4, 122, 'maj', 'up')]
if __name__ == '__main__': main()
