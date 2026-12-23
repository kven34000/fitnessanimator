# endless staircase drawn by code (episode 22, reused): stairs(), climb(), descend(), stepsfx()
from kit import *
import kit
# ---------- endless staircase ----------
_wall = [None]
def wall():
    if _wall[0] is None:
        im = K.bgimg('sidestairwall')[:1150]; im = cv2.resize(im, None, fx=.9, fy=.9, interpolation=cv2.INTER_AREA); a = np.vstack([im, im[::-1]]); _wall[0] = np.hstack([a, a[:, ::-1]])
    return _wall[0]
def stairs(c, n, X=900, Y=880, sw=150, sh=97, up=1, tint=None, floor=None, dark=0.):
    """n = steps climbed (float); the hero stands at (X, Y); up=-1: the stairs go down to the right"""
    z = c.z; w = wall(); hh, ww = w.shape[:2]; ox, oy = n * sw * .55, -up * n * sh * .55; ys = ((np.arange(0, H, 1) - H / 2 - c.oy) / z + H / 2 + oy).astype(np.int64) % hh; xs = ((np.arange(0, W, 1) - W / 2 - c.ox) / z + W / 2 + ox).astype(np.int64) % ww
    c.cv[:] = w[ys][:, xs]
    if tint or dark:
        r, g, b = tint or (1, 1, 1); q = 1 - dark; lut = np.zeros((256, 1, 3), np.uint8); x = np.arange(256)
        for k, v in enumerate((b, g, r)): lut[:, 0, k] = np.clip(x * v * q, 0, 255)
        cv2.LUT(c.cv, lut, dst=c.cv)
    T3 = tint or (1, 1, 1); col = lambda v: tuple(int(min(255, v * k * (1 - dark))) for k in (T3[2], T3[1], T3[0])); f = n % 1
    if floor is not None:   # painted floor number, passes by once per floor
        c.text(str(floor), 0, 0, 1, 99999)
    P = lambda x, y: tuple(int(v) for v in c.P(x, y)); K0 = range(-9, 12)
    for k in K0:   # hand rail behind
        x, y = X + (k - f) * sw, Y - up * (k - f) * sh; cv2.line(c.cv, P(x, y), P(x, y - 330), col(92), max(1, int(10 * z)), cv2.LINE_AA)
    a, b = X + (-9 - f) * sw, X + (11 - f) * sw; cv2.line(c.cv, P(a, Y - up * (-9 - f) * sh - 330), P(b, Y - up * (11 - f) * sh - 330), col(60), max(1, int(26 * z)), cv2.LINE_AA); cv2.line(c.cv, P(a, Y - up * (-9 - f) * sh - 336), P(b, Y - up * (11 - f) * sh - 336), col(150), max(1, int(8 * z)), cv2.LINE_AA)
    for k in (K0 if up > 0 else reversed(K0)):
        x0, y0 = X - 70 + (k - f) * sw, Y - up * (k - f) * sh; x1 = x0 + sw + 2
        cv2.rectangle(c.cv, P(x0, y0), P(x1, y0 + 1500), col(128), -1); cv2.rectangle(c.cv, P(x0, y0), P(x1, y0 + 20), col(196), -1); cv2.line(c.cv, P(x0, y0), P(x1, y0), col(40), max(1, int(5 * z)), cv2.LINE_AA); xe = x0 if up > 0 else x1; cv2.line(c.cv, P(xe, y0), P(xe, y0 + (sh if up > 0 else sh)), col(40), max(1, int(5 * z)), cv2.LINE_AA); cv2.rectangle(c.cv, P(x0, y0 + 20), P(x1, y0 + 34), col(98), -1)
def climb(c, n, h=700, cyc=1.0, X=900, Y=880, t0=0., tint=None, seq=None, dark=0., st=None, **k):
    """n: sheet; steps by the clock: two steps per cycle"""
    q = (c.t - t0) / cyc if st is None else st / 2; fr = seq or range(8); s = h / 700; stairs(c, 2 * q, X, Y, 150 * s, 97 * s, tint=tint, dark=dark); c.spr(n, fr[int((q % 1) * len(fr))], X, Y, h, shadow=False, **k)
TANK = [4, 5, 6, 7]
def descend(c, h=700, cyc=.5, X=900, Y=860, t0=0., tint=None, dark=0.):
    q = (c.t - t0) / cyc; stairs(c, 2 * q, X, Y, 170, 97, up=-1, tint=tint, dark=dark); c.spr('u22down', int((q % 1) * 8), X, Y - 30 * abs(math.sin(q * 2 * math.pi)), h, shadow=False)
def stepsfx(t0, t1, cyc, g=.5, name='step'): every(t0, t1, cyc / 2, name, g)
# ---------- tower meter ----------
