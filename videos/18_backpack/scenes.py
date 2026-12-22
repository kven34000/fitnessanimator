# NeonFit 18 - scenes. One function per beat; T(i) = start of phrase i, at(i,'word') = moment the word is spoken.
import sys, os, math, random, re
VD = '/home/claude/fitnessanimator/videos/18_backpack'; os.environ['VDIR'] = VD
sys.path.insert(0, '/home/claude/fitnessanimator/videos/_story'); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_batch5')
import story as K
from story import *
import vo_align5 as VA
F_HAND = f'{K.ROOT}/engine/fonts/PatrickHand.ttf'
K.ANCH.update(lift='heel', armwrestle='mid', props9='mid', misc18='mid', props5='mid', props6='mid', grandpa2='feet', grandpa='feet', crowd='feet', gplift='right', driverlift='heel', gpwrite='feet', gpsew='feet', gpheart='feet', adultsnap='feet', adultread='feet', adulttalk='feet', adultjump='torso', boyshrug='feet', teenthrow='feet', teenshout='feet', teenshrug='feet', boycheer='feet', crowdgasp='mid')
K.REFH.update(crowdgasp=514, boycheer=848)
K.REFH.update(teenrun=850, crowd=850, props9=1000, misc18=1000, armwrestle=1000, props5=1000, props6=1000, adult=860, lift=890, teen=850, boy=850, gplift=841, driverlift=640, gpwrite=843, gpsew=1010, gpheart=863, adultsnap=867, adultread=872, adulttalk=873, adultjump=850, boyshrug=853, teenthrow=835, teenshout=843, teenshrug=845, teenrun2=850)
TW2 = [0, 1, 2, 2, 8, 5, 6, 7]; AW2 = [0, 1, 2, 2, 3, 3, 6, 7]; AW3 = [0, 5, 2, 3, 4, 5, 6, 7]
def loop(t0, t1, frames, dt): return [(t0 + j * dt, frames[j % len(frames)]) for j in range(int((t1 - t0) / dt) + 1)]
SG = VA.SG; WORDS = VA.WORDS; NP = len(SG); TAIL = 6.5; DUR = SG[-1][1] + TAIL
T = lambda i: 0.0 if i == 0 else (SG[i][0] - 0.12 if i < NP else DUR)
E_ = lambda i: SG[i][1]
_nm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
PW = [[] for _ in range(NP)]
_k = 0
for _i, (_, _s) in enumerate(VA.SEG):
    for _w in _s.split(): PW[_i].append(WORDS[_k]); _k += 1
def at(i, w, n=0):
    m = [x for x in PW[i] if _nm(x[0]).startswith(w)]
    if not m: raise KeyError((i, w, [x[0] for x in PW[i]]))
    return m[min(n, len(m) - 1)][1]
SFX = []; SC = []
def sfx(t, name, g=1.0): SFX.append((t, name, g))
def scene(a, b, wipe=None):
    """scene from phrase a up to the start of phrase b (floats = absolute seconds)"""
    def deco(fn):
        t0 = T(a) if isinstance(a, int) else a; t1 = T(b) if isinstance(b, int) else b
        SC.append((t0, t1, fn, wipe)); 
        if wipe == 'whip': sfx(t0 - 0.12, 'whoosh', 0.7)
        elif wipe == 'cut': sfx(t0, 'tick', 0.5)
        return fn
    return deco
U = lambda t, a, b: clamp((t - a) / max(1e-6, b - a))
WARM, SUNSET, NIGHT, COLD, NOON = (1.04, .97, .88), (1.08, .9, .76), (.62, .66, .9), (.74, .82, 1.06), (1.02, 1.0, .97)
KD = dict(tint=(.92, .88, .86), dark=.05)
G = 1010   # ground line
def steps(t0, t1, dt=0.42, g=0.5, name='step'):
    t = t0
    while t < t1: sfx(t, name, g); t += dt
# ---------- HUD ----------
def fmt(n): return f'{int(round(n)):,}'
HUDK = [(T(11), 1), (T(12), 1), (at(12, 'pebbles'), 365), (T(18), 365), (T(18) + 1.0, 1095), (T(24), 1095), (T(24) + 1.0, 1825), (T(35), 1825), (T(35) + 1.0, 2920), (T(44), 2920), (at(44, 'pebbles'), 3650), (T(57), 3650)]
def hudval(t):
    for (a, x), (b, y) in zip(HUDK, HUDK[1:]):
        if a <= t < b: return lerp(x, y, out3((t - a) / (b - a))) if x != y else x
    return HUDK[-1][1]
def hud(c, t, n, a=1.0, x=1920 - 610, y=40):
    w, h = 570, 116; lay = c.cv[y:y + h, x:x + w].copy(); cv2.rectangle(lay, (0, 0), (w, h), (22, 14, 16), -1); cv2.addWeighted(lay, .72 * a, c.cv[y:y + h, x:x + w], 1 - .72 * a, 0, dst=c.cv[y:y + h, x:x + w])
    cv2.rectangle(c.cv, (x, y), (x + 8, y + h), (64, 52, 255), -1)
    c.fr(sheet('props9').fr[1], x + 62, y + 78, .5, alpha=a, world=False)
    c.fr(text_fr(fmt(n), 58, WHT, 5, F_TITLE, None), x + 212, y + 58, 1, alpha=a, world=False); lb = n * 10 / 453.6
    c.fr(text_fr((f'{lb:.0f} LB' if lb >= 1 else '0 LB'), 58, YEL, 5, F_TITLE, None), x + 442, y + 58, 1, alpha=a, world=False)
HUD_ON = [(T(11) + .3, T(13)), (T(18), T(19)), (T(24), T(25)), (T(35), T(36)), (T(44), T(45))]
def yearcard(c, t, t0, yr, sub):
    if not t0 <= t < t0 + 1.9: return
    k = U(t, t0, t0 + .22); q = U(t, t0 + 1.6, t0 + 1.9)
    band = int(300 * out3(k) * (1 - in2(q)))
    if band > 4:
        y = 400; r = c.cv[y - band // 2:y + band // 2]; cv2.convertScaleAbs(r, dst=r, alpha=.28)
        cv2.line(c.cv, (0, y - band // 2), (W, y - band // 2), (64, 52, 255), 6); cv2.line(c.cv, (0, y + band // 2), (W, y + band // 2), (64, 52, 255), 6)
    c.text(yr, lerp(520, 570, U(t, t0, t0 + 1.9)), 400, 190, t0 + .05, t0 + 1.75, anim='slam'); c.text(sub, lerp(1400, 1350, U(t, t0, t0 + 1.9)), 405, 104, t0 + .3, t0 + 1.75, col=YEL)
for _t in (T(12), T(18), T(24), T(35), T(44)): sfx(_t + .18, 'slam', 1.0)

# ================= A. HOOK =================
_h0, _h1 = 0.0, T(1)
@scene(0, 1)
def s0(c, t):
    u = t / _h1; n = 1 + 3649 * u ** 1.7; X = lerp(330, 1440, u); c.cam(lerp(700, 1220, ease(u)), 640, lerp(1.45, 1.25, u))
    st = 0 if u < .3 else 1 if u < .62 else 2; b0 = [0, .3, .62][st] * _h1
    beat = .42; ph = (t % beat); 
    if st: c.oy += (6 if st == 1 else 13) * math.exp(-ph * 14) * math.sin(ph * 60)
    c.bg('sidehill'); c.tint = WARM
    nm, h = [('boywalk', 430), ('teenwalk2', 560), ('adultwalk2', 690)][st]
    c.walk(nm, X, G - 40, h * (1 + .12 * math.exp(-(t - b0) * 9) if t > b0 and st else 1), stride=.36, seq=[None, TW2, AW2][st])
    if st == 2: c.dust(math.floor(t / beat) * beat, X + 30, G - 40, 12, 60, .5)
    c.fall('leaf', 26); c.flash(b0 if st else -9, .16, a=.55)
    hud(c, t, n)
    c.text('+1 PEBBLE\nEVERY DAY', 430, 250, 104, at(0, 'every'), _h1, col=YEL)
steps(.1, _h1 * .3, .42, .25); steps(_h1 * .3, _h1 * .62, .42, .5); steps(_h1 * .62, _h1, .42, 1.0, 'thud')
for _x in (.3, .62): sfx(_h1 * _x, 'whoosh', .8)
@scene(1, 2, 'cut')
def s1(c, t):
    c.move(U(t, T(1), T(2)), (960, 540, 1.0), (960, 540, 1.12)); c.bg('kitchenday', blur=26, dark=.25)
    t0 = T(1) + .22; y = lerp(-200, 560, U(t, t0 - .1, t0 + .35) ** 2) if t < t0 + .35 else 560 - 60 * abs(math.sin((t - t0 - .35) * 9)) * math.exp(-(t - t0 - .35) * 5)
    p = sheet('props9').fr[1]; t2 = at(1, 'smaller'); q = ease(U(t, t2 - .1, t2 + .3)); x = lerp(960, 700, q)
    c.glow(x, y, 420, (255, 230, 170), .35); c.fr(p, x, y + 140, lerp(3.1, 2.1, q), rot=6 * math.sin(t * 1.5))
    if q > 0: coin(c, lerp(2100, 1230, q), 560, 230)
    c.text('+1 A DAY', 960, 260, 130, at(1, 'one') - .05, t2 - .1, col=YEL); c.text('10 GRAMS', 700, 300, 70, t2 + .5, None); c.fall('mote', 24)
sfx(T(1) + .57, 'pebble', 1.3); sfx(at(1, 'one'), 'pop', .8); sfx(at(1, 'smaller') + .2, 'coin', .7)
def coin(c, x, y, r):
    x, y = c.P(x, y); r *= c.z; x, y = int(x), int(y)
    cv2.circle(c.cv, (x + 8, y + 14), int(r), (20, 20, 30), -1, cv2.LINE_AA); cv2.circle(c.cv, (x, y), int(r), (12, 10, 14), -1, cv2.LINE_AA)
    cv2.circle(c.cv, (x, y), int(r * .96), (70, 175, 240), -1, cv2.LINE_AA); cv2.circle(c.cv, (x, y), int(r * .8), (40, 135, 205), max(4, int(r * .05)), cv2.LINE_AA); cv2.circle(c.cv, (x, y), int(r * .74), (90, 195, 250), -1, cv2.LINE_AA)
    pts = np.array([[x + r * .46 * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), y - r * .46 * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5)] for i in range(10)], np.int32); cv2.fillPoly(c.cv, [pts], (40, 135, 205), cv2.LINE_AA)
@scene(2, 3, 'cut')
def s2(c, t):
    u = U(t, T(2), T(3)); c.move(u, (820, 600, 1.35), (1000, 600, 1.5)); c.bg('school'); c.tint = NOON; tt = at(2, 'school') - .25
    if t < tt: c.walk('teenwalk2', lerp(560, 1010, U(t, T(2), tt)), G - 20, 640, stride=.36, seq=TW2)
    else:
        c.spr('teenwalk2', 2, 1010, G - 20, 640, **c.breathe(.012, 5)); c.text('?', 1230, 430, 150, tt + .1, None, col=YEL, world=True)
steps(T(2), at(2, 'school') - .3, .4, .4)
_br = at(3, 'breaks')
@scene(3, 4, 'cut')
def s3(c, t):
    if t < _br:
        c.move(U(t, T(3), _br), (960, 560, 1.15), (960, 430, 1.75)); c.bg('ditch'); c.tint = SUNSET; c.act('adultsnap', [(T(3), 0), (_br - .12, 1)], 960, G - 20, 760)
    else:
        q = U(t, _br + .28, _br + .56); c.shake(_br + .56, 34, .6); c.cam(960, 640, lerp(1.35, 1.2, U(t, _br, T(4)))); c.bg('ditch'); c.tint = SUNSET
        by = lerp(620, G + 10, q * q)
        if t > _br + .28: c.shadow(1200, G - 6, 420 * q + 9); c.fr(sheet('props9').fr[4], lerp(990, 1200, q), by, .78, rot=lerp(-30, 0, q))
        c.act('adultsnap', [(_br, 1), (_br + .1, 2), (_br + .3, 4), (_br + .8, 5), (_br + 1.5, 6), (_br + 2.6, 7)], 760, G - 20, 760)
        c.dust(_br + .56, 1200, G - 10, 26, 120, .9)
        c.flash(_br, .25)
sfx(_br - .02, 'snap', 1.2); sfx(_br + .56, 'boom', 1.2)
CARW, CARH = 853, 430
def car(c, px, y, ang, h=CARH):
    """small car, front to the left, turning around its rear wheel at (px, y)"""
    f = sheet('props9').fr[5]; ox, oy = f.ax, f.ay; f.ax, f.ay = f.w * .195, f.h * .97
    c.shadow(px - .3 * h, y, h * 1.9); c.fr(f, px, y, h / f.h, rot=ang, flip=True); f.ax, f.ay = ox, oy
HX, HY = [185, 189, 178, 180, 155, 130, 104, 101], [124, 135, 178, 218, 238, 277, 326, 337]   # hands of every lift phase, from the heel
def liftman(c, u, x=640, y=G - 95, h=800):
    """u 0..1 = squat .. standing; the bumper is glued to the hands, so the angle of the car follows them"""
    q = clamp(u) * 7; i = int(round(q)); j = min(7, int(q)); k = q - j; e = min(7, j + 1); hx, hy = lerp(HX[j], HX[e], k), lerp(HY[j], HY[e], k); L0, b = CARW * .775, 100
    a = math.asin(clamp((hy - 26) / math.hypot(L0, b), 0, .9)) - math.atan2(b, L0); a = max(0, a); px = x + hx + L0 * math.cos(a) - b * math.sin(a) - 26
    car(c, px, y, math.degrees(a)); c.spr('lift', i, x, y, h, **c.breathe(.004)); return px
_cr = at(4, 'pick')
@scene(4, 5, 'whip')
def s4(c, t):
    u = U(t, _cr - .3, at(4, 'car') + .25); c.shake(at(4, 'car') + .1, 26, .5); c.move(U(t, T(4), T(5)), (1000, 640, 1.12), (1060, 600, 1.0)); c.bg('ditch', dark=.05); c.tint = SUNSET
    if 0 < u < 1: c.tremble(3)
    liftman(c, ease(u), 560)
    if u >= 1: c.radial(1000, 600, .16, 40, 620)
    c.flash(at(4, 'car') + .1, .22, a=.7)
sfx(_cr - .3, 'riser', .8); sfx(at(4, 'car') + .1, 'boom', 1.3)
@scene(5, 6, 'cut')
def s5(c, t):
    u = U(t, T(5), T(6)); c.move(u, (960, 540, 1.1), (830, 430, 1.7)); c.bg('kitchennight', dark=.3); c.glow(960, 250, 700, (255, 200, 110), .3)
    c.spr('grandpa', 4, 900, G, 820, tint=(.05, .05, .09)); hx, hy = 725, 370; c.glow(hx, hy, 70 + 8 * math.sin(t * 6), (255, 255, 255), .75); c.fr(sheet('props9').fr[1], hx, hy + 12, .22)
    c.text('WHO?', 1450, 330, 170, at(5, 'who'), None, col=RED, world=False); c.text('WHY?', 1480, 530, 170, at(5, 'why'), None, col=YEL, world=False)
sfx(T(5), 'low', .9)
# ================= B. DAY ONE =================
_t1 = at(6, 'lost')
@scene(6, 7, 'whip')
def s6(c, t):
    lose = at(6, 'cousin') - .1; c.shake(lose, 22, .4); c.move(U(t, T(6), T(7)), (900, 640, 1.15), (960, 560, 1.45)); c.bg('kitchenday', **KD); c.tint = WARM
    if t < _t1 - .1:
        c.cam(960, 560, 1.3); c.bg('kitchenday', **KD); c.act('boyshrug', [(T(6), 0), (at(6, "you're"), 2), (at(6, 'skinny') - .1, 1)], 960, G, 640); c.text('10 YEARS OLD', 1420, 380, 84, at(6, "you're"), None, world=False); c.text('SKINNY', 1420, 500, 84, at(6, 'skinny'), None, col=YEL, world=False)
        c.text('DAY 1', 400, 300, 170, T(6) + .05, None, anim='slam')
    else:
        i = 0 if t < lose - .7 else 1 if t < lose else 2; x = 960 + (3 * math.sin(t * 50) if i < 2 else 0); c.spr('armwrestle', i, x, G + 10, 880, shadow=False)
        if i == 2: c.text('LOST', 1560, 230, 180, lose, None, col=RED, anim='slam', world=False, rot=-5)
sfx(T(6) + .15, 'slam', .9); sfx(at(6, 'cousin') - .1, 'thud', 1.2)
@scene(7, 8, 'cut')
def s7(c, t):
    c.move(U(t, T(7), T(8)), (960, 480, 1.3), (960, 400, 1.75)); c.bg('kitchenday', blur=5, **KD); c.tint = WARM; c.act('gpwrite' if t > at(7, "didn't") else 'grandpa', [(T(7), 0)], 960, G + 60, 860)
@scene(8, 9, 'cut')
def s8(c, t):
    q = at(8, 'wear') - .15
    if t < q:
        c.move(U(t, T(8), q), (1000, 560, 1.2), (980, 560, 1.4)); c.bg('kitchenday', **KD); c.tint = WARM; c.act('gpsew', loop(T(8), q, [0, 1, 2, 3, 4, 1, 2, 5], .34), 980, G, 900)
    else:
        c.move(U(t, q, T(9)), (900, 470, 1.35), (860, 430, 1.55)); c.bg('kitchenday', blur=5, **KD); c.tint = WARM; c.act('gpheart' if q + .3 < t < at(8, 'matter') - .3 else 'grandpa', [(q, 1)] if t < q + .3 or t >= at(8, 'matter') - .3 else [(q + .3, 3), (at(8, 'every') - .1, 4)], 770, G + 30, 860)
        c.text('WEAR IT', 1450, 300, 120, at(8, 'wear'), None, world=False); c.text('EVERY DAY', 1450, 450, 120, at(8, 'every'), None, col=YEL, world=False); c.text('NO MATTER WHAT', 1450, 570, 76, at(8, 'matter') - .15, None, world=False)
for _w in ('wear', 'every', 'matter'): sfx(at(8, _w), 'pop', .8)
@scene(9, 10, 'cut')
def s9(c, t):
    q = at(9, 'walk') - .1
    if t < q: c.pan = 0; c.cam(960, 600, 1.4); c.bg('kitchenday', **KD); c.tint = WARM; c.act('boyshrug', [(T(9), 2), (T(9) + .16, 3), (T(9) + .3, 4), (q - .2, 5), (q - .08, 6)], 960, G, 620)
    else: u = U(t, q, T(10)); c.move(u, (700, 640, 1.3), (900, 640, 1.3)); c.bg('sidetown'); c.walk('boywalk', lerp(480, 960, u), G - 10, 560, stride=.36)
steps(at(9, 'walk'), T(10), .32, .4)
@scene(10, 11, 'cut')
def s10(c, t):
    q = at(10, 'secret'); c.move(U(t, T(10), T(11)), (960, 520, 1.05), (960, 700, 1.75)); c.bg('town', blur=18, dark=.35); f = sheet('props9').fr[0]
    c.glow(960, 560, 700, (255, 120, 90), .28); c.shadow(960, 1000, 640); c.fr(f, 960, 1010, 1.25)
    if t > q:
        a = clamp((t - q) / .3); (x0, y0), (x1, y1) = c.P(740, 880), c.P(1180, 985); lay = c.cv.copy(); cv2.rectangle(lay, (int(x0), int(y0)), (int(x1), int(y1)), (120, 235, 255), -1); cv2.addWeighted(lay, .35 * a, c.cv, 1 - .35 * a, 0, dst=c.cv)
        n = 26; per = [(lerp(x0, x1, i / n), y0) for i in range(n)] + [(x1, lerp(y0, y1, i / 8)) for i in range(8)] + [(lerp(x1, x0, i / n), y1) for i in range(n)] + [(x0, lerp(y1, y0, i / 8)) for i in range(8)]
        for i in range(0, len(per) - 1, 2): cv2.line(c.cv, tuple(map(int, per[i])), tuple(map(int, per[i + 1])), (40, 214, 255), 7, cv2.LINE_AA)
        c.text('SECRET POCKET', 960, 180, 110, q, None, col=YEL, world=False)
sfx(at(10, 'secret'), 'reveal', .9)
@scene(11, 12, 'cut')
def s11(c, t):
    q = at(11, 'notebook') - .5
    if t < q:
        c.move(U(t, T(11), q), (960, 560, 1.25), (960, 600, 1.75)); c.bg('kitchenday', blur=4, **KD); c.tint = WARM; c.act('gpsew', [(T(11), 6), (at(11, 'pebble') + .05, 7)], 960, G + 60, 900)
        k = U(t, at(11, 'pebble') + .05, at(11, 'pebble') + .4)
        if 0 < k < 1: c.fr(sheet('props9').fr[1], 1035, lerp(545, 640, k * k), .26, alpha=1 - U(k, .85, 1))
    else:
        c.move(U(t, q, T(12)), (960, 560, 1.05), (960, 540, 1.25)); c.bg('kitchenday', blur=22, dark=.3); f = sheet('misc18').fr[7]; c.shadow(960, 950, 900); c.fr(f, 960, 900, 2.0, rot=-2)
        c.text('Day 1.', 690, 420, 110, at(11, 'writes'), None, col=(40, 40, 70), stroke=0, f=F_HAND, anim='fade', world=True, rot=-2); c.text('1', 1240, 520, 330, at(11, 'one', 1), None, col=(190, 30, 40), stroke=0, f=F_HAND, world=True, rot=-2)
sfx(at(11, 'pebble') + .4, 'pebble', 1.3); sfx(at(11, 'writes'), 'scribble', .8); sfx(at(11, 'one', 1), 'scribble', .9)
# ================= C. YEAR ONE =================
@scene(12, 13, 'whip')
def s12(c, t):
    u = U(t, T(12), T(13)); c.move(u, (620, 640, 1.3), (1080, 640, 1.3)); c.bg('sidehill'); c.tint = WARM; c.walk('boywalk', lerp(380, 1180, u), G - 30, 540, stride=.36); c.fall('leaf', 34)
    yearcard(c, t, T(12), 'YEAR 1', '365 PEBBLES')
steps(T(12), T(13), .36, .35)
@scene(13, 14, 'cut')
def s13(c, t):
    q = at(13, 'because') - .1
    if t < q: c.move(U(t, T(13), q), (960, 520, 1.3), (960, 470, 1.5)); c.bg('town', blur=4); c.act('boyshrug', [(T(13), 1), (T(13) + .7, 2), (at(13, 'feel') - .1, 3), (at(13, 'feel') + .1, 4)], 960, G, 720); c.text('?', 1190, 330, 200, T(13) + .3, None, col=YEL, world=True, rot=10 * math.sin(t * 3))
    else:   # the brain as a detector: big jump = alarm, small steps = nothing
        c.cam(960, 540, 1); c.bg('town', blur=30, dark=.62); u = U(t, q + .1, T(14) - .3); x0, x1, yb = 300, 1620, 760
        cv2.line(c.cv, (x0, yb), (x1, yb), (255, 255, 255), 5, cv2.LINE_AA); b = at(13, 'big'); pts = []
        for i in range(160):
            x = i / 159; 
            if x > u * 1.02: break
            y = -300 * ease((x - .62) / .03); pts.append((int(lerp(x0, x1, x)), int(yb - 40 - 40 * x + y)))
        if len(pts) > 1: cv2.polylines(c.cv, [np.array(pts, np.int32)], False, (20, 14, 16), 22, cv2.LINE_AA); cv2.polylines(c.cv, [np.array(pts, np.int32)], False, (130, 255, 70) if u < .62 else (64, 52, 255), 14, cv2.LINE_AA)
        c.text('SMALL CHANGE: SILENCE', 660, 560, 60, q + .3, None, col=GRN); c.text('BIG CHANGE!', 1380, 260, 100, max(b, q + .1 + .64 * (T(14) - .4 - q)), None, col=RED, rot=4 * math.sin(t * 22))
sfx(at(13, 'big'), 'alarm', .6)
def pebs(c, n, x, y, t0, dt, dx=92, s=.42):
    for i in range(n):
        q = U(c.t, t0 + i * dt - .16, t0 + i * dt)
        if q > 0: c.fr(sheet('props9').fr[1], x + i * dx, lerp(y - 500, y, q * q) - (18 * math.sin(U(c.t, t0 + i * dt, t0 + i * dt + .16) * 3.14)), s)
@scene(14, 15, 'cut')
def s14(c, t):
    c.move(U(t, T(14), T(15)), (960, 540, 1.0), (960, 560, 1.08)); c.bg('kitchenday', blur=24, dark=.35); f = sheet('props9').fr[0]; q = at(14, 'three') - .2; k = 1 + .05 * math.exp(-max(0, t - q - 1) * 6) * (t > q + 1)
    c.shadow(560, 880, 460); c.fr(f, 560, 890, .92 * k); c.text('10 LB', 560, 620, 100, at(14, 'ten'), None, world=True)
    pebs(c, 9, 960, 800, q, .1, 88, .5); c.text('+3 OZ', 1310, 560, 130, q + .5, None, col=YEL, world=True); c.text('NOW YOU FEEL IT', 1310, 370, 64, at(14, 'feel') - .3, None, world=True, box=(200, 30, 45))
for _i in range(9): sfx(at(14, 'three') - .2 + _i * .1, 'pebble', .7)
@scene(15, 16, 'cut')
def s15(c, t):
    q = at(15, 'invisible') - .15; c.move(U(t, T(15), T(16)), (960, 540, 1.05), (960, 540, 1.3)); c.bg('kitchenday', blur=24, dark=.35); a = lerp(1, .12, U(t, q, q + .5)); c.glow(960, 560, 480, (255, 230, 170), .4 * a)
    c.fr(sheet('props9').fr[1], 960, 690, 2.2, alpha=a, rot=4 * math.sin(t * 2)); c.text('1/3 OZ', 960, 330, 130, at(15, 'third') - .2, q + .2, col=YEL, world=True); c.text('NOT NOTICED', 960, 330, 120, q + .25, None, col=GRN, world=True)
sfx(at(15, 'invisible'), 'reveal', .7)
def muscle(c, x, y, h, part, t0):
    """soft green light over a body part of a walking figure (side view, facing right)"""
    if c.t < t0: return
    a = clamp((c.t - t0) / .3) * (.62 + .2 * math.sin(c.t * 7)); q = dict(legs=[(-.02, .30, .16), (.04, .22, .15), (.0, .14, .13)], back=[(-.06, .66, .13)], core=[(.04, .56, .12)], heart=[(.05, .7, .09)])[part]
    for dx, dy, r in q: c.glow(x + dx * h, y - dy * h, r * h * 1.35, (255, 60, 80) if part == 'heart' else (40, 255, 110), a)
@scene(16, 17, 'cut')
def s16(c, t):
    q = at(16, 'night') - .2; u = U(t, T(16), T(17)); nt = ease(U(t, q, q + .5)); x = lerp(620, 1240, u); c.move(u, (760, 600, 1.35), (1120, 600, 1.35)); c.bg('sidetown', tint=(lerp(1, .34, nt), lerp(1, .38, nt), lerp(1, .66, nt))); c.tint = (lerp(1, .6, nt), lerp(1, .64, nt), lerp(1, .9, nt))
    c.walk('boywalk', x, G - 10, 620, stride=.36); muscle(c, x, G - 10, 620, 'legs', at(16, 'legs')); muscle(c, x, G - 10, 620, 'back', at(16, 'back'))
    if nt > .3: c.fr(sheet('props6').fr[7], 1640, 330, .75, alpha=nt, world=False)
    c.text('LEGS', 420, 420, 90, at(16, 'legs'), q, col=GRN); c.text('BACK', 420, 540, 90, at(16, 'back'), q, col=GRN); c.text('+1% STRONGER', 520, 300, 96, at(16, 'stronger') - .3, None, col=GRN) if False else None
steps(T(16), T(17), .36, .3); sfx(at(16, 'legs'), 'pop', .8); sfx(at(16, 'back'), 'pop', .8)
@scene(17, 18, 'whip')
def s17(c, t):
    w = at(17, 'beat') + .1; c.shake(w, 22, .4); c.move(U(t, T(17), T(18)), (960, 580, 1.2), (1000, 520, 1.5)); c.bg('kitchenday', **KD); c.tint = WARM; c.spr('armwrestle', 0 if t < w else 3, 960 + (3 * math.sin(t * 50) if t < w else 0), G + 10, 880, shadow=False)
    c.text('WON?!', 1500, 190, 170, w, None, col=YEL, anim='slam', world=False, rot=-4)
sfx(at(17, 'beat') + .1, 'thud', 1.2)
# ================= D. YEAR THREE =================
@scene(18, 19, 'whip')
def s18(c, t):
    u = U(t, T(18), T(19)); c.move(u, (700, 640, 1.3), (1000, 640, 1.3)); c.bg('sidetown'); c.walk('teenwalk2', lerp(560, 1160, u), G - 10, 640, stride=.36, seq=TW2); yearcard(c, t, T(18), 'YEAR 3', '24 POUNDS')
@scene(19, 20, 'cut')
def s19(c, t):
    u = U(t, T(19), T(20)); c.move(u, (800, 600, 1.12), (1120, 600, 1.2)); c.bg('school'); c.tint = NOON
    b = abs(math.sin(t * 5)); q = at(19, 'everybody')
    for i, (n, x) in enumerate(((1, 380), (4, 1420), (6, 1700))): c.spr('crowd', n, x, G - 90 + 10, 620 if n != 4 else 640, sy=1 - .025 * b, sx=1 + .012 * b)
    c.text('*PANT*', 420, 270, 70, q + .5, at(19, 'you') - .3, world=True, rot=-8); c.text('*PANT*', 1560, 250, 70, q + .9, at(19, 'you') - .1, world=True, rot=7)
    x = lerp(-150, 1130, U(t, q - .4, T(20))); c.walk('teenwalk2', x, G + 10, 640, stride=.36, seq=TW2)
    if t > at(19, 'talking') - .35: c.text('SO ANYWAY...', x + 40, 275, 66, at(19, 'talking') - .35, None, world=True, box=(35, 90, 200))
    c.text('3RD FLOOR', 960, 170, 100, at(19, 'third'), q + .2, col=YEL)
steps(at(19, 'everybody'), T(20), .38, .4); sfx(at(19, 'talking') - .3, 'pop', .8)
@scene(20, 21, 'cut')
def s20(c, t):
    q = at(20, 'what') - .15; b = at(20, 'books') - .12
    c.move(U(t, T(20), T(21)), (900, 600, 1.1), (1000, 580, 1.3)); 
    if q > t > at(20, 'falls') - .3: c.tremble(4)
    c.bg('town'); f = sheet('props9').fr[6]; c.shadow(900, 860, 1300); c.fr(f, 900, 880, 2.0)
    fa = at(20, 'falls') - .15; li = at(20, 'lifts') - .2
    c.act('driverlift', [(T(20), 0), (li, 1), (li + .4, 2), (li + .85, 3), (at(20, 'you') + .05, 4), (fa, 5), (fa + .75, 6), (q, 7)], 430, G + 10, 760, shadow=False); c.act('teenshrug', [(T(20), 0), (fa, 1), (q + .3, 2), (b - .2, 4), (b, 5), (b + .5, 6)], 1330, G + 10, 690)
    c.text('WHAT DO YOU\nHAVE IN THERE?!', 850, 130, 62, q, None, box=(35, 90, 200)); c.text('BOOKS.', 1690, 160, 92, b, None, box=(200, 30, 45))
sfx(at(20, 'falls') - .2, 'creak', .9); sfx(at(20, 'books'), 'pop', 1.0)
@scene(21, 22, 'whip')
def s21(c, t):
    u = U(t, T(21), T(22)); c.move(u, (760, 640, 1.18), (1060, 640, 1.18)); c.bg('sidehill', tint=(1.05, .92, .8)); c.tint = (.95, .86, .76)
    for i, (dx, h, y) in enumerate(((-520, 470, 930), (-260, 520, 960), (30, 570, G))): c.walk('teenwalk2', lerp(620, 1120, u) + dx, y, h, stride=.36, seq=TW2, x0=0)
    c.text('RUCKING', 960, 150, 200, at(21, 'rucking') - .05, None, col=YEL, anim='slam'); c.text('WALKING WITH WEIGHT', 960, 290, 70, at(21, 'walking'), None); c.fall('leaf', 30)
steps(T(21), T(22), .34, .55, 'march'); sfx(at(21, 'rucking') + .1, 'slam', 1.0)
@scene(22, 23, 'cut')
def s22(c, t):
    u = U(t, T(22), T(23)); x = lerp(760, 1120, u); c.move(u, (840, 560, 1.5), (1080, 560, 1.5)); c.bg('sidetown', dark=.45); c.tint = (.72, .74, .82); c.walk('teenwalk2', x, G + 60, 820, stride=.36, seq=TW2); y = G + 60
    for p, w in (('heart', 'heart'), ('legs', 'legs'), ('core', 'core'), ('back', 'back')): muscle(c, x, y, 820, p, at(22, w))
    for i, (p, w, col) in enumerate((('HEART', 'heart', RED), ('LEGS', 'legs', GRN), ('CORE', 'core', GRN), ('BACK', 'back', GRN))): c.text(p, 330, 260 + i * 140, 100, at(22, w), None, col=col)
    c.text('AT THE\nSAME TIME', 1560, 330, 96, at(22, 'same') - .1, None, col=YEL)
for _w in ('heart', 'legs', 'core', 'back'): sfx(at(22, _w), 'pop', .9)
@scene(23, 24, 'cut')
def s23(c, t):
    q = at(23, 'because') - .1; c.move(U(t, T(23), T(24)), (1060, 560, 1.25), (900, 560, 1.12)); c.bg('hill'); c.tint = WARM; u = U(t, T(23), T(24) + 1.5)
    x, y, h = lerp(900, 1180, u), lerp(1000, 640, u), lerp(620, 260, u); c.walk('teenwalk2', x, y, h, stride=.36, seq=TW2); c.text('2X A DAY', 480, 230, 110, at(23, 'twice'), q, col=YEL); c.text('UPHILL', 480, 360, 110, at(23, 'uphill'), q)
    if t > q: k = back(U(t, q, q + .4)); c.spr('grandpa2', 7, lerp(-300, 420, k), G + 40, 760); c.text('SHHH...', 560, 250, 84, q + .35, None, world=True)
sfx(at(23, 'because'), 'whoosh', .6)
# ================= E. YEAR FIVE =================
@scene(24, 25, 'whip')
def s24(c, t):
    u = U(t, T(24), T(25)); c.move(u, (800, 640, 1.25), (1000, 640, 1.25)); c.bg('sidehill'); c.tint = WARM; c.walk('teenwalk2', lerp(640, 1150, u), G - 20, 680, stride=.36, seq=TW2); yearcard(c, t, T(24), 'YEAR 5', '40 POUNDS'); c.fall('leaf', 30)
@scene(25, 26, 'cut')
def s25(c, t):
    q = at(25, 'forget') - .2; c.bg('kitchenday', **KD)
    if t < q:
        c.cam(960, 540, 1.1); c.tremble(3); c.bg('kitchenday', **KD); c.tint = WARM; c.fr(sheet('props5').fr[0], 420, 620, .85, rot=9 * math.sin(t * 40)); x = lerp(700, 2300, U(t, T(25) + .3, q)); c.walk('teenrun2', x, G - 10, 640, stride=.62); c.text('LATE!', 1000, 260, 170, at(25, 'late'), None, col=RED)
    else: c.move(U(t, q, T(26)), (960, 700, 1.3), (960, 760, 1.9)); c.bg('kitchenday', **KD); c.tint = WARM; c.shadow(960, 985, 420); c.fr(sheet('props9').fr[0], 960, 1000, .72, rot=1.5 * math.sin(t * 3)); c.text('FORGOT\nME', 420, 330, 110, at(25, 'backpack') - .1, None, col=YEL)
sfx(T(25), 'bell', .8); sfx(at(25, 'forget') - .2, 'whoosh', .5)
_ps = at(26, 'pass') 
@scene(26, 27, 'whip')
def s26(c, t):
    slow = U(t, _ps - .35, _ps + .1); off = (t - T(26)) * 2600; c.shake(_ps, 14, .4); c.scroll('town', off, blur=61, y0=.4)
    c.speed(.35 + .15 * slow, 34); bx = lerp(1250, 420, ease(U(t, T(26) + .2, _ps + .7))); f = sheet('props9').fr[6]
    c.cam(960, 540, 1); c.shadow(bx, 905, 1250); c.fr(f, bx, 905 + 5 * math.sin(t * 37), 1.9); rx = lerp(260, 1290, ease(U(t, T(26) + .2, _ps + .7)))
    k = int(t * 17) % 8
    for g in (3, 2, 1): c.spr('teenrun2', k, rx - g * 70, G, 700, shadow=False, alpha=.16 * (4 - g) * .8)
    c.spr('teenrun2', k, rx, G, 700); c.dust(math.floor(t / .24) * .24, rx - 60, G - 6, 8, 50, .4, (220, 215, 210)); c.text('FASTER THAN\nTHE BUS', 1380, 210, 100, _ps, None, col=YEL, anim='slam')
steps(T(26), T(27), .16, .5); sfx(T(26), 'engine', .7); sfx(_ps, 'whoosh', 1.0); sfx(_ps + .12, 'slam', .8)
@scene(27, 28, 'cut')
def s27(c, t):
    q = at(27, 'you', 1) - .1; c.cam(960, 540, 1); c.scroll('town', (t - T(26)) * 1900, blur=61, y0=.2); L = c.cv.copy()
    c.fr(sheet('crowd').fr[0], 520, 1540, 1.75, flip=True, world=False); left = c.cv.copy(); c.cv[:] = L; cv2.convertScaleAbs(c.cv, dst=c.cv, alpha=.85)
    if t > q: c.fr(sheet('teen').fr[3], 1430, 1560, 1.8, world=False)
    x = int(lerp(1920, 960, out3(U(t, q - .05, q + .15)))); c.cv[:, :x] = left[:, :x]
    if x < 1900: cv2.line(c.cv, (x + 40, 0), (x - 40, H), (255, 255, 255), 12, cv2.LINE_AA)
    c.text('...', 1690 if t > q else 960, 200, 160, q + .5, None)
sfx(at(27, 'you', 1) - .1, 'whoosh', .6)
@scene(28, 29, 'cut')
def s28(c, t): c.move(U(t, T(28), T(29)), (960, 540, 1.35), (960, 480, 1.55)); c.bg('town', blur=4); c.act('teenshrug', [(T(28), 0), (T(28) + .25, 1), (at(28, 'just') - .1, 2), (at(28, 'slow') - .3, 3), (at(28, 'slow') - .18, 4), (at(28, 'slow') - .06, 5), (at(28, 'slow') + .5, 6)], 960, G + 30, 760); c.text('SLOW BUS.', 960, 190, 100, at(28, 'slow'), None)
sfx(at(28, 'slow'), 'pop', .8)
@scene(29, 30, 'cut')
def s29(c, t):
    q = at(29, 'he') - .1; c.bg('kitchennight', dark=.0); k = at(29, 'coughs') - .1
    if t < q: c.move(U(t, T(29), q), (960, 560, 1.12), (960, 560, 1.22)); c.bg('kitchennight'); c.tint = (.9, .8, .7); c.spr('grandpa', 0, 640, G, 680, **c.breathe()); c.act('teenshrug', [(T(29), 9), (at(29, 'normal') - .2, 4), (at(29, 'normal') - .05, 5), (at(29, 'you') + .15, 9)], 1290, G, 600); c.text('HOW WAS\nYOUR DAY?', 560, 140, 58, at(29, 'asks'), None, box=(200, 30, 45)); c.text('NORMAL.', 1370, 230, 70, at(29, 'normal'), None, box=(35, 90, 200))
    else: c.move(U(t, q, T(30)), (960, 460, 1.5), (960, 430, 1.75)); c.bg('kitchennight', blur=5); c.tint = (.95, .84, .72); c.act('gpwrite', [(q, 0), (q + .25, 1), (q + .6, 2), (q + .95, 3), (k - .3, 4), (k, 5), (k + .22, 6), (k + .44, 5), (k + .66, 6), (k + 1.0, 5), (k + 1.5, 7)], 960, G + 60, 860); c.text('*COUGH*', 1330, 300, 80, k, None, rot=8)
sfx(at(29, 'writes'), 'scribble', .8); sfx(at(29, 'coughs'), 'cough', .8)
# ================= F. RULES =================
def rule(c, n, txt, t0, t1=None): c.text(f'RULE {n}', 330, 170, 120, t0, t1, col=YEL, anim='slam'); c.text(txt, 330, 290, 62, t0 + .35, t1)
@scene(30, 31, 'whip')
def s30(c, t):
    c.move(U(t, T(30), T(31)), (960, 600, 1.1), (960, 560, 1.35)); c.bg('kitchenday', **KD); c.tint = WARM; c.spr('misc18', 2, 1000, G + 20, 960); rule(c, 1, 'EAT', at(30, 'rule', 1) - .1)
    for i, w in enumerate(('eggs', 'meat', 'potatoes', 'milk')): c.text(w.upper(), 1610, 260 + i * 130, 84, at(30, w), None, col=GRN)
sfx(at(30, 'rule', 1), 'slam', .8)
for _w in ('eggs', 'meat', 'potatoes', 'milk'): sfx(at(30, _w), 'pop', .8)
def bed(c, t, z0, z1, u, zx=1120):
    c.move(u, (960, 420, z0), (960, 390, z1)); cv2.rectangle(c.cv, (0, 0), (W, H), (58, 30, 22), -1); c.glow(300, 160, 900, (90, 110, 220), .35); c.tint = (.6, .64, .92); c.spr('misc18', 1, 960, 1500, 1500, shadow=False, sy=1 + .006 * math.sin(t * 1.8))
    for i in range(3): q = (t * .45 + i / 3) % 1; c.text('Z', zx + (110 if zx > 960 else -110) * q + 20 * math.sin(t * 2 + i), 330 - 230 * q, 90, None, None, alpha=math.sin(q * 3.14), world=True, rot=12)
@scene(31, 32, 'cut')
def s31(c, t):
    bed(c, t, 1.05, 1.15, U(t, T(31), T(32))); c.fr(sheet('props6').fr[7], 1640, 330, .8, world=False); rule(c, 2, 'LIGHTS OUT: 10 PM', T(31) + .05); q = at(31, 'saving') - .2
    if t > q: c.text('SAVING ELECTRICITY?', 960, 800, 72, q, None, box=(60, 60, 80))
sfx(T(31) + .2, 'slam', .8); sfx(at(31, 'out'), 'click', 1.0)
@scene(32, 33)
def s32(c, t):
    bed(c, t, 1.15, 1.32, U(t, T(32), T(33)), 740); a = .35 + .25 * math.sin(t * 3); q = at(32, 'body') - .3
    if t > q: c.glow(960, 640, 420, (40, 255, 110), a * clamp((t - q) / .4))
    c.text('8-10 HOURS', 1560, 330, 104, at(32, 'eight') - .05, None, col=YEL); c.text('OF SLEEP', 1560, 450, 72, at(32, 'sleep') - .1, None); c.text('BODY BUILDS HERE', 960, 800, 72, at(32, 'builds') - .3, None, col=GRN)
sfx(at(32, 'eight'), 'pop', .8); sfx(at(32, 'builds') - .3, 'reveal', .6)
@scene(33, 34, 'cut')
def s33(c, t):
    c.cam(960, 540, 1); c.bg('kitchenday', blur=26, dark=.5); rule(c, 3, 'NEVER 2 DAYS OFF', T(33) + .05); d = [1, 1, 0, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1]; g0 = at(33, 'never') - .1
    for i, v in enumerate(d):
        x, y = 700 + (i % 7) * 158, 420 + (i // 7) * 190; k = back(U(t, g0 + i * .07, g0 + i * .07 + .2)); 
        if k <= .02: continue
        r = int(66 * k); cv2.rectangle(c.cv, (x - r, y - r), (x + r, y + r), (110, 215, 60) if v else (70, 62, 70), -1, cv2.LINE_AA); cv2.rectangle(c.cv, (x - r, y - r), (x + r, y + r), (255, 255, 255), 6, cv2.LINE_AA)
        if v and k > .8: cv2.polylines(c.cv, [np.array([[x - 32, y + 2], [x - 8, y + 28], [x + 36, y - 28]], np.int32)], False, (255, 255, 255), 14, cv2.LINE_AA)
        elif k > .8: c.text('OFF', x, y, 40, None, None)
sfx(T(33) + .2, 'slam', .8); [sfx(at(33, 'never') - .1 + i * .07, 'click', .5) for i in range(14)]
@scene(34, 35, 'cut')
def s34(c, t): q = at(34, 'coach') - .1; c.shake(q, 14, .3); c.move(U(t, T(34), T(35)), (960, 500, 1.25), (960, 420, 1.6)); c.bg('kitchenday', blur=5, **KD); c.tint = WARM; c.act('grandpa' if t < q else 'gpwrite', [(T(34), 0)] if t < at(34, 'you', 1) - .1 else [(T(34), 1)] if t < q else [(T(34), 7)], 960, G + 50, 860); c.text('STRICT?', 1450, 300, 100, at(34, 'strict'), q); c.text('COACH', 960, 780, 210, q, None, col=YEL, anim='slam')
sfx(at(34, 'coach') + .05, 'slam', 1.1)
# ================= G. YEAR EIGHT =================
@scene(35, 36, 'whip')
def s35(c, t):
    u = U(t, T(35), T(36)); c.move(u, (800, 640, 1.25), (980, 640, 1.3)); c.bg('sidesnow'); c.tint = COLD; c.walk('teenwalk2', lerp(640, 1060, u), G - 10, 700, stride=.36, seq=TW2); c.fall('snow', 110); yearcard(c, t, T(35), 'YEAR 8', '64 POUNDS')
steps(T(35), T(36), .46, .5, 'snowstep')
@scene(36, 37, 'cut')
def s36(c, t):
    q = at(36, 'yours') - .1
    if t < q: c.move(U(t, T(36), q), (960, 520, 1.2), (960, 500, 1.35)); c.bg('school'); c.spr('misc18', 6, 960, G + 140, 1180, shadow=False, sy=1 + .012 * math.sin(t * 9)); c.text('LIGHT', 380, 300, 100, at(36, 'light'), None, col=YEL); c.text('COOL', 1560, 300, 100, at(36, 'cool'), None, col=YEL)
    else:
        c.move(U(t, q, T(37)), (960, 560, 1.1), (960, 560, 1.4)); c.bg('snowstreet', blur=16, dark=.4); c.shadow(960, 1000, 640); c.fr(sheet('props9').fr[0], 960, 1010, 1.2, tint=(.8, .74, .78))
        for i, (x, y, r, col) in enumerate(((800, 640, 12, (190, 150, 60)), (1110, 560, -14, (80, 140, 190)), (870, 880, -8, (120, 90, 160)), (1080, 830, 16, (90, 160, 110)), (980, 520, 5, (200, 110, 70)))): patch(c, x, y, r, col, q + .15 + i * .13)
        c.fall('snow', 60); c.text('SMELLS LIKE RAIN', 960, 170, 76, at(36, 'smells') - .1, None)
def patch(c, x, y, rot, col, t0):
    k = back(U(c.t, t0, t0 + .2)); 
    if k <= .02: return
    x, y = c.P(x, y); s = 62 * c.z * k; b = cv2.boxPoints(((x, y), (s * 2, s * 1.8), rot)); cv2.fillPoly(c.cv, [b.astype(np.int32)], (14, 10, 12), cv2.LINE_AA); b2 = cv2.boxPoints(((x, y), (s * 1.85, s * 1.65), rot)); cv2.fillPoly(c.cv, [b2.astype(np.int32)], col[::-1], cv2.LINE_AA)
    b3 = cv2.boxPoints(((x, y), (s * 1.6, s * 1.4), rot))
    for i in range(4):
        p, r = b3[i], b3[(i + 1) % 4]
        for j in range(5): cv2.line(c.cv, tuple(np.int32(p + (r - p) * (j + .2) / 5)), tuple(np.int32(p + (r - p) * (j + .75) / 5)), (240, 240, 240), max(2, int(4 * c.z)), cv2.LINE_AA)
for _i in range(5): sfx(at(36, 'yours') + .05 + _i * .13, 'pop', .6)
_th = at(37, 'floor') - .05
@scene(37, 38, 'cut')
def s37(c, t):
    c.shake(_th, 46, .9); c.move(U(t, T(37), T(38)), (900, 620, 1.2), (960, 600, 1.1)); c.bg('kitchennight'); c.tint = (.92, .82, .74); q = U(t, T(37) + .2, _th)
    rl = _th - .14; c.act('teenthrow', [(T(37), 0), (T(37) + .3 * (rl - T(37)), 1), (T(37) + .55 * (rl - T(37)), 2), (T(37) + .75 * (rl - T(37)), 3), (rl - .08, 4), (rl, 5), (_th + .12, 6), (_th + .95, 7)], 700, G, 760, snap=.02)
    q = U(t, rl, _th); c.shadow(1260, G - 14, 520 * q + 10)
    if t >= rl: c.fr(sheet('props9').fr[0], lerp(960, 1260, q), lerp(600, G - 4, q * q) - (26 * abs(math.sin((t - _th) * 14)) * math.exp(-(t - _th) * 9) if t > _th else 0), .52, rot=lerp(-25, 5, q))
    c.dust(_th, 1260, G - 20, 30, 150, 1.0); c.flash(_th, .15, a=.6)
    if t > _th: c.text('BOOM', 1390, 330, 210, _th, None, col=RED, anim='slam', rot=-6)
sfx(_th, 'boom', 1.4); sfx(_th + .25, 'rattle', .9)
@scene(38, 39, 'cut')
def s38(c, t): c.move(U(t, T(38), T(39)), (960, 500, 1.35), (960, 420, 1.8)); c.tremble(2.5); c.bg('kitchennight', blur=5, tint=(1.1, .8, .8)); c.tint = (.98, .82, .76); c.radial(960, 420, .1, 40, 560); c.act('teenshout', [(T(38), 2), (at(38, 'why') + .1, 3), (at(38, 'have'), 4), (at(38, 'wear') - .05, 2), (at(38, 'stupid') - .05, 5), (at(38, 'thing') + .35, 6)], 960, G + 40, 820, amp=.012, sp=9)
@scene(39, 40, 'cut')
def s39(c, t):
    q = at(39, 'then') - .1
    if t < q: c.move(U(t, T(39), q), (960, 520, 1.2), (960, 470, 1.4)); c.bg('kitchennight', dark=.18); c.tint = (.8, .72, .68); c.spr('grandpa', 5, 960, G + 20, 800, **c.breathe(.006, 1.6)); c.fall('mote', 26)
    else: c.move(U(t, q, T(40)), (960, 430, 1.6), (960, 400, 1.8)); c.bg('kitchennight', blur=6, dark=.1); c.tint = (.88, .78, .7); c.act('gpheart', [(q, 3), (at(39, 'after') - .1, 4), (at(39, 'new') + .1, 3)], 960, G + 60, 880); c.text('2 MORE YEARS', 1500, 330, 84, at(39, 'two'), None, col=YEL)
sfx(T(39), 'clock', .6); sfx(at(39, 'two'), 'pop', .5)
@scene(40, 41, 'cut')
def s40(c, t): c.move(U(t, T(40), T(41)), (960, 440, 1.5), (960, 400, 1.75)); c.bg('kitchennight', blur=5, dark=.1); c.tint = (.86, .78, .74); c.act('teenshout', [(T(40), 0), (at(40, 'about') - .05, 1), (at(40, 'no') - .25, 2)], 960, G + 60, 840); c.text('N...', 1290, 300, 110, at(40, 'no') - .1, None, world=False)
@scene(41, 42, 'cut')
def s41(c, t):
    q = at(41, "can't") - .55; k = at(41, 'hands') - .15
    c.move(U(t, T(41), T(42)), (900, 640, 1.1), (900, 640, 1.42)); c.bg('kitchennight', dark=.15); c.tint = (.86, .76, .7)
    be = at(41, 'bends') - .15; pi = at(41, 'pick') - .1
    c.act('gplift', [(T(41), 0), (be, 1), (pi, 2), (pi + .4, 3), (q, 4), (q + .3, 3), (q + .55, 4), (k - .35, 5), (k, 6), (k + .55, 7)], 900 + (2.5 * math.sin(t * 47) if q < t < k - .35 else 0), G + 10, 780)
    c.act('teenshout', [(T(41), 1), (q + .2, 6)], 1450, G + 10, 720, flip=False)
sfx(at(41, "can't") - .5, 'creak', .8)
@scene(42, 43, 'cut')
def s42(c, t): c.move(U(t, T(42), T(43)), (1020, 520, 1.9), (1050, 500, 2.4)); c.bg('kitchennight', blur=9, dark=.3); c.tint = (.86, .74, .68); c.spr('gplift', 7, 990 + 2.2 * math.sin(t * 38), G + 60, 900); c.fall('mote', 20)
_pk = at(43, 'one') - .1
@scene(43, 44, 'cut')
def s43(c, t):
    q = at(43, 'back') - .5
    if t < q:
        c.pan = 0; c.move(U(t, T(43), q), (960, 600, 1.15), (960, 540, 1.35)); c.bg('kitchennight'); c.tint = (.95, .84, .75); c.spr('teen', 5 if t < _pk else 6, 960, G + 10, 800, **c.breathe())
        if t < _pk: c.shadow(700, G + 6, 360); c.fr(sheet('props9').fr[0], 700, G - 10, .56)
        c.text('ONE HAND', 1500, 330, 110, _pk + .1, None, col=YEL)
    else: u = U(t, q, T(44)); c.move(u, (900, 640, 1.25), (1150, 640, 1.25)); c.bg('sidesnow'); c.tint = COLD; c.walk('teenwalk2', lerp(760, 1250, u), G - 10, 700, stride=.36, seq=TW2); c.fall('snow', 110)
sfx(_pk, 'whoosh', .7); steps(at(43, 'back') - .4, T(44), .46, .5, 'snowstep')
# ================= H. YEAR TEN =================
@scene(44, 45, 'whip')
def s44(c, t):
    u = U(t, T(44), T(45)); c.move(u, (760, 590, 1.15), (1040, 590, 1.2)); b = .5; ph = t % b; c.oy += 9 * math.exp(-ph * 13) * math.sin(ph * 55); c.bg('sidehill', tint=(1.04, .96, .9)); c.tint = WARM
    x = lerp(620, 1180, u); c.walk('adultwalk2', x, G - 20, 760, stride=.36, seq=AW2); c.dust(math.floor(t / b) * b, x + 40, G - 20, 10, 60, .5); c.fall('leaf', 30); yearcard(c, t, T(44), 'YEAR 10', '80 POUNDS')
steps(T(44), T(45), .5, .9, 'thud')
_sn = at(45, 'snaps')
@scene(45, 46, 'cut')
def s45(c, t):
    u = U(t, T(45), T(46)); sl = U(t, _sn - .2, _sn + .3); c.move(u, (860, 560, 1.2), (980, 470, 1.6)); c.bg('sideditch'); c.tint = SUNSET; x = lerp(640, 860, u)
    if t > _sn + .1: c.act('adultsnap', [(_sn, 1), (_sn + .28, 2), (_sn + .62, 3)], x + 60, G - 45, 800)
    else: c.walk('adultwalk2', x, G - 45, 800, stride=.36, seq=AW2)
    if t > _sn:
        a, b = c.P(x - 60, G - 700), c.P(x + 40, G - 560); k = U(t, _sn, _sn + .12); t < _sn + .1 and cv2.line(c.cv, tuple(map(int, a)), (int(lerp(a[0], b[0], k)), int(lerp(a[1], b[1], k))), (255, 255, 255), 14, cv2.LINE_AA)
        c.text('SNAP', 1520, 270, 200, _sn, None, col=RED, anim='slam', rot=7); c.flash(_sn, .2)
sfx(_sn, 'snap', 1.5); steps(T(45), _sn, .5, .7, 'thud')
_ht = at(46, 'hits')
@scene(46, 47)
def s46(c, t):
    q = U(t, T(46), _ht); c.shake(_ht, 60, 1.0); c.move(U(t, _ht, T(47)), (960, 640, 1.3), (960, 620, 1.1)); c.bg('ditch'); c.tint = SUNSET; y = lerp(-400, G - 290, q * q); c.shadow(960, G - 60, 900 * q + 10); c.fr(sheet('props9').fr[0], 610, y, 1.0, rot=lerp(55, 90 if q >= 1 else 84, q))
    c.dust(_ht, 960, G - 60, 46, 230, 1.3); c.flash(_ht, .2, a=.8)
    if t > _ht:
        r = random.Random(4); cx, cy = c.P(960, G - 50)
        for i in range(11):
            a = r.uniform(-3.1, 0.0) if i % 2 else r.uniform(-.25, .15) + (math.pi if i % 4 else 0); L = r.uniform(150, 430) * out3((t - _ht) / .25); x0, y0 = cx, cy; pts = [(x0, y0)]
            for j in range(4): x0 += L / 4 * math.cos(a) + r.uniform(-16, 16); y0 += L / 9 * abs(math.sin(a) + .4) * (1 if i % 3 else -.2) + r.uniform(-6, 6); pts.append((x0, y0))
            cv2.polylines(c.cv, [np.array(pts, np.int32)], False, (26, 22, 34), 7, cv2.LINE_AA)
sfx(_ht, 'boom', 1.6); sfx(_ht + .2, 'rattle', .7)
@scene(47, 48, 'cut')
def s47(c, t):
    c.move(U(t, T(47), T(48)), (960, 520, 1.2), (960, 450, 1.5)); c.bg('ditch', blur=4); c.tint = (1.04, .94, .84); y = G + 10 - 26 * ease(U(t, at(47, 'light') - .2, T(48))) - 8 * math.sin(t * 1.7) * U(t, at(47, 'light'), T(48))
    c.shadow(960, G + 10, 300); c.glow(960, 560, 620, (255, 235, 190), .3); c.act('adultsnap', [(T(47), 4), (T(47) + .6, 5), (at(47, 'light') - .1, 6), (at(47, 'gravity') - .1, 7), (at(47, 'forgot') - .1, 4)], 960, y, 820, shadow=False); c.text('0 LB', 1430, 300, 170, at(47, 'light') - .05, None, col=YEL)
    for i in range(16): q = (t * .3 + i * .137) % 1; c.glow(560 + i * 53, G - 700 * q, 14, (255, 240, 200), .7 * math.sin(q * 3.14))
sfx(at(47, 'light'), 'reveal', 1.0)
_jp = at(48, 'jump') - .05
@scene(48, 49, 'cut')
def s48(c, t):
    ld = E_(48) - .42
    if t < _jp:
        u = U(t, T(48), _jp); c.scroll('ditch', 300 + 900 * out3(u), y0=.4) if False else None; c.move(u, (820, 580, 1.1), (1040, 580, 1.1)); c.bg('ditch'); c.tint = SUNSET; s0_, s1_ = T(48) + .45, _jp - .75; q = U(t, s0_, s1_); x = lerp(480, 1240, q)
        c.act('adultjump', [(T(48), 0), (s0_ - .2, 1), (s0_, 2), (lerp(s0_, s1_, .35), 4), (lerp(s0_, s1_, .72), 5), (s1_, 6), (s1_ + .3, 7), (_jp - .2, 1)], x, G - 10 - 210 * math.sin(q * math.pi), 660); c.dust(s1_, x, G - 10, 14, 80, .5)
    else:
        q = U(t, _jp, ld); c.shake(ld, 34, .5); yy = 1900 * q * (1 - q) * 1.0; c.cam(960, 540, 1.0); vy = max(0, yy - 330); c.oy += vy * .55; c.bg('ditch' if True else ''); c.tint = SUNSET
        if t < ld: c.act('adultjump', [(_jp, 2), (lerp(_jp, ld, .3), 4), (lerp(_jp, ld, .66), 5)], 960, G - yy, 700); c.text('?!', 1330, 260, 190, _jp + .25, None, col=YEL)
        else: c.act('adultjump', [(ld, 6), (ld + .5, 7)], 960, G + 10, 720); c.dust(ld, 960, G, 34, 190, .9)
sfx(T(48) + .45, 'whoosh', .7); sfx(_jp - .75, 'thud', .8); sfx(_jp, 'whoosh', 1.1); sfx(E_(48) - .42, 'boom', .9)
@scene(49, 50, 'cut')
def s49(c, t): q = at(49, 'scream') - .1; c.shake(q, 20, .7); c.move(U(t, T(49), T(50)), (960, 470, 1.3), (960, 400, 1.7)); c.bg('ditch', blur=5); c.tint = SUNSET; c.spr('crowd', 5, 960, G + 60, 860); c.text('HELP!', 1430, 320, 190, q, None, col=RED, anim='slam', rot=6 + 2 * math.sin(t * 40))
sfx(at(49, 'scream') - .1, 'scream', .55)
@scene(50, 51, 'whip')
def s50(c, t):
    c.move(U(t, T(50), T(51)), (1000, 600, 1.05), (980, 720, 1.5)); c.bg('ditch'); c.tint = SUNSET
    c.spr('crowd', 5, 260, 790, 560, flip=True); c.act('crowdgasp', [(T(50), 0), (T(50) + .35, 2), (at(50, 'dog') - .1, 3)], 1680, 780, 560, flip=True, sh_w=520)
    d = at(50, 'dog') - .15; car(c, 1500, 890, -2, 470); c.spr('misc18', 3, 960, 915, 720, shadow=False, sx=1 + .012 * math.sin(t * 16)); c.text('!', 850, 640, 150, d, None, col=RED, world=True)
sfx(at(50, 'rolled') - .3, 'crash', .9); sfx(at(50, 'dog'), 'pop', .8)
@scene(51, 52, 'cut')
def s51(c, t):
    q = at(51, 'feet') - .1; g = at(51, 'grab') - .1
    if t < q: c.move(U(t, T(51), q), (960, 460, 1.3), (960, 420, 1.55)); c.bg('ditch', blur=5); c.tint = SUNSET; c.spr('adult', 8, 960, G + 40, 860, flip=False, **c.breathe())
    else:
        c.move(U(t, q, T(52)), (900, 620, 1.2), (900, 640, 1.42)); c.bg('ditch'); c.tint = SUNSET; dogcar(c, 0, 560)
        c.text('FEET FLAT', 1380, 190, 76, q + .1, None, col=GRN); c.text('BACK STRAIGHT', 1380, 290, 76, at(51, 'back'), None, col=GRN); c.shake(g, 12, .3)
for _w in ('flat', 'back'): sfx(at(51, _w), 'pop', .8)
sfx(at(51, 'grab'), 'thud', .8)
def dogcar(c, u, x=560, dog=True):
    if dog: pass
    px = liftman(c, u, x)
    if dog: c.spr('misc18', 3, px - 400, G - 110, 600, shadow=False, sx=1 + .012 * math.sin(c.t * 16))
    return px
def liftshot(c, t, u, x=560, dog=True):
    c.bg('ditch', dark=.08); c.tint = SUNSET
    c.act('crowdgasp', [(T(52), 1), (at(52, 'heaviest') - .1, 2), (at(52, 'felt'), 3), (T(53), 2), (T(54), 5), (at(54, 'leave'), 6)], 1650, 775, 500, flip=True, sh_w=460)
    return dogcar(c, u, x, dog)
@scene(52, 53)
def s52(c, t): c.move(U(t, T(52), T(53)), (960, 600, 1.2), (940, 600, 1.42)); c.tremble(4.5); liftshot(c, t, .2 + .05 * math.sin(t * 9)); c.radial(780, 620, .1, 40, 640)
sfx(T(52), 'strain', 1.0); sfx(T(52), 'riser2', 1.0)
_f0 = at(53, "they've") + .1; _fl = [lerp(_f0, T(54), k / 4) for k in range(4)]   # four equal clips, none shorter than ~0.9 s
@scene(53, 54)
def s53(c, t):
    if t < _fl[0]: c.pan = 0; c.cam(800, 760, 1.9); c.tremble(5); liftshot(c, t, .22); muscle(c, 660, G - 95, 800, 'legs', T(53)); return
    i = 0 if t < _fl[1] else 1 if t < _fl[2] else 2 if t < _fl[3] else 3; a = _fl[i]; b = (_fl + [T(54)])[i + 1]; u = U(t, a, b); nm, h, bgn, tn = [('boywalk', 560, 'sidetown', NOON), ('teenwalk2', 680, 'sidehill', WARM), ('teenwalk2', 720, 'sidesnow', COLD), ('adultwalk2', 800, 'sidehill', WARM)][i]
    c.move(u, (860, 620, 1.3), (1000, 620, 1.42)); c.bg(bgn); c.tint = tn; c.walk(nm, lerp(780, 1060, u), G, h, stride=.36, seq=[None, TW2, TW2, AW2][i]); c.flash(a, .14, a=.6); hud(c, t, lerp(1, 3650, U(t, _fl[0], T(54) - .1)))
for _x in _fl: sfx(_x, 'whoosh', .7); sfx(_x, 'thud', .7)
_lf = at(54, 'leave') - .1; _dg = at(54, 'dog') - .1
@scene(54, 55)
def s54(c, t):
    u = U(t, T(54), _lf + .7); c.shake(_lf + .1, 22, .5); c.move(U(t, T(54), T(55)), (940, 505, 1.3), (1000, 545, 1.0)); px = liftshot(c, t, lerp(.22, 1.0, ease(u)), dog=t < _dg)
    if u < 1: c.tremble(3)
    c.radial(1000, 560, .14 * U(t, _lf, _lf + .3), 40, 700)
    if t >= _dg: x = lerp(px - 400, 2300, U(t, _dg, _dg + 1.3) ** 1.3); c.spr('misc18', 4, x, G - 40 - 40 * abs(math.sin(t * 11)), 640, shadow=False)
    c.flash(_lf, .25, a=.7)
sfx(_lf, 'drop', 1.4); sfx(_dg, 'whoosh', .5)
@scene(55, 56, 'cut')
def s55(c, t):
    q = at(55, 'but') - .1
    if t < q:
        c.move(U(t, T(55), q), (960, 560, 1.15), (960, 540, 1.3)); c.bg('ditch', blur=3); c.tint = (1.02, .92, .84)
        c.spr('crowd', 5, 300, G + 10, 700, **c.breathe(.004, 1.5)); c.spr('crowd', 6, 520, G + 10, 720, **c.breathe(.005, 1.7)); c.act('crowdgasp', [(T(55), 6), (T(55) + .45, 5), (at(55, 'staring'), 4)], 960, G + 10, 720, sh_w=640); c.spr('crowd', 1, 1400, G + 10, 650, **c.breathe(.004, 1.9)); c.spr('crowd', 0, 1620, G + 10, 700, **c.breathe(.005, 1.4))
        c.text('...', 960, 160, 170, T(55) + .5, None)
    else: c.move(U(t, q, T(56)), (900, 480, 1.35), (960, 520, 1.6)); c.bg('ditch', blur=3); c.tint = SUNSET; c.spr('adult', 9, 760, G + 30, 840, flip=False, **c.breathe(.006, 1.6)); c.shadow(1330, 905, 420); c.fr(sheet('props9').fr[4], 1330, 915, .72)
@scene(56, 57, 'cut')
def s56(c, t):
    u = U(t, T(56), T(57)); c.move(u, (1000, 720, 1.5), (960, 640, 1.05)); c.bg('ditch'); c.tint = SUNSET; c.shadow(560, 960, 560); c.fr(sheet('props9').fr[4], 560, 970, 1.05); r = random.Random(9); q = at(56, 'thousands') - .3
    for i in range(230):
        t0 = q - .8 + r.random() * 2.6; k = (t - t0); dep = r.random(); a = r.uniform(-.12, .34)
        if k < 0: continue
        v = 760 * r.uniform(.6, 1.2); d = v * (1 - math.exp(-k * .9)) / .9; x = 760 + d * math.cos(a); y = 900 + d * math.sin(a) * .55 + dep * 60 - 40 * abs(math.sin(k * 7 + i)) * math.exp(-k * 1.6); sc = .16 + .22 * clamp((y - 850) / 260) + .05 * dep
        c.fr(sheet('props9').fr[1], x, y, sc, rot=(k * 300 * math.exp(-k * .5) + i * 50) % 360)
    c.text('3,650', 960, 230, 230, at(56, 'thousands') + .1, None, col=YEL)
sfx(at(56, 'thousands') - .5, 'pebbles', 1.3)
# ================= I. NOTEBOOK =================
@scene(57, 58, 'cut')
def s57(c, t):
    u = U(t, T(57), T(58)); c.move(u, (900, 560, 1.05), (1000, 540, 1.3)); c.bg('kitchennight'); c.tint = (.95, .84, .74); c.act('gpheart' if t < at(57, 'notebook') - .1 else 'grandpa', [(T(57), 0), (at(57, 'kitchen'), 1)] if t < at(57, 'notebook') - .1 else [(T(57), 3)], 1260, G - 10, 760); q = at(57, 'grandpa') - .1; x = lerp(80, 560, U(t, T(57), q)); 
    if t < q: c.walk('adultwalk3', x, G + 10, 780, stride=.36, seq=AW3)
    else: c.act('adulttalk', [(q, 0)], 560, G + 10, 780)
    c.fall('mote', 22)
def page(c, t, a, b, ltxt=None, rows=None, t0=None):
    c.move(U(t, a, b), (960, 560, 1.05), (960, 550, 1.2)); c.bg('kitchennight', blur=20, dark=.25); c.glow(960, 400, 900, (255, 200, 120), .25); c.shadow(960, 960, 1000); c.fr(sheet('misc18').fr[7], 960, 960, 2.45); 
INK, INKR = (48, 44, 84), (186, 28, 40)
def hand(c, s, x, y, size, t0, col=INK, rot=-1.0): c.text(s, x, y, size, t0, None, col=col, stroke=0, f=F_HAND, anim='fade', world=True, rot=rot)
@scene(58, 59, 'cut')
def s58(c, t):
    if t < T(58) + 1.15: c.move(U(t, T(58), T(58) + 1.2), (960, 500, 1.3), (960, 450, 1.5)); c.bg('kitchennight', blur=5); c.tint = (.95, .84, .74); c.act('adultread', [(T(58), 0), (T(58) + .35, 1), (T(58) + .8, 2)], 960, G + 60, 860); return
    page(c, t, T(58), T(59)); q = at(58, 'numbers') - .2; L = ['Day 1 .......... 1', 'Day 2 .......... 2', 'Day 3 .......... 3', 'Day 365 ..... 365', 'Day 1,095 ... 1,095']; N = ['lost to cousin', 'said it itches', 'beat his cousin!', 'bus driver, ha!', 'school again']
    for i, s in enumerate(L): hand(c, s, 640, 270 + i * 120, 62, T(58) + 1.15 + i * .1)
    for i, s in enumerate(('he lost', 'he complained', 'he forgot it', 'beat his cousin!', 'third floor. talking!')): hand(c, s, 1270, 270 + i * 120, 62, at(58, 'notes') - .5 + i * .14, INKR)
sfx(T(58) + .35, 'scribble', .5); sfx(at(58, 'notes') - .5, 'scribble', .8)
def memo(c, t, i, day, lines, draw, big=None):
    a, b = T(i), T(i + 1); page(c, t, a, b); hand(c, day, 690, 250, 92, a + .1, INKR)
    for (s, tm), y in zip(lines, range(400, 900, 130)): hand(c, s, 690, y, 62, tm - .1)
    draw(c, t)
@scene(59, 60, 'cut')
def s59(c, t): memo(c, t, 59, 'Day 1', [('He lost to his cousin.', at(59, 'lost')), ('He tried not to cry.', at(59, 'tried')), ('Never again.', at(59, 'never'))], lambda c, t: c.spr('boy', 2, 1270, 860, 640, tint=(1.06, .94, .78), **c.breathe(.006, 1.6)))
@scene(60, 61, 'cut')
def s60(c, t): memo(c, t, 60, 'Day 1,812', [('He outran the bus.', at(60, 'outran')), ('I laughed all night.', at(60, 'laughed'))], lambda c, t: c.spr('grandpa', 7, 1270, 860, 640, tint=(1.06, .94, .78), rot=(1.6 * math.sin(t * 16) if t > at(60, 'laughed') else 0)))
@scene(61, 62, 'cut')
def s61(c, t): memo(c, t, 61, 'Day 2,900', [('He wanted to quit.', at(61, 'wanted')), ('He came back.', at(61, 'came')), ("He's already strong.", at(61, 'already')), ("He doesn't know it yet.", at(61, "doesn't"))], lambda c, t: c.spr('teen', 6, 1290, 860, 640, tint=(1.06, .94, .78), **c.breathe(.006, 1.6)))
@scene(62, 63, 'cut')
def s62(c, t):
    page(c, t, T(62), T(63)); hand(c, 'Day 3,650', 680, 400, 104, at(62, 'day'), INKR); hand(c, 'Now he knows.', 1240, 520, 86, at(62, 'now'))
for _i, _w in ((59, 'day'), (59, 'lost'), (59, 'never'), (60, 'day'), (60, 'outran'), (60, 'laughed'), (61, 'day'), (61, 'wanted'), (61, 'came'), (61, 'already'), (62, 'day'), (62, 'now')): sfx(at(_i, _w), 'scribble', .7)
@scene(63, 64, 'cut')
def s63(c, t): c.move(U(t, T(63), T(64)), (960, 460, 1.3), (960, 400, 1.6)); c.bg('kitchennight', blur=5); c.tint = (.95, .84, .74); c.act('adultread', [(T(63), 3), (at(63, 'why') - .1, 5)], 960, G + 60, 860); c.fall('mote', 22)
@scene(64, 65, 'cut')
def s64(c, t):
    q = at(64, 'you', 1) - .15; c.move(U(t, T(64), T(65)), (960, 480, 1.2), (960, 400, 1.62)); c.bg('kitchennight', blur=4, tint=(1.12, 1.0, .88)); c.glow(960, 260, 900, (255, 205, 120), .35); c.tint = (1.02, .92, .8); c.act('gpheart', [(T(64), 2), (at(64, 'if') - .1, 4), (at(64, 'eighty') - .1, 3), (q, 5), (q + .8, 6), (at(64, 'put') - .1, 7)], 960, G + 60, 860); c.fall('mote', 34); c.text('80 LB', 1440, 320, 130, at(64, 'eighty') - .1, None, col=YEL)
    c.fade(U(t, T(65) - .5, T(65) - .1))
# ================= J. HONEST PART =================
@scene(65, 66)
def s65(c, t):
    q = at(65, 'and') - .1; m = at(65, 'movie') - .1
    if t < q: c.move(U(t, T(65), q), (1000, 600, 1.05), (1000, 600, 1.15)); c.bg('town'); liftman(c, 1.0, 560); c.text('HONEST PART', 1250, 180, 110, at(65, 'honest'), m, col=YEL); c.text('MOVIE VERSION', 1250, 190, 120, m, None, col=RED, anim='slam', rot=-3)
    else: c.move(U(t, q, T(66)), (960, 560, 1.15), (900, 540, 1.35)); c.bg('town', blur=4); c.act('boyshrug', [(q, 0), (at(65, 'load') - .1, 1), (at(65, 'doctors') - .1, 2), (at(65, 'ten') - .1, 5)], 760, G + 10, 700); c.text("DON'T LOAD\nKIDS' BAGS", 1370, 270, 92, at(65, "don't"), at(65, 'doctors') - .05, col=RED); c.text('MAX 10-20%', 1370, 260, 130, at(65, 'ten') - .05, None, col=YEL); c.text('OF BODY WEIGHT', 1370, 390, 76, at(65, 'body') - .1, None)
    c.fade(1 - U(t, T(65), T(65) + .3))
sfx(at(65, 'movie'), 'slam', .8); sfx(at(65, 'ten'), 'pop', .8)
@scene(66, 67, 'cut')
def s66(c, t): c.move(U(t, T(66), T(67)), (960, 540, 1.0), (960, 540, 1.12)); c.bg('hill', blur=24, dark=.3); q = at(66, 'progressive') - .1; k = ease(U(t, q - .1, q + .25)); c.glow(960, 560, 500, (255, 230, 170), .4); c.fr(sheet('props9').fr[1], 960, lerp(690, 800, k), lerp(2.6, 1.6, k), rot=5 * math.sin(t * 2)); c.text('REAL', 960, 300, 170, at(66, 'real') - .05, q, col=GRN); c.text('PROGRESSIVE\nOVERLOAD', 960, 350, 170, q, None, col=YEL, anim='slam')
sfx(at(66, 'real'), 'pop', .9); sfx(at(66, 'progressive') + .05, 'slam', 1.1)
@scene(67, 68, 'cut')
def s67(c, t):
    c.cam(960, 540, 1); c.bg('hill', blur=26, dark=.5); u = U(t, T(67) + .1, T(68) - .7); x0, y0, sx, sy, n = 260, 850, 140, 46, 10; m = u * n
    for i in range(n):
        k = out3(clamp(m - i))
        if k <= 0: break
        h = int((i + 1) * sy * k); cv2.rectangle(c.cv, (x0 + i * sx, y0 - h), (x0 + (i + 1) * sx - 10, y0), (64, 52, 235), -1); cv2.rectangle(c.cv, (x0 + i * sx, y0 - h), (x0 + (i + 1) * sx - 10, y0), (255, 255, 255), 4)
    i = min(n - 1, int(m)); f = clamp(m - i); c.walk('boywalk' if i < 3 else 'teenwalk2' if i < 7 else 'adultwalk2', x0 + min(m, n - .6) * sx + 30, y0 - (i + out3(f)) * sy - 4, [240, 270, 310][0 if i < 3 else 1 if i < 7 else 2], stride=.36, shadow=False, seq=None if i < 3 else TW2 if i < 7 else AW2)
    c.text('BODY CATCHES UP', 620, 230, 88, at(67, 'body') - .1, None, col=GRN)
for _i in range(10): sfx(T(67) + .15 + _i * (T(68) - .4 - T(67)) / 10, 'pebble', .7)
@scene(68, 69, 'whip')
def s68(c, t):
    u = U(t, T(68), T(69)); c.move(u, (900, 620, 1.2), (1060, 620, 1.25)); c.bg('sidetown'); c.walk('teenwalk2', lerp(860, 1260, u), G, 740, stride=.36, seq=TW2)
    for i, (s, w, n) in enumerate((('10 LB', 'ten', 0), ('20 MINUTES', 'twenty', 0), ('3X A WEEK', 'three', 0))): c.text(s, 420, 260 + i * 150, 104, at(68, w, n) - .05, None, col=YEL if i == 0 else WHT)
steps(T(68), T(69), .46, .4)
for _w in ('ten', 'twenty', 'three'): sfx(at(68, _w), 'pop', .9)
@scene(69, 70, 'cut')
def s69(c, t):
    u = U(t, T(69), T(70)); x = lerp(900, 1160, u); c.move(u, (900, 760, 1.5), (1090, 760, 1.6)); c.bg('sidehill', dark=.35); c.tint = (.8, .76, .74); c.walk('adultwalk2', x, G + 10, 840, stride=.36, seq=AW2); muscle(c, x, G + 10, 840, 'legs', at(69, 'year') - .1)
    c.text('+1-2 LB\nEVERY 2 WEEKS', 440, 300, 92, at(69, 'add') - .1, None, col=YEL)
sfx(at(69, 'add'), 'pop', .9); sfx(at(69, 'legs'), 'reveal', .7)
@scene(70, 71, 'cut')
def s70(c, t):
    q = at(70, 'nobody') - .1; c.cam(960, 540, 1)
    if t < q: c.move(U(t, T(70), q), (1000, 600, 1.05), (1000, 600, 1.12)); c.bg('ditch'); c.tint = SUNSET; liftman(c, 1.0, 560); c.text('EVERYBODY', 1250, 190, 130, T(70) + .1, None)
    else: c.move(U(t, q, T(71)), (960, 560, 1.2), (960, 640, 1.6)); c.bg('town', dark=.3); c.shadow(960, 790, 240); c.fr(sheet('props9').fr[1], 960, 800, 1.0); c.text('NOBODY', 960, 220, 130, q, None, col=RED)
sfx(at(70, 'nobody') - .1, 'low', .6)
@scene(71, 72, 'cut')
def s71(c, t): c.move(U(t, T(71), T(72)), (960, 560, 1.1), (1100, 500, 1.4)); c.bg('hill'); c.tint = SUNSET; c.glow(480, 560, 700, (255, 200, 120), .3); c.act('adulttalk', [(T(71), 0), (T(71) + .35, 1), (at(71, "don't") - .05, 2), (at(71, 'look', 1) - .1, 1), (at(71, 'small') - .1, 6), (at(71, 'repeat') - .1, 7)], 760, G, 800); c.fall('leaf', 40); c.text('SMALL', 1420, 300, 130, at(71, 'small') - .05, None, col=YEL); c.text('REPEAT', 1420, 440, 130, at(71, 'repeat') - .1, None)
sfx(at(71, 'small'), 'pop', .8); sfx(at(71, 'repeat'), 'pop', .8)
_sb = at(72, 'subscribe') - .05
@scene(72, 73, 'whip')
def s72(c, t):
    e = E_(72); u = U(t, T(72), DUR); c.move(u, (960, 620, 1.05), (960, 600, 1.12)); c.bg('hill'); c.tint = WARM; c.fall('leaf', 30)
    x = 960 + 14 * math.sin(t * .4); c.act('adulttalk', [(T(72), 1), (at(72, "what's") - .1, 7), (_sb - .1, 1), (at(72, 'one') - .1, 3), (at(72, 'time') + .2, 2), (at(72, 'feel') - .3, 6), (E_(72) + .5, 0)], 420, G, 760); c.act('boycheer', [(T(72), 0), (T(72) + .3, 1)] + loop(T(72) + .5, _sb - .3, [2, 3], .2) + [(_sb - .15, 4), (_sb, 5), (_sb + .35, 6), (_sb + .6, 7)] + loop(E_(72) + .3, DUR, [2, 3], .22), 760, G - (90 * math.sin(U(t, _sb, _sb + .35) * math.pi)), 520); c.text("WHAT'S YOUR\nPEBBLE?", 1330, 250, 120, at(72, "what's"), _sb + 1.6, col=YEL)
    if t > _sb:
        k = back(U(t, _sb, _sb + .3)); y = 600 if t < e + .5 else lerp(600, 780, ease(U(t, e + .5, e + 1))); land = at(72, 'feel') - .1; sq = 1 - .07 * math.exp(-max(0, t - land) * 9) * (t > land); c.text('SUBSCRIBE', 1330, y, 104, _sb, None, box=(225, 30, 40)); 
        if t > land - .5: yy = lerp(-100, y - 96, U(t, land - .5, land) ** 2); c.fr(sheet('props9').fr[1], 1330, yy + 20, .5, world=False); c.text('+1', 1520, y - 120, 80, land, None, col=GRN)
sfx(at(72, "what's"), 'pop', .8); sfx(_sb, 'pop', 1.0); sfx(at(72, 'feel') - .1, 'pebble', 1.3)

# ---------- frame ----------
SC.sort(key=lambda s: s[0]); CH = chunk(WORDS)
def _push(a, b):
    """long shots get one quick push-in on the start of a sentence near their middle, then hold it"""
    if b - a < 2.6: return 1e9
    c = [WORDS[k + 1][1] - .05 for k in range(len(WORDS) - 1) if WORDS[k][0][-1] in '.,?!:' and a + .9 < WORDS[k + 1][1] < b - .8]
    return min(c, key=lambda q: abs(q - (a + b) / 2)) if c else 1e9
PUSH = [_push(s[0], SC[k + 1][0] if k + 1 < len(SC) else DUR) for k, s in enumerate(SC)]
# walking scenes: name -> (seconds per two steps, background speed px/s, stop time or None, where in the scene the background sits in its own place 0..1)
_u = lambda a, b, k: lerp(T(a), T(b), k)
WALKS = dict(s0=(.84, 300, None, .5), s2=(.8, 200, at(2, 'school') - .25, 1), s9=(.64, 330, None, .5), s12=(.72, 360, None, .5), s16=(.72, 500, None, .5), s18=(.8, 326, None, .5), s19=(.76, 0, None, .5), s21=(.68, 500, None, .5), s22=(.8, 640, None, .5), s23=(.8, 0, None, .5),
             s24=(.84, 340, None, .5), s35=(.92, 428, None, .5), s43=(.92, 300, None, .5), s44=(1.0, 440, None, .5), s45=(1.0, 490, at(45, 'snaps'), 1), s53=(.8, 350, None, .5), s57=(.84, 0, None, .5), s67=(.7, 0, None, .5), s68=(.92, 510, None, .5), s69=(1.0, 560, None, .5))
def draw(c, t):
    i = max(k for k, s in enumerate(SC) if t >= s[0] - 1e-6); a, b, fn, w = SC[i]
    if fn.__name__ in WALKS: cy, v, st, f = WALKS[fn.__name__]; c.cyc = cy; c.pan = v * (min(t, st or b) - lerp(a, st or b, f))
    c.zk = 1 + .075 * math.exp(-(t - a) * 7) + (.065 * out3((t - PUSH[i]) / .22) if t >= PUSH[i] else 0)
    fn(c, t); c.pan = 0.; c.zk = 1.
    c.z = 1; c.ox = c.oy = 0; c.tint = (1., 1., 1.)
    if w == 'whip' and t < a + .2:
        k = 1 - (t - a) / .2; n = int(180 * k) | 1; c.cv[:] = cv2.blur(c.cv, (n, 1)); c.flash(a, .12, a=.25)
    if i + 1 < len(SC) and SC[i + 1][3] == 'whip' and t > b - .12: n = int(180 * (t - b + .12) / .12) | 1; c.cv[:] = cv2.blur(c.cv, (n, 1))
    for x, y in HUD_ON:
        if x <= t < y: hud(c, t, hudval(t)); break
    cv2.multiply(c.cv, vignette(), dst=c.cv, scale=1 / 255.0); captions(c, CH)
    c.fade(U(t, DUR - .6, DUR)); 
if __name__ == '__main__':
    if sys.argv[1] == 'full': K.render(draw, DUR, sys.argv[2])
    elif sys.argv[1] == 'part': K.render(draw, float(sys.argv[4]), sys.argv[2], float(sys.argv[3]))
    elif sys.argv[1] == 'sheet':   # sheet out.jpg per_sheet t t t ...
        ts = [float(x) for x in sys.argv[4:]] or [x for i in range(NP) for x in (T(i) + .35 * (T(i + 1) - T(i)), T(i) + .85 * (T(i + 1) - T(i)))]; n = int(sys.argv[3]); c = Ctx()
        for p in range(0, len(ts), n):
            q = ts[p:p + n]; cols = 4; S = np.zeros((-(-len(q) // cols) * 270, cols * 480, 3), np.uint8)
            for j, t in enumerate(q):
                c.begin(t); draw(c, t); im = cv2.resize(c.cv, (480, 270), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{t:.1f}', (6, 20), 0, .55, (0, 0, 0), 4); cv2.putText(im, f'{t:.1f}', (6, 20), 0, .55, (255, 255, 255), 1); S[(j // cols) * 270:(j // cols + 1) * 270, (j % cols) * 480:(j % cols + 1) * 480] = im
            cv2.imwrite(sys.argv[2].replace('.jpg', f'_{p // n}.jpg'), S, [1, 85])
