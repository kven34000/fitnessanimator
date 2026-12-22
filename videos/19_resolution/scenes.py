# NeonFit 19 - What If You Kept Your New Year's Resolution? (Sprinter vs Snail)
import os, sys
os.environ['VDIR'] = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story')
from kit import *
import kit
K.ANCH.update(sn_push='right', sf_push='right', sp_push='right', sn_act='feet', sf_act='feet', sn_sick='mid', sp_gym='feet', sp_fail='feet', sp_end='feet', nb_walk='mid', nb_walk2='mid', nb_walk3='mid', girl19='mid', nb_adult19='mid', nb_bags='mid', props19='mid')
K.REFH.update(sn_push=476, sf_push=451, sp_push=488, sn_act=843, sf_act=856, sn_sick=845, sp_gym=842, sp_fail=842, sp_end=836, nb_walk=425, nb_walk2=425, nb_walk3=425, girl19=283, nb_adult19=425, nb_bags=818, props19=430, sf_bag=825)
RED_T = (1.06, .92, .9)
def push(c, n, x, y, h, t0, d, **k): c.spr(n, cyc8(c.t, t0, d), x, y, h, sh_w=h * 1.9, **k)
def pushfx(t0, t1, d, g=.35): every(t0 + d * .5, t1, d, 'step', g)
# ---------- counters: day of the year, days done by each ----------
DAYK = [(T(9), 1), (T(12) - .1, 1), (T(12) + .3, 3), (T(14), 3), (T(14) + .3, 6), (T(16), 6), (T(16) + .6, 9), (T(21), 9), (T(21) + 1.1, 44), (T(26), 44), (T(26) + .3, 45), (T(28), 45), (T(28) + .8, 66), (T(30), 66), (T(32), 150), (T(33), 166), (T(33) + .7, 200), (T(37), 200)]
def day(t):
    for (a, x), (b, y) in zip(DAYK, DAYK[1:]):
        if a <= t < b: return int(round(lerp(x, y, out3((t - a) / (b - a)))))
    return DAYK[-1][1]
HON = [(T(12) + 1.7, at(14, 'ninety') - .1), (T(15), at(15, 'in') - .1), (T(20), at(20, 'but') - .1), (T(21) + 1.9, T(22)), (T(26), at(26, 'it') - .1), (T(28) + 1.9, T(29)), (T(30), T(31)), (T(33) + 1.9, at(33, 'he') - .1)]
def hud(c, t):
    if not any(a <= t < b for a, b in HON): return
    d = day(t); sp = min(d, 8); sn = d - (1 if t > at(21, 'misses') else 0); x, y = 1920 - 600, 36; box(c, x, y, 560, 150)
    label(c, f'DAY {d}', x + 135, y + 74, 62, YEL); label(c, 'SPRINTER', x + 345, y + 44, 34, (255, 120, 120)); label(c, str(sp), x + 500, y + 44, 48, (255, 120, 120)); label(c, 'SNAIL', x + 345, y + 106, 34, GRN); label(c, str(sn), x + 500, y + 106, 48, GRN)
kit.OVER.append(hud)
# ================= HOOK =================
@scene(0, 1)
def h0(c, t):
    q, q2 = at(0, 'not') - .1, at(0, 'for') - .1
    if t < q: c.move(U(t, 0, q), (960, 560, 1.12), (960, 500, 1.3)); c.bg('nye19'); c.act('sn_act', [(0, 0), (.5, 4), (1.5, 6)], 1290, G, 800); c.text("NEW YEAR'S\nRESOLUTION", 600, 300, 112, .15, None, col=YEL, anim='slam')
    elif t < q2:
        c.cam(960, 540, 1); c.bg('gym19', blur=5, dark=.35); pic(c, 'props19', 1, 960, 900, 660); c.text('FEB', 960, 640, 190, q, None, col=(200, 40, 50), stroke=0, world=True); k = U(t, q + .35, q + .5); pic(c, 'props19', 2, 960, 960, 760 * lerp(1.7, 1, k), alpha=k) if k else None
    else:
        u = U(t, q2, T(1)); c.move(u, (960, 540, 1.0), (960, 540, 1.1)); c.bg('sidespring', blur=6, dark=.3); n = int(u * 34)
        for i in range(min(n, 24)): X, Y = 330 + (i % 8) * 180, 330 + (i // 8) * 190; a, b = c.P(X - 78, Y - 78), c.P(X + 78, Y + 78); cv2.rectangle(c.cv, tuple(map(int, a)), tuple(map(int, b)), (250, 250, 250), -1); cv2.rectangle(c.cv, tuple(map(int, a)), tuple(map(int, b)), (64, 52, 235), 7); c.text('V', X, Y, 100, None, None, col=(40, 190, 90), stroke=0, world=True, rot=8)
        c.text('365 DAYS', 960, 130, 120, q2, None, col=YEL)
sfx(.15, 'slam', .9); sfx(at(0, 'not') + .3, 'slam', 1.); every(at(0, 'for'), T(1) - .2, .07, 'click', .4); sfx(0.02, 'firework', .8)
@scene(1, 2, 'cut')
def h1(c, t):
    q, q2 = at(1, 'one') - .2, at(1, 'every') - .15
    if t < q: c.move(U(t, T(1), q), (960, 700, 1.25), (960, 700, 1.4)); c.bg('room19'); push(c, 'sn_push', 960, G, 440, T(1), .9); c.text('10 PUSH-UPS', 960, 200, 130, T(1) + .1, None, col=YEL)
    elif t < q2: c.pan = (t - q) * 330; c.cyc = .95; c.cam(960, 600, 1.2); c.bg('sidespring'); c.walk('sn_walk', 960, G, 780); c.text('+ 1 WALK', 960, 170, 130, q, None, col=YEL)
    else: c.move(U(t, q2, T(2)), (960, 560, 1.15), (1060, 480, 1.35)); c.bg('room19', blur=4); c.act('sn_act', [(q2, 6), (at(1, "that's") - .05, 3)], 1180, G, 860); c.text('EVERY\nDAY', 480, 300, 160, q2, None)
pushfx(T(1), at(1, 'one'), .9); steps(at(1, 'one'), at(1, 'every'), .42); words_sfx(1, ['ten', 'one', 'every'])
@scene(2, 3, 'cut')
def h2(c, t):
    q = at(2, "that's") - .12; u = U(t, T(2), T(3)); c.move(u, (960, 540, 1.0), (960, 540, 1.1)); c.bg('sidespring', blur=26, dark=.35)
    if t < q: c.shadow(960, 800, 200); c.spr('sn_act', 5, 960, 800, 210); c.text('TOO SMALL', 960, 330, 170, at(2, 'too'), None, col=RED)
    else: c.spr('sf_act', 0, 960, 1040, lerp(210, 740, back(U(t, q, q + .35)))); c.radial(960, 620, .25); c.text('IT WORKS', 960, 140, 150, at(2, 'why'), None, col=GRN, anim='slam')
sfx(at(2, 'too'), 'pop', .8); sfx(at(2, "that's") - .1, 'riser', .5); sfx(at(2, 'why'), 'slam', 1.)
def mirror2(c, t, l, r, hl=820, hr=820, xl=560, xr=1360, **k): c.act('sp_end', l, xl, G + 10, hl, **k); c.act('sf_act', r, xr, G + 10, hr, **k)
@scene(3, 5, 'whip')
def h3(c, t):
    q = at(3, 'version') - .1; q4 = T(4)
    if t < q: c.move(U(t, T(3), q), (1000, 540, 1.05), (940, 500, 1.35)); c.bg('nye19'); c.spr('sf_act', 0, 1200, G + 10, 800, **c.breathe()); c.text('DECEMBER 31', 960, 150, 130, at(3, 'december'), None, col=YEL, anim='slam')
    elif t < q4: c.move(U(t, q, q4), (900, 560, 1.15), (900, 560, 1.3)); c.bg('nye19'); mirror2(c, t, [(q, 0), (at(3, 'quit') - .2, 1)], [(q, 1), (q + .7, 0)]); say(c, 'YOU WHO QUIT', 960, 110, at(3, 'quit') - .3, None, col=(200, 30, 45), size=76)
    else: c.move(U(t, q4, T(5)), (620, 460, 1.6), (580, 420, 1.95)); c.bg('nye19', blur=5, dark=.2); c.act('sp_end', [(q4, 1), (at(4, 'ask') - .1, 2)], 560, G + 10, 820); c.text('?', 1450, 420, 320, at(4, 'one'), None, col=YEL, rot=8 * math.sin(t * 3))
sfx(at(3, 'december'), 'gong', .7); sfx(at(3, 'quit') - .3, 'pop', .8); sfx(T(4), 'low', .8)
# ================= DAY 1 =================
card(T(5), 'JANUARY 1', 'DAY 1')
@scene(5, 6, 'whip')
def d5(c, t):
    q = at(5, 'cold') - .15; q2 = at(5, 'this') - .15
    if t < q: c.move(U(t, T(5), q), (960, 560, 1.1), (1000, 560, 1.25)); c.bg('room19'); c.act('sn_act', [(T(5), 0), (at(5, 'you') - .05, 1)], 1040, G, 760)
    elif t < q2: c.move(U(t, q, q2), (960, 560, 1.2), (960, 560, 1.35)); c.bg('room19', blur=8, dark=.15); c.shadow(960, 930, 700); pic(c, 'props19', 0, 960, 940, 640, rot=2 * math.sin(t * 2)); c.text('COLD PIZZA', 960, 190, 110, at(5, 'cold'), at(5, 'promise') - .2, col=YEL); c.text('+ A PROMISE', 960, 190, 110, at(5, 'promise') - .15, None)
    else: c.move(U(t, q2, T(6)), (1000, 540, 1.2), (1000, 440, 1.6)); c.bg('room19'); c.act('sn_act', [(q2, 4), (at(5, 'getting') - .1, 6), (at(5, 'shape') - .1, 2)], 1040, G, 800); say(c, "I'M GETTING IN SHAPE!", 960, 130, at(5, 'getting') - .1)
sfx(at(5, 'cold'), 'pop', .8); sfx(at(5, 'promise'), 'pop', .8)
@scene(6, 7, 'cut')
def d6(c, t):
    q = at(6, 'split') - .1; c.shake(q, 26, .6); c.move(U(t, T(6), T(7)), (960, 560, 1.05), (960, 540, 1.2)); c.bg('nye19', dark=.1); k = out3(U(t, q, q + .5))
    if t < q: c.tremble(5 * U(t, q - 1.2, q)); c.act('sn_act', [(T(6), 5), (at(6, 'something') - .1, 3)], 960, G + 10, 800); c.glow(960, 600, 620, (150, 200, 255), .7 * U(t, q - 1.5, q))
    else: c.spr('sp_gym', 7, lerp(960, 520, k), G + 10, 800, **c.breathe()); c.spr('sn_act', 6, lerp(960, 1400, k), G + 10, 800, **c.breathe()); c.glow(960, 600, 900, (150, 200, 255), .8 * (1 - k)); c.flash(q, .4)
    if t < q: pic(c, 'props19', 3, 1560, 420, 300); 
sfx(T(6) + .2, 'gong', .8); sfx(at(6, 'split') - 1.1, 'riser', .7); sfx(at(6, 'split') - .1, 'boom', 1.)
@scene(7, 8, 'cut')
def d7(c, t):
    q = at(7, 'same', 1) - .1; q2 = at(7, 'same', 2) - .1; u = U(t, T(7), T(8))
    fa = lambda c: (c.cam(960, 470 if t < q else 560, (1.9 if t < q else 1.3)), c.bg('room19', blur=3, tint=RED_T), c.act('sp_gym', [(T(7), 7), (q, 0), (q2, 6)], 960 - 200, G, 820))
    fb = lambda c: (c.cam(960, 470 if t < q else 560, (1.9 if t < q else 1.3)), c.bg('room19', blur=3), c.act('sn_act', [(T(7), 0), (q, 6), (q2, 4), (at(7, 'five') - .1, 1)], 960 + 200, G, 820))
    split(c, fa, fb); c.text('SAME', 960, 90, 100, T(7) + .05, at(7, 'five') - .1, anim='slam'); c.text('5:00 AM', 960, 90, 110, at(7, 'five') - .1, None, col=YEL)
sfx(T(7) + .1, 'slam', .7); sfx(at(7, 'five'), 'bell', .5)
def L_(c, t, bg, seq, x=560, h=820, z=(1.15, 1.25), t0=0, t1=1, n='sp_gym', tint=RED_T, cy=560): u = U(t, t0, t1); c.cam(960, cy, lerp(*z, u)); c.bg(bg, tint=tint); c.act(n, seq, x, G, h)
@scene(8, 9, 'cut')
def d8(c, t):
    q, q2 = at(8, 'sprinter') - .1, at(8, 'snail') - .1
    split(c, lambda c: L_(c, t, 'gym19', [(T(8), 7), (q, 0)], 600, 860, t0=T(8), t1=T(9)), lambda c: L_(c, t, 'room19', [(T(8), 0), (q2, 7)], 1330, 860, t0=T(8), t1=T(9), n='sn_act', tint=(1, 1, 1)))
    c.text('THE\nSPRINTER', 480, 740, 128, q, None, col=(255, 90, 90), anim='slam'); c.text('THE\nSNAIL', 1450, 740, 128, q2, None, col=GRN, anim='slam')
sfx(at(8, 'sprinter'), 'slam', 1.); sfx(at(8, 'snail'), 'pop', 1.)
@scene(9, 10, 'whip')
def d9(c, t):
    a, b, d = at(9, 'two') - .1, at(9, 'chicken') - .1, at(9, 'new') - .1; c.move(U(t, T(9), T(10)), (960, 560, 1.1), (960, 540, 1.35)); c.bg('gym19'); c.tint = RED_T
    if a < t < b: c.tremble(4)
    c.act('sp_gym', [(T(9), 7), (T(9) + .7, 0), (a, 2), (b, 3), (b + .7, 6), (d, 1), (d + .5, 0)], 960 + (4 * math.sin(t * 45) if a < t < b else 0), G, 860)
    if a < t < b: sweat(c, 960, 380, 190)
    for i, (s, q) in enumerate((('2 HOURS', a), ('CHICKEN + RICE', b), ('NEW SHOES', d))): c.text(s, 370, 330 + i * 130, 82, q, None, col=(YEL, WHT, YEL)[i])
sfx(at(9, 'two'), 'clank', 1.); sfx(at(9, 'two') + .8, 'clank', .8); words_sfx(9, ['chicken', 'new'])
_w10 = at(10, 'then') - .12
@scene(10, 11, 'cut')
def d10(c, t):
    if t < _w10: c.move(U(t, T(10), _w10), (960, 700, 1.2), (960, 720, 1.4)); c.bg('room19'); b = at(10, 'bad') - .1; c.tremble(3 if t > b else 0); push(c, 'sn_push', 960, G, 450, T(10), .8); c.text('10 PUSH-UPS', 660, 230, 110, at(10, 'ten') - .1, b, col=GRN); c.text('BAD ONES', 660, 230, 120, b, None, col=YEL, rot=-4); (sweat(c, 1300, 640, 110) if t > b else None)
    else: c.cyc = .95; c.pan = 340 * (t - _w10) - 300; c.cam(960, 600, 1.15); c.bg('sidespring'); c.walk('sn_walk', lerp(860, 1060, U(t, _w10, T(11))), G, 780); c.text('1 BLOCK', 660, 200, 110, at(10, 'block') - .2, at(10, 'goes') + .1, col=GRN); c.text('AND HOME', 660, 200, 110, at(10, 'home') - .2, None, col=GRN)
pushfx(T(10), _w10, .8); steps(_w10, T(11), .47)
_dr = at(11, 'drops') - .1
@scene(11, 12, 'cut')
def d11(c, t):
    c.move(U(t, T(11), T(12)), (960, 560, 1.15), (960, 520, 1.35)); c.shake(_dr + .5, 12, .4); c.bg('gym19'); c.tint = RED_T; c.act('sp_gym', [(T(11), 3), (T(11) + .5, 4)] + [(T(11) + .9 + j * .22, (4, 5)[j % 2]) for j in range(3)] + [(_dr, 5)], 960, G, 860)
    if t > _dr: k = U(t, _dr, _dr + .5); X, Y = lerp(1130, 1330, k), lerp(480, G - 10, k * k); f = c.P(X, Y); an = 260 * k; cv2.ellipse(c.cv, tuple(map(int, f)), (int(30 * c.z), int(62 * c.z)), an, 0, 360, (12, 10, 14), -1, cv2.LINE_AA); cv2.ellipse(c.cv, tuple(map(int, f)), (int(24 * c.z), int(55 * c.z)), an, 0, 360, (50, 45, 225), -1, cv2.LINE_AA); c.dust(_dr + .5, 1330, G, 14, 60, .7, (190, 200, 255))
    c.text('HA HA HA', 480, 300 + 10 * math.sin(t * 20), 130, T(11) + .5, None, col=YEL, rot=-8)
sfx(_dr + .5, 'splash', .7)
# ================= WEEK 1-2 =================
card(T(12), 'DAY 3', 'LEG DAY. ARM DAY. OUCH DAY.', 1.7)
@scene(12, 13, 'whip')
def w12(c, t):
    c.move(U(t, T(12), T(13)), (960, 540, 1.1), (960, 480, 1.4)); c.bg('gym19', blur=3, dark=.1); c.tint = RED_T; q = at(12, "can't") - .1; c.act('sp_fail', [(T(12), 1)], 960 + (4 * math.sin(t * 40) if t > q else 0), G, 840); c.text('ARMS:\nOFFLINE', 470, 330, 116, q, None, col=RED); sweat(c, 1010, 330, 120)
sfx(at(12, "can't"), 'alarm', .5)
def snail(c, t, i, x=960, z0=1.25, z1=1.4, d=.8, bg='room19', big='10', sock=False):
    c.move(U(t, T(i), T(i + 1)), (960, 700, z0), (960, 710, z1)); c.bg(bg); push(c, 'sn_push', x, G, 450, T(i), d); n = min(10, 1 + int((t - T(i)) / .16)); c.text(f'{n}', 480, 330, 220, None, None, col=GRN)
@scene(13, 14, 'cut')
def w13(c, t): snail(c, t, 13)
every(T(13), T(13) + 1.5, .16, 'click', .5); sfx(T(13) + 1.55, 'reveal', .5)
@scene(14, 15, 'cut')
def w14(c, t):
    q, q2, q3 = at(14, 'posts') - .1, at(14, 'ninety') - .1, at(14, 'he') - .1; c.bg('gym19'); c.move(U(t, T(14), T(15)), (960, 540, 1.1), (960, 500, 1.35)); c.bg('gym19'); c.tint = RED_T; c.act('sp_gym', [(T(14), 7), (q, 1), (q3, 0), (q3 + .7, 6), (q3 + 1.2, 0)], 860, G, 860); c.flash(q + .35, .25)
    if t > q2:
        pic(c, 'props19', 6, 1480, 900, 560, rot=3 * math.sin(t * 3)); n = int(91 * out3(U(t, q2, q2 + .9))); c.text(f'{n} LIKES', 1480, 250, 96, q2, None, col=YEL)
        for i in range(9): k = ((t - q2) * .7 + i / 9) % 1; c.text('+1', 1330 + i * 40, 800 - 600 * k, 46, None, None, col=(255, 110, 130), alpha=math.sin(k * 3.14), world=True)
sfx(at(14, 'posts') + .25, 'click', 1.2); every(at(14, 'ninety'), at(14, 'ninety') + .9, .09, 'pop', .35); sfx(at(14, 'champion'), 'crowd:1.4', .5)
@scene(15, 16, 'cut')
def w15(c, t):
    q, q2 = at(15, 'in') - .1, at(15, 'nobody') - .1
    if t < q: snail(c, t, 15)
    elif t < q2: c.move(U(t, q, q2), (560, 860, 2.1), (640, 860, 2.2)); c.bg('room19'); push(c, 'sn_push', 960, G, 450, T(15), .8); c.text('IN HIS SOCKS', 960, 200, 120, q, None, col=YEL)
    else: c.move(U(t, q2, T(16)), (960, 640, 1.15), (960, 600, 1.0)); c.bg('room19', dark=.2); c.act('sn_act', [(q2, 5), (q2 + .7, 3)], 1100, G, 720); c.text('*silence*', 960, 200, 90, q2 + .3, None, anim='fade')
sfx(at(15, 'nobody') + .2, 'clock', .6)
@scene(16, 17, 'whip')
def w16(c, t):
    q = at(16, 'has') - .2; q2 = at(16, "quitter's") - .08; c.move(U(t, T(16), T(17)), (960, 540, 1.0), (960, 540, 1.12)); c.bg('gym19', blur=18, dark=.45); c.shake(q2, 26, .5)
    pic(c, 'props19', 1, 960, 1010, 760); c.text('JAN', 960, 420, 90, None, None, col=WHT, stroke=0, world=True) if False else None
    k = U(t, T(16) + .7, T(16) + 1.0); X, Y = c.P(1100, 700); (cv2.circle(c.cv, (int(X), int(Y)), int(62 * c.z * back(k)), (50, 40, 230), int(13 * c.z), cv2.LINE_AA) if k > 0 else None)
    c.text('2ND FRIDAY OF JANUARY', 960, 110, 84, at(16, 'second') - .1, q2); c.text("QUITTER'S DAY", 960, 330, 190, q2, None, col=RED, anim='slam', rot=-4)
sfx(T(16) + .75, 'scribble', .9); sfx(at(16, "quitter's"), 'boom', 1.1)
@scene(17, 18, 'cut')
def w17(c, t):
    c.cam(960, 540, 1); c.bg('gym19', blur=26, dark=.6); u = U(t, T(17) + .2, at(17, 'drops') + .5); x0, x1, y0 = 260, 1660, 860; cv2.line(c.cv, (x0, y0), (x1, y0), (255, 255, 255), 5, cv2.LINE_AA); pts = []
    for i in range(140):
        k = i / 139
        if k > u: break
        h = 420 * (1 - math.exp(-k * 9)) * (1 if k < .62 else 1 - .72 * ease((k - .62) / .14)) + 16 * math.sin(k * 60); pts.append((int(lerp(x0, x1, k)), int(y0 - 40 - h)))
    if len(pts) > 1: cv2.polylines(c.cv, [np.array(pts)], False, (20, 14, 16), 24, cv2.LINE_AA); cv2.polylines(c.cv, [np.array(pts)], False, (64, 52, 255) if u > .62 else (110, 255, 90), 15, cv2.LINE_AA); cv2.circle(c.cv, pts[-1], 17, (255, 255, 255), -1, cv2.LINE_AA)
    c.text('MILLIONS OF WORKOUTS', 960, 130, 88, at(17, 'millions') - .1, None, col=YEL); c.text('JAN 1', 330, 920, 52); c.text('2ND FRIDAY', 1150, 920, 52, T(17) + .3); c.text('DROP', 1420, 430, 120, at(17, 'drops') - .1, None, col=RED, anim='slam')
sfx(at(17, 'drops') - .1, 'slam', .9)
@scene(18, 19, 'cut')
def w18(c, t):
    q, q2 = at(18, 'looks') - .25, at(18, "i'll") - .1
    if t < q: c.move(U(t, T(18), q), (960, 540, 1.0), (900, 500, 1.12)); c.bg('flood19', dark=.05); rain(c); c.text('RAIN', 560, 230, 130, at(18, 'raining') - .1, None); c.text('DARK', 1360, 230, 130, at(18, 'dark') - .1, None)
    else: c.move(U(t, q, T(19)), (960, 560, 1.15), (960, 480, 1.4)); c.bg('room19', tint=(.5, .52, .72)); c.tint = (.74, .72, .88); c.act('sp_fail', [(q, 2), (q2 - .1, 3)], 960, G, 850); say(c, "I'LL GO\nTOMORROW.", 460, 300, q2, None, col=(200, 30, 45))
sfx(T(18), f'rain:{T(20) - T(18):.1f}', .8); sfx(at(18, "i'll") + .2, 'thud', 1.)
@scene(19, 20, 'cut')
def w19(c, t):
    q = at(19, 'he') - .1; u = U(t, q, T(20)); c.move(U(t, T(19), T(20)), (960, 560, 1.1), (960, 560, 1.0)); c.bg('nye19', blur=6, dark=.25, tint=(1, .9, .8))
    if t < q: c.glow(960, 760, 700, (255, 200, 120), .4); c.act('sp_fail', [(T(19), 4), (at(19, 'comfortable') - .1, 6), (at(19, 'place') + .2, 4)], 960, G, 830); c.text('TOMORROW', 430, 250, 110, T(19) + .05, None, col=YEL)
    else: c.spr('sp_fail', 7, 960, lerp(G, 760, u), lerp(830, 300, u), alpha=1 - .75 * u); c.text('SPRINTER: 8 DAYS', 960, 170, 110, q + .2, None, col=RED)
sfx(at(19, 'he'), 'low', .8)
@scene(20, 21, 'cut')
def w20(c, t):
    q, q2 = at(20, 'but') - .1, at(20, 'so') - .1; NT = (.55, .58, .82)
    if t < q: c.move(U(t, T(20), q), (960, 560, 1.15), (1000, 480, 1.4)); c.bg('room19', tint=NT); c.tint = (.8, .8, .95); c.act('sn_act', [(T(20), 5), (at(20, 'feel') - .1, 2), (at(20, 'like') + .1, 3)], 1040, G, 800)
    elif t < q2:
        c.cam(960, 540, 1); c.bg('room19', blur=22, tint=NT, dark=.2); k = U(t, q + .3, q2); X, Y, R = 960, 560, 260; cv2.circle(c.cv, (X, Y), R + 26, (20, 14, 16), -1, cv2.LINE_AA); cv2.ellipse(c.cv, (X, Y), (R, R), -90, 0, 360 * k, (110, 255, 90), 44, cv2.LINE_AA); c.text(f'{int(30 * k)}', 960, 540, 220); c.text('SECONDS', 960, 690, 66); c.text('10 PUSH-UPS', 960, 160, 110, q, None, col=YEL)
    else: c.move(U(t, q2, T(21)), (960, 700, 1.25), (1000, 700, 1.4)); c.bg('room19', tint=NT); c.tint = (.8, .8, .95); push(c, 'sn_push', 960, G, 450, q2, .8); c.text('IN PAJAMAS', 560, 260, 110, at(20, 'pajamas') - .3, None, col=GRN)
every(at(20, 'but') + .3, at(20, 'so'), .25, 'click', .5); pushfx(at(20, 'so'), T(21), .8)
# ================= DAY 44 =================
card(T(21), 'DAY 44', 'FEVER')
@scene(21, 22, 'whip')
def s21(c, t):
    a, b, d = at(21, 'fever') - .1, at(21, 'shaking') - .1, at(21, 'misses') - .15; c.tremble(3 if b < t < d else 0); c.move(U(t, T(21), T(22)), (960, 580, 1.1), (960, 700, 1.45)); c.bg('room19', tint=(.7, .76, 1.0)); c.tint = (.9, .92, 1.04); c.act('sn_sick', [(T(21), 0), (at(21, 'sick') - .1, 1), (a, 2), (b, 0), (d, 3), (d + .8, 4)], 1000 + (6 * math.sin(t * 60) if b < t < d else 0), G, 800)
    c.text('102 F', 500, 330, 150, a, b + .1, col=RED); c.text('0 PUSH-UPS', 480, 330, 110, d, None, col=RED)
sfx(at(21, 'sick') - .05, 'cough', 1.); sfx(at(21, 'misses'), 'low', 1.)
_x = at(22, 'one') - .1
@scene(22, 23, 'cut')
def s22(c, t):
    c.shake(_x, 24, .5); c.cam(960, 540, 1); c.bg('room19', blur=22, dark=.5); n = 45 if t > at(22, 'forty') - .2 else int(45 * U(t, T(22), at(22, 'forty') - .2))
    for i in range(min(n, 44)):
        X, Y = 300 + (i % 11) * 132, 270 + (i // 11) * 150; bad = i == 43; f = (46, 40, 215) if bad and t > _x else (245, 245, 245); cv2.rectangle(c.cv, (X - 56, Y - 62), (X + 56, Y + 62), f, -1); cv2.rectangle(c.cv, (X - 56, Y - 62), (X + 56, Y + 62), (30, 24, 26), 5); 
        if not bad: c.text('V', X, Y, 74, col=(40, 180, 90), stroke=0, rot=8)
    if t > _x: k = U(t, _x, _x + .15); pic(c, 'props19', 2, 300 + 10 * 132, 270 + 3 * 150 + 260 * lerp(2, 1, k) / 2, 260 * lerp(2, 1, k), alpha=k)
    c.text('43 PERFECT DAYS', 960, 130, 92, at(22, 'forty') - .1, None, col=GRN)
every(T(22), at(22, 'forty') - .2, .045, 'click', .4); sfx(_x + .1, 'slam', 1.2); sfx(at(22, 'broken'), 'snap', .7)
@scene(23, 24, 'cut')
def s23(c, t):
    q = at(23, 'this') - .1; c.move(U(t, T(23), T(24)), (960, 640, 1.3), (960, 720, 1.8)); c.bg('room19', tint=(.42, .44, .66)); c.tint = (.7, .72, .9); c.act('sn_sick', [(T(23), 3)], 960, G, 800, sp=3)
    k = U(t, q, q + 1); c.spr('sp_gym', 7, 1330, G, 900, tint=(.02, .02, .05), alpha=.55 * k, shadow=False)
    say(c, 'YOU RUINED IT.', 960, 150, at(23, 'well') - .1, at(23, 'might') - .1, col=(30, 20, 30)); say(c, 'MIGHT AS WELL STOP.', 960, 150, at(23, 'might') - .1, None, col=(30, 20, 30))
sfx(at(23, 'this'), 'low', 1.)
@scene(24, 25, 'cut')
def s24(c, t):
    q = at(24, "he's") - .1
    if t < q: c.move(U(t, T(24), q), (960, 520, 1.3), (960, 430, 1.6)); c.bg('room19', tint=(.6, .55, .7)); c.act('sp_fail', [(T(24), 5)], 960, G, 860); c.text('YOU?!', 480, 300, 170, at(24, 'sprinter') - .1, None, col=RED, anim='slam')
    else: c.move(U(t, q, T(25)), (960, 540, 1.2), (980, 500, 1.35)); c.bg('hallway', tint=(.8, .75, .8)) if os.path.exists(f'{K.BGD}/hallway.png') else c.bg('room19', tint=(.6, .55, .7)); c.act('sp_fail', loop(q, T(25), [4, 5, 4, 6], .55), 960, G, 830); c.text('*CRUNCH*', 1420, 330, 84, at(24, 'eating'), None, rot=8)
sfx(at(24, 'sprinter'), 'slam', .9); every(at(24, 'eating'), T(25), .33, 'snowstep', .8)
_n2 = at(25, 'never') - .1
@scene(25, 26, 'whip')
def s25(c, t):
    c.shake(_n2 + .3, 20, .5); c.move(U(t, T(25), T(26)), (960, 600, 1.15), (960, 540, 1.35)); c.bg('room19'); c.act('sn_sick', [(T(25), 5), (_n2 - .3, 6)], 700, G, 830)
    if t > _n2: c.radial(960, 500, .2)
    c.text('NEVER MISS', 1330, 300, 130, _n2, None, anim='slam'); c.text('TWICE', 1330, 480, 230, at(25, 'twice') - .05, None, col=YEL, anim='slam')
sfx(_n2, 'slam', 1.); sfx(at(25, 'twice'), 'boom', 1.2)
@scene(26, 27, 'cut')
def s26(c, t):
    q = at(26, 'it') - .1; c.move(U(t, T(26), T(27)), (960, 720, 1.35), (1000, 740, 1.6)); c.bg('room19'); k = rep(t, T(26) + .3, .95); c.spr('sn_sick', 7, 960, G, 800, sy=1 - .17 * k, sx=1 + .04 * k); n = min(3, 1 + int(max(0, t - T(26) - .5) / .95)); c.text(f'{n}', 480, 330, 240, None, None, col=GRN); c.text('IT COUNTS', 1400, 230, 120, q, None, col=YEL, anim='slam', rot=-4)
pushfx(T(26) + .3, at(26, 'it'), .95, .6); sfx(at(26, 'counts'), 'reveal', .9)
@scene(27, 28, 'cut')
def s27(c, t):
    q, q2 = at(27, 'missing') - .1, at(27, 'missing', 1) - .1; c.cam(960, 540, 1); c.bg('lab', blur=3 if t < q else 26, dark=.1 if t < q else .55)
    if t < q: c.spr('scientist', 0, 960, G, 800) if os.path.exists(f'{K.SPR}/scientist/f0.png') else c.spr('sn_act', 4, 960, G, 800); c.text('SCIENTISTS\nCHECKED', 440, 280, 110, T(27) + .1, None, col=YEL)
    else:
        for j, (qq, col, lab, res) in enumerate(((q, (110, 255, 90), 'MISS 1 DAY', 'HABIT: OK'), (q2, (64, 52, 255), 'MISS MANY DAYS', 'HABIT: GONE'))):
            if t < qq: continue
            u = U(t, qq, qq + 1.6); x0, y0 = 220 + j * 780, 780; pts = [(int(x0 + 660 * k / 60), int(y0 - 330 * (1 - math.exp(-k / 18)) * (1 if j == 0 or k < 30 else math.exp(-(k - 30) / 9)) + (50 if j == 0 and k == 30 else 0))) for k in range(int(60 * u) + 1)]
            cv2.line(c.cv, (x0, y0), (x0 + 680, y0), (255, 255, 255), 4, cv2.LINE_AA); (cv2.polylines(c.cv, [np.array(pts)], False, (20, 14, 16), 24, cv2.LINE_AA), cv2.polylines(c.cv, [np.array(pts)], False, col, 14, cv2.LINE_AA)) if len(pts) > 1 else None
            c.text(lab, x0 + 330, 200, 76, qq, None); c.text(res, x0 + 330, 310, 84, qq + 1.2, None, col=(GRN, RED)[j])
sfx(at(27, 'missing'), 'pop', .8); sfx(at(27, 'missing', 1), 'pop', .8); sfx(at(27, 'missing', 1) + 1.2, 'low', .8)
# ================= SPRING =================
card(T(28), 'DAY 66', 'AUTOPILOT')
@scene(28, 29, 'whip')
def p28(c, t):
    q = at(28, 'he', 0) ; q2 = at(28, "doesn't") - .1; c.move(U(t, T(28), T(29)), (960, 700, 1.15), (960, 680, 1.4)); c.bg('room19'); c.tint = WARM; push(c, 'sn_push', 960, G, 460, T(28), .75); c.text('...WAIT, WHAT?', 1100, 260, 100, q2, None, col=YEL)
pushfx(T(28), T(29), .75); sfx(at(28, "doesn't"), 'pop', .9)
@scene(29, 30, 'cut')
def p29(c, t):
    q, q2 = at(29, 'it') - .1, at(29, "it's") - .1; c.cam(960, 540, 1); 
    if t < q: c.bg('sidespring', blur=24, dark=.45); u = U(t, T(29) + .1, q - .3); cv2.rectangle(c.cv, (300, 560), (1620, 660), (30, 22, 24), -1); cv2.rectangle(c.cv, (312, 572), (312 + int(1296 * u), 648), (110, 255, 90), -1); c.text(f'{int(66 * u)} DAYS', 960, 380, 200, None, None, col=GRN); c.text('AVERAGE NEW HABIT', 960, 200, 84, T(29) + .1)
    else: c.move(U(t, q, T(30)), (960, 560, 1.15), (960, 480, 1.4)); c.bg('sidespring'); c.act('sn_act', [(q, 3), (q + .6, 6), (q2, 7)], 1160, G, 820); c.text('DECISION', 480, 300, 120, q + .1, q2, col=RED); (cv2.line(c.cv, (180, 305), (180 + int(620 * out3(U(t, q + .7, q + .95))), 305), (64, 52, 255), 16, cv2.LINE_AA) if q + .7 < t < q2 else None); c.text('JUST WHAT\nHE DOES', 480, 300, 120, q2, None, col=GRN)
every(T(29) + .1, at(29, 'it') - .3, .08, 'click', .35); sfx(at(29, 'it') + .7, 'whoosh', .7); sfx(at(29, "it's"), 'reveal', .7)
_b30 = at(30, 'the') - .1
@scene(30, 31, 'cut')
def p30(c, t):
    if t < _b30: c.move(U(t, T(30), _b30), (960, 700, 1.2), (960, 700, 1.35)); c.bg('room19'); c.tint = WARM; push(c, 'sn_push', 960, G, 460, T(30), .7); c.text('10', 480, 300, 220, T(30), at(30, 'fifteen') - .05); c.text('15', 480, 300, 260, at(30, 'fifteen') - .05, None, col=GRN)
    else: c.cyc = .85; c.pan = 400 * (t - _b30) - 200; c.cam(960, 600, 1.15); c.bg('sidespring'); c.walk('sf_walk', lerp(860, 1080, U(t, _b30, T(31))), G, 800); c.text('2 BLOCKS', 560, 220, 120, at(30, 'two') - .1, None, col=GRN)
pushfx(T(30), _b30, .7); steps(_b30, T(31), .42); sfx(at(30, 'fifteen'), 'pop', 1.)
@scene(31, 32, 'cut', walk=(.85, 400))
def p31(c, t):
    q = at(31, 'then', 1) - .1; q2 = at(31, 'are') - .1; c.cam(960, 610, 1.12); c.bg('sidespring'); c.walk('sf_walk', 1250, G, 760); i = int(t / .85 * 4) % 4
    k = out3(U(t, at(31, 'kid') - .5, at(31, 'kid') + .3)); f = sheet('nb_walk').fr[i]
    # the girl walks at the right end of the group picture: the whole group slides in behind her
    k2 = out3(U(t, q, q + .9)); X = lerp(-900, 330, k) if t < q else lerp(330, 480, k2); (c.spr('nb_adult19', i, lerp(-700, 270, k2), G, 560, sh_w=1) if t > q else None, c.spr('girl19', i, lerp(-200, 880, k), G, 385)); say(c, 'ARE WE GOING\nOR NOT?', 620, 230, q2, None, col=(200, 120, 20)); c.fall('leaf', 20)
steps(T(31), T(33), .42, .5); sfx(at(31, 'kid'), 'pop', .8); sfx(at(31, 'then', 1), 'pop', .8)
@scene(32, 33, 'cut', walk=(.85, 400))
def p32(c, t):
    c.move(U(t, T(32), T(33)), (960, 600, 1.0), (900, 620, 1.1)); c.bg('sidespring'); c.tint = WARM; i = int(t / .85 * 4)
    c.spr('nb_walk2', (i + 1) % 4, 330, G - 70, 470, sh_w=1); c.spr('nb_walk3', (i + 3) % 4, 1010, G - 85, 460, sh_w=1); c.walk('sf_walk', 1560, G - 30, 760); c.spr('nb_walk', i % 4, 640, G + 20, 560, sh_w=1); q = at(32, 'eleven') - .1; c.text('11 PEOPLE + 1 CAT', 800, 130, 110, q, None, col=YEL); c.text('MEOW?', 250, 620, 60, at(32, 'cat'), None, world=True, rot=-8); c.fall('leaf', 24)
sfx(at(32, 'eleven'), 'reveal', .9)
# ================= SUMMER =================
card(T(33), 'DAY 200', 'WAIT... 40?!')
@scene(33, 34, 'whip')
def u33(c, t):
    q = at(33, 'forty') - .1; q2 = at(33, 'he') - .1
    if t < q2: c.move(U(t, T(33), q2), (960, 700, 1.1), (960, 700, 1.35)); c.bg('sidespring', tint=NOON); push(c, 'sf_push', 960, G, 470, T(33), .55); n = int(40 * U(t, q - .2, q2 - .1)); c.text(f'{n}', 470, 330, 240, q - .2, None, col=GRN)
    else: c.move(U(t, q2, T(34)), (960, 540, 1.25), (960, 460, 1.5)); c.bg('sidespring', blur=3); c.act('sf_act', [(q2, 1), (at(33, 'accident') - .1, 2)], 960, G, 820); c.text('OOPS. 40.', 460, 300, 120, at(33, 'accident') - .1, None, col=YEL)
pushfx(T(33), at(33, 'he'), .55); sfx(at(33, 'accident'), 'reveal', .9)
@scene(34, 35, 'cut', walk=(.8, 460))
def u34(c, t):
    q = at(34, 'his', 1) - .1; c.move(U(t, T(34), T(35)), (960, 620, 1.12), (960, 590, 1.2)); c.bg('sidespring', dark=.3); c.tint = (.86, .86, .86); c.walk('sf_walk', 960, G, 800); a = .75 + .2 * math.sin(t * 7)
    for dx, dy, r in ((-.03, .3, .16), (.05, .22, .15), (0, .13, .13)): c.glow(960 + dx * 800, G - dy * 800, r * 1050, (40, 255, 110), a * (1 if t < q else .35))
    if t > q: c.glow(985, G - .72 * 800, 130 + 40 * abs(math.sin(t * 5)), (255, 60, 80), .95)
    c.text('LEGS:\n200 WALKS', 430, 280, 104, T(34) + .1, q, col=GRN); c.text('HEART:\n200 UPGRADES', 430, 280, 104, q, None, col=RED)
every(at(34, 'his', 1), T(35), .7, 'heart', 1.); sfx(T(34) + .1, 'pop', .8)
@scene(35, 36, 'cut')
def u35(c, t):
    q, q2 = at(35, "it's") - .1, at(35, 'he') - .1; c.move(U(t, T(35), T(36)), (960, 540, 1.1), (960, 480, 1.35)); c.bg('gym19'); c.tint = RED_T; c.act('sp_gym' if t < q2 else 'sp_fail', [(T(35), 7), (q - .3, 0), (q, 6)] if t < q2 else [(q2, 4)], 960, G, 860); c.text('NEW\nPROGRAM!', 420, 300, 110, at(35, 'bought'), q2, col=YEL); say(c, 'MONDAY.', 440, 300, q2, None, col=(200, 30, 45), size=90)
sfx(at(35, 'bought'), 'coin', .9); sfx(at(35, 'monday'), 'pop', .9)
@scene(36, 37, 'cut')
def u36(c, t):
    c.cam(960, 540, 1); c.bg('gym19', blur=24, dark=.5); u = U(t, T(36) + .1, at(36, 'nineteen') + .5); n = int(19 * u); r = random.Random(3)
    for i in range(n): X, Y, a = 960 + r.uniform(-560, 560), 600 + r.uniform(-190, 210), r.uniform(-14, 14); c.text('MONDAY', X, Y, 84, box=(200, 30, 45), rot=a)
    c.text(f'x{n}', 960, 190, 190, T(36) + .1, None, col=YEL)
every(T(36) + .1, at(36, 'nineteen') + .5, .1, 'knock', .5)
# ================= AUTUMN =================
card(T(37), 'OCTOBER', 'DAY 290')
RN = (.62, .68, .9)
@scene(37, 38, 'whip')
def a37(c, t):
    q, q2 = at(37, 'whole') - .2, at(37, 'three') - .1; c.shake(at(37, 'over'), 14, 1.2)
    if t < q2: c.move(U(t, T(37), q2), (800, 560, 1.0), (640, 640, 1.35)); c.bg('flood19'); c.tint = RN; (c.spr('nb_bags', 4, 1250, G, 640), c.spr('nb_bags', 6, 1560, G, 700)) if t > q else None; rain(c); lightning(c, at(37, 'river'))
    else: c.move(U(t, q2, T(38)), (960, 560, 1.1), (960, 560, 1.2)); c.bg('flood19', dark=.35); c.tint = RN; pic(c, 'props19', 5, 960, G, 560); rain(c); c.text('300 SANDBAGS', 960, 200, 150, q2, None, col=YEL, anim='slam')
sfx(T(37), f'rain:{T(41) - T(37):.1f}', 1.); sfx(at(37, 'river') + .1, 'thunder', .8); sfx(at(37, 'three'), 'slam', 1.)
@scene(38, 39, 'cut')
def a38(c, t):
    q = at(38, 'ten') - .1; c.move(U(t, T(38), T(39)), (900, 620, 1.1), (1040, 640, 1.25)); c.bg('flood19'); c.tint = RN; s1, s2 = at(38, 'sit') - .1, at(38, 'sit', 1) - .1
    c.spr('nb_bags', 0 if t < s1 else 1, 500, G, 780); c.spr('nb_bags', (5 if t < s2 else 3), 1400, G + 10, 800) if t > q else None; c.spr('nb_bags', 2, 960, G - 50, 640, **c.breathe(.014, 5)); rain(c); c.text('5', 500, 200, 180, T(38) + .3, None, col=RED); c.text('10', 1400, 200, 180, q, None, col=RED)
sfx(at(38, 'sit'), 'thud', 1.); sfx(at(38, 'sit', 1), 'thud', 1.)
@scene(39, 40, 'cut', walk=(.92, 0))
def a39(c, t):
    q = at(39, "he's") - .1; c.move(U(t, T(39), T(40)), (760, 600, 1.15), (1160, 600, 1.2)); c.bg('flood19'); c.tint = RN; u = U(t, T(39), T(40)); pic(c, 'props19', 5, 1660, G - 30, 330); c.spr('nb_bags', 3, 330, G - 60, 620); c.walk('sf_bag', lerp(420, 1330, u), G + 10, 830); rain(c); n = int(lerp(20, 140, u)); c.text(f'{n}', 420, 200, 190, T(39), q, col=GRN); c.text('+1  +1  +1', 520, 190, 130, q, None, col=GRN)
    for w, k in (('bag', 0), ('walk', 0), ('bag', 1), ('walk', 1)): z = at(39, w, k + (1 if w == 'walk' else 0) * 0); 
steps(T(39), T(40), .46, .8, 'march'); every(at(39, 'bag'), at(39, "he's"), .75, 'thud', .7)
@scene(40, 41, 'cut', walk=(.92, 0))
def a40(c, t):
    c.move(U(t, T(40), T(41)), (820, 600, 1.05), (1060, 600, 1.1)); c.bg('flood19', tint=(1.1, 1, 1)); c.tint = (.74, .76, .92); u = U(t, T(40), T(41)); pic(c, 'props19', 5, 1640, G - 30, 520); X = lerp(700, 1150, u); b = abs(math.sin(t * 6.8))
    for i, (n, dx, h) in enumerate(((0, -330, 760), (5, -640, 740), (0, -950, 720), (6, -1200, 640))): c.spr('nb_bags', n, X + dx, G - 14 * abs(math.sin(t * 6.8 + i)), h)
    c.walk('sf_bag', X, G + 14, 850); rain(c, 120, .22); c.text('ONE MORE', 520, 190, 150, at(40, 'one') - .1, None, col=GRN, anim='slam')
steps(T(40), T(41), .23, .7, 'march')
@scene(41, 42, 'whip')
def a41(c, t):
    q = at(41, 'water') - .2
    if t < q: c.move(U(t, T(41), q), (960, 560, 1.15), (960, 540, 1.0)); c.bg('dawn19'); c.tint = SUNSET; c.spr('nb_bags', 7, 420, G, 760, sy=1 + .02 * math.sin(t * 14)); c.act('sf_act', [(T(41), 0), (T(41) + .8, 1), (T(41) + 1.4, 5)], 880, G + 10, 800); c.radial(1700, 420, .12, col=(120, 200, 255))
    else: c.move(U(t, q, T(42)), (1500, 560, 1.7), (1400, 600, 1.9)); c.bg('dawn19'); c.text('1 INCH', 700, 260, 190, at(41, 'one') - .1, None, col=YEL, anim='slam')
sfx(T(41), 'crowd:2.4', 1.); sfx(at(41, 'one'), 'slam', .8)
@scene(42, 43, 'cut')
def a42(c, t):
    c.cam(960, 540, 1); z = lerp(1.0, 1.12, U(t, T(42), T(43))); c.cam(960, 540, z); cv2.rectangle(c.cv, (0, 0), (W, H), (92, 74, 70), -1)
    for j in range(0, 14): y = int(c.P(0, j * 90)[1]); cv2.line(c.cv, (0, y), (W, y), (74, 58, 55), 5)
    (x0, y0), (x1, y1) = c.P(520, 130), c.P(1400, 830); x0, y0, x1, y1 = map(int, (x0, y0, x1, y1)); keep = c.cv.copy(); cv2.rectangle(c.cv, (x0, y0), (x1, y1), (120, 190, 250), -1); c.glow(960, 420, 700, (255, 220, 150), .4); c.act('sp_end', [(T(42), 1), (at(42, 'first') - .1, 0)], 960, 1240, 1080, shadow=False); m = np.ones((H, W), np.uint8) * 255; m[y0:y1, x0:x1] = 0; cv2.copyTo(keep, m, c.cv)
    for a, b in (((x0, y0), (x1, y1)),): cv2.rectangle(c.cv, a, b, (235, 240, 245), 34); [cv2.line(c.cv, (int(c.P(x, 0)[0]), y0), (int(c.P(x, 0)[0]), y1), (235, 240, 245), 16) for x in (700, 1220)]; cv2.rectangle(c.cv, (x0 - 60, y1), (x1 + 60, y1 + 50), (215, 222, 230), -1)
    c.text('NOT LAUGHING', 960, 70, 90, at(42, 'not') - .1, None, col=YEL)
sfx(T(42), 'low', .8)
# ================= DEC 31 =================
@scene(43, 44, 'whip')
def z43(c, t):
    q, q2 = at(43, 'eleven') - .1, at(43, 'two') - .3
    if q < t < q2: c.move(U(t, q, q2), (960, 540, 1.0), (960, 540, 1.15)); c.bg('nye19', blur=20, dark=.4); c.shadow(960, 900, 500); pic(c, 'props19', 3, 960, 860, 640); c.text('11:59', 960, 130, 130, q, None, col=YEL)
    else: c.move(U(t, T(43), T(44)), (960, 560, 1.0), (920, 560, 1.2)); c.bg('nye19'); mirror2(c, t, [(T(43), 0)], [(T(43), 0)]) if t > q2 else c.text('DECEMBER 31', 960, 420, 190, T(43) + .1, None, col=YEL, anim='slam')
sfx(T(43) + .2, 'gong', .8); sfx(at(43, 'eleven'), 'clock', 1.)
@scene(44, 45, 'cut')
def z44(c, t):
    split(c, lambda c: (c.cam(960, 380, 1.9), c.bg('nye19', blur=4, tint=RED_T), c.act('sp_end', [(T(44), 1)], 715, G + 10, 860)), lambda c: (c.cam(960, 380, 1.9), c.bg('nye19', blur=4), c.act('sf_act', [(T(44), 0)], 1205, G + 10, 860))); c.text('SAME FACE', 960, 820, 120, T(44) + .1, None, col=YEL)
sfx(T(44) + .1, 'pop', .8)
@scene(45, 46, 'cut')
def z45(c, t):
    q = at(45, 'what') - .1
    if t < q: c.move(U(t, T(45), q), (940, 560, 1.15), (800, 540, 1.3)); c.bg('nye19'); mirror2(c, t, [(T(45), 0), (T(45) + .9, 1)], [(T(45), 0)])
    else: c.move(U(t, q, T(46)), (580, 450, 1.55), (580, 420, 1.75)); c.bg('nye19', blur=4); c.act('sp_end', [(q, 2)], 560, G + 10, 840); say(c, "WHAT DID YOU DO\nTHAT I DIDN'T?", 1330, 290, q + .1, None, col=(200, 30, 45))
@scene(46, 47, 'cut')
def z46(c, t):
    q, q2 = at(46, 'nothing') - .1, at(46, 'just') - .3; c.move(U(t, T(46), T(47)), (1300, 470, 1.4), (1320, 420, 1.7)); c.bg('nye19', blur=4); c.act('sf_act', [(T(46), 0), (q, 2), (q2, 3), (at(46, 'bad') - .1, 4)], 1340, G + 10, 840); say(c, 'NOTHING SPECIAL.', 620, 260, q, q2); say(c, 'I JUST DID IT ON\nTHE BAD DAYS TOO.', 620, 280, q2, None)
sfx(at(46, 'bad'), 'reveal', .8)
@scene(47, 48, 'cut')
def z47(c, t):
    q = at(47, 'so') - .1; c.move(U(t, T(47), T(48)), (580, 520, 1.4), (580, 420, 1.8)); c.bg('nye19', blur=4, dark=.12); c.act('sp_end', [(T(47), 0), (T(47) + 1.2, 3), (q, 1), (q + .4, 2)], 560, G + 10, 840); say(c, "SO IT'S TOO LATE\nFOR ME?", 1330, 290, q + .1, None, col=(200, 30, 45))
sfx(T(47) + .3, 'clock', .7)
@scene(48, 50, 'cut')
def z48(c, t):
    q, q2, q3 = at(48, 'ten') - .1, at(48, 'and') - .1, T(49)
    if t < q: c.move(U(t, T(48), q), (1300, 480, 1.4), (1300, 440, 1.55)); c.bg('nye19', blur=4); c.act('sf_act', [(T(48), 4)], 1340, G + 10, 840)
    elif t < q2: c.move(U(t, q, q2), (960, 540, 1.0), (960, 540, 1.2)); c.bg('nye19', blur=20, dark=.4); pic(c, 'props19', 3, 960, 860, 640); c.text('10 SECONDS', 960, 130, 130, q, None, col=YEL)
    else: c.move(U(t, q2, T(50)), (960, 540, 1.1), (960, 540, 1.25)); c.bg('nye19'); mirror2(c, t, [(q2, 1), (q3 + .4, 5), (at(49, 'january') - .1, 4), (at(49, 'again') - .1, 6)], [(q2, 5), (q3, 0), (q3 + .3, 6), (at(49, 'again') - .1, 5)]); n = 10 - int((t - q2) * 2.4); (c.text(str(max(1, n)), 960, 260, 260, None, None, col=YEL) if t < at(49, 'january') - .1 else c.text('JANUARY 1.\nAGAIN.', 960, 230, 150, at(49, 'january') - .1, None, col=GRN, anim='slam'))
every(at(48, 'ten'), at(49, 'january'), .42, 'knock', .6); sfx(at(49, 'january') - .1, 'gong', 1.); sfx(at(49, 'january'), 'firework', 1.)
_mr = at(50, 'and') - .15
@scene(50, 51, 'whip')
def z50(c, t):
    if t < _mr:
        c.move(U(t, T(50), _mr), (960, 700, 1.05), (960, 700, 1.25)); c.bg('nye19'); push(c, 'sp_push', 560, G - 60, 400, T(50), .95); push(c, 'sf_push', 1290, G + 20, 420, T(50), .8); confetti(c, T(50)); c.text('10 BAD ONES', 960, 170, 130, at(50, 'ten') - .1, None, col=YEL)
    else:   # the mirror of the background: its glass is at 742..938 x 330..745
        u = U(t, _mr, T(51)); c.move(u, (860, 560, 1.4), (840, 520, 2.1)); c.bg('nye19'); keep = c.cv.copy(); k = U(t, _mr + .5, _mr + .9)
        c.spr('sf_act', 0, 840, 745, 330, shadow=False, alpha=.95, tint=(.85, .82, .95)); m = np.full((H, W), 255, np.uint8); (x0, y0), (x1, y1) = c.P(748, 330), c.P(930, 742); cv2.rectangle(m, (int(x0), int(y0)), (int(x1), int(y1)), 0, -1); cv2.copyTo(keep, m, c.cv); c.glow(840, 540, 340, (255, 220, 150), .35 + .2 * math.sin(t * 4)); confetti(c, T(50))
        c.text('ONLY ONE.', 1400, 260, 130, at(50, 'one', 0) - .1, None, col=YEL)
for _j in range(5): sfx(T(50) + .3 + _j * .7, 'firework', .5)
pushfx(T(50), _mr, .8); sfx(_mr + .2, 'magic', .9)
# ================= HONEST =================
@scene(51, 52, 'whip')
def e51(c, t):
    q = at(51, 'but') - .1; c.bg('room19'); c.tint = WARM
    if t < q: c.move(U(t, T(51), q), (960, 540, 1.1), (960, 500, 1.3)); c.bg('room19'); c.act('sf_act', [(T(51), 0), (at(51, 'nobody') - .1, 2), (at(51, 'midnight') - .1, 3)], 1140, G, 840); c.text('HONEST\nPART', 480, 300, 140, at(51, 'honest') - .05, None, col=YEL)
    else: split(c, lambda c: (c.cam(960, 560, 1.2), c.bg('gym19', tint=RED_T), c.act('sp_gym', [(q, 7)], 640, G, 840)), lambda c: (c.cam(960, 560, 1.2), c.bg('room19'), c.act('sf_act', [(q, 0), (at(51, 'wakes') - .1, 6)], 1300, G, 840)), x=lerp(960, 420, ease(U(t, at(51, 'which') - .1, at(51, 'wakes') + .3)))); c.text('YOU CHOOSE', 1130, 800, 120, at(51, 'choose') - .1, None, col=GRN)
sfx(at(51, 'honest'), 'pop', .9); sfx(at(51, 'which'), 'whoosh', .7)
@scene(52, 53, 'cut')
def e52(c, t):
    q = at(52, 'nine') - .1; c.cam(960, 540, 1); c.bg('gym19', blur=26, dark=.55); n = 9
    for i in range(100):
        X, Y = 430 + (i % 20) * 56, 420 + (i // 20) * 108; on = i < 9 and t > q + i * .05; kx = U(t, T(52) + i * .008, T(52) + i * .008 + .15)
        if kx <= 0: continue
        col = (110, 255, 90) if on else ((96, 92, 96) if t > q else (235, 235, 235)); cv2.circle(c.cv, (X, Y - 28), int(13 * kx), col, -1, cv2.LINE_AA); cv2.ellipse(c.cv, (X, Y + 16), (int(19 * kx), int(27 * kx)), 0, 180, 360, col, -1, cv2.LINE_AA); cv2.rectangle(c.cv, (X - int(19 * kx), Y + 15), (X + int(19 * kx), Y + 34), col, -1)
    c.text('9%', 960, 200, 230, q, None, col=GRN, anim='slam')
sfx(at(52, 'nine'), 'slam', 1.); every(at(52, 'nine') + .1, at(52, 'nine') + .6, .05, 'click', .5)
@scene(53, 54, 'cut')
def e53(c, t):
    q = at(53, 'but') - .1; c.move(U(t, T(53), T(54)), (960, 700, 1.1), (960, 690, 1.35)); c.bg('sidespring'); c.tint = WARM; push(c, 'sf_push', 960, G, 470, T(53), .8); c.text('SUPERHERO', 960, 200, 120, at(53, 'superhero') - .1, q, col=RED); (cv2.line(c.cv, (600, 205), (600 + int(720 * out3(U(t, q - .5, q - .3))), 205), (64, 52, 255), 16, cv2.LINE_AA) if q - .5 < t < q else None); c.text("DOESN'T STOP", 960, 200, 140, at(53, "doesn't") - .1, None, col=GRN, anim='slam')
pushfx(T(53), T(54), .8); sfx(at(53, "doesn't"), 'slam', .9)
@scene(54, 55, 'cut')
def e54(c, t):
    q, q2 = at(54, 'worst') - .3, at(54, 'two') - .1; c.move(U(t, T(54), T(55)), (960, 560, 1.1), (960, 520, 1.3)); 
    c.bg('room19'); 
    if t < q: c.act('sn_act', [(T(54), 4)], 960, G, 820); c.text('SO SMALL', 1440, 300, 110, at(54, 'small') - .1, None, col=YEL)
    elif t < q2: c.act('sn_sick', [(q, 0), (q + .6, 2)], 960, G, 820); c.text('WORST DAY:\nSTILL OK', 1440, 300, 100, q, None, col=GRN)
    else: c.act('sf_act', [(q2, 4), (at(54, 'really') - .1, 7)], 760, G, 840); c.text('2 MINUTES', 1330, 330, 150, q2, None, col=YEL, anim='slam')
words_sfx(54, ['small', 'worst']); sfx(at(54, 'two'), 'slam', .9)
@scene(55, 56, 'cut')
def e55(c, t):
    a, b = at(55, 'after') - .1, at(55, 'after', 1) - .1; c.move(U(t, T(55), T(56)), (960, 560, 1.1), (960, 520, 1.3)); c.bg('room19'); c.tint = WARM
    if t < a: c.act('sn_act', [(T(55), 6), (T(55) + .8, 4)], 960, G, 820); c.text('OLD HABIT\n+ NEW HABIT', 1440, 300, 90, at(55, 'something') - .1, None, col=YEL)
    else: c.act('sn_act', [(a, 1), (b, 2)], 700, G, 820); c.text('COFFEE', 1330, 260, 110, a, None); c.text('TEETH', 1330, 420, 110, b, None); c.text('+ 10 PUSH-UPS', 1330, 600, 96, b + .5, None, col=GRN)
words_sfx(55, ['something', 'coffee', 'brushing'])
@scene(56, 57, 'cut')
def e56(c, t):
    q = at(56, 'never') - .1; c.shake(q + .1, 18, .4); c.move(U(t, T(56), T(57)), (960, 560, 1.1), (960, 520, 1.3)); c.bg('room19', dark=.1); c.act('sf_act', [(T(56), 3), (at(56, 'because') - .1, 2), (at(56, 'remember') - .1, 7), (q, 0)], 620, G, 840); c.text('X', 1330, 330, 260, at(56, 'miss') - .1, q, col=RED); c.text('NEVER MISS', 1330, 270, 120, q, None, anim='slam'); c.text('TWICE', 1330, 440, 210, at(56, 'twice') - .05, None, col=YEL, anim='slam')
sfx(at(56, 'miss'), 'thud', .9); sfx(at(56, 'never') - .1, 'slam', .9); sfx(at(56, 'twice'), 'boom', 1.)
@scene(57, 58, 'cut')
def e57(c, t):
    q = at(57, 'almost') - .1
    if t < q: c.move(U(t, T(57), q), (960, 540, 1.05), (960, 540, 1.2)); c.bg('nye19'); c.act('sp_gym', loop(T(57), q, [0, 6, 7, 1], .6), 960, G + 10, 820); confetti(c, T(57) - 1); c.text('JANUARY 1', 420, 280, 110, at(57, 'january') - .1, None, col=YEL)
    else: c.move(U(t, q, T(58)), (960, 700, 1.15), (960, 700, 1.35)); c.bg('room19', tint=(.6, .64, .88)); c.tint = (.8, .82, .96); push(c, 'sn_push', 960, G, 460, q, .85); c.text('JANUARY 9', 960, 180, 130, at(57, 'january', 1) - .1, None, col=GRN)
words_sfx(57, ['everybody', 'almost']); pushfx(at(57, 'almost'), T(58), .85)
_sb = at(58, 'then') - .1
@scene(58, 59, 'whip')
def e58(c, t):
    c.move(U(t, T(58), DUR), (960, 580, 1.05), (960, 560, 1.15)); c.bg('sidespring'); c.tint = WARM; c.fall('leaf', 26); e = at(58, 'sprinter') - .1; c.act('sf_act', [(T(58), 0), (at(58, "what's") - .1, 3), (_sb, 4), (e, 6), (E_(58) + .3, 5), (E_(58) + 1.2, 0)], 480, G, 820); c.act('sp_end', [(T(58), 1), (at(58, "what's") - .1, 5), (e, 4), (E_(58) + .3, 6), (E_(58) + 1.4, 4)], 860, G, 800)
    c.text('WHAT ARE YOUR\n10 PUSH-UPS?', 1420, 260, 100, at(58, "what's") - .1, _sb, col=YEL); c.text('SEE YOU\nDECEMBER 31', 1420, 260, 110, _sb + .4, None, col=GRN); c.text('SUBSCRIBE', 1420, 560, 104, _sb + .8, None, box=(225, 30, 40))
sfx(at(58, "what's"), 'pop', .9); sfx(_sb + .4, 'pop', .8); sfx(_sb + .8, 'pop', 1.)
PADS = [(T(43), T(48) - T(43), [57, 60, 64, 69], .05)]
MUSIC = [(0, T(5), 112, 'am', 'mystery'), (T(5), T(12), 118, 'maj', 'warm'), (T(12), T(18), 124, 'maj', 'warm'), (T(18), T(20), 84, 'am', 'sad'), (T(20), T(21), 118, 'maj', 'warm'), (T(21), T(25), 88, 'am', 'sad'), (T(25), T(28), 122, 'am', 'build'), (T(28), T(37), 126, 'maj', 'up'),
         (T(37), T(39), 128, 'am', 'mystery'), (T(39), T(41), 132, 'am', 'build'), (T(41), T(42), 120, 'maj', 'epic'), (T(42), T(49), 80, 'maj', 'love'), (T(49), T(51), 124, 'maj', 'epic'), (T(51), DUR - 2.4, 122, 'maj', 'up')]
if __name__ == '__main__': main()
