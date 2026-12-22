# 15 s test: phrases 24-28 of episode 18, everything on screen is drawn by code
import sys, os, math, random
_a = sys.argv; sys.argv = ['x', 'none']; sys.path.insert(0, '/home/claude/fitnessanimator/videos/18_backpack'); sys.path.insert(0, '/home/claude/fitnessanimator/videos/_handmade')
import scenes as S, story as K; sys.argv = _a
from rig import *
W, H = 1920, 1080; T, at = S.T, S.at; T0, T1 = T(24), T(29)
TW = 3360
def layers():
    d = {}; d['sky'] = tile(W, H, L_sky); d['clouds'] = tile(TW, H, L_clouds); d['hills'] = tile(TW, H, L_hills); d['houses'] = tile(TW, H, L_houses); d['fence'] = tile(TW, H, L_fence); d['road'] = tile(TW, H, L_road); d['posts'] = tile(TW, H, L_posts)
    d['sky2'] = tile(W, H, L_sky, 'f08a5b', 'ffe3a8', (420, 330)); d['clouds2'] = tile(TW, H, L_clouds, 4, 'fff1d6', 'f6b98a'); d['hills2'] = tile(TW, H, L_hills, 640, ('e0955f', 'c9774f')); return d
_L = {}; _B = {}
def lay(n, blur=0):
    if not _L: _L.update(layers())
    if not blur: return _L[n]
    k = (n, blur)
    if k not in _B: a = _L[n]; q = np.hstack([a[:, -blur:], a, a[:, :blur]]); _B[k] = cv2.blur(q, (blur, 1))[:, blur:-blur].copy()
    return _B[k]
def scroll(cv, n, off, blur=0, dy=0):
    a = lay(n, blur); o = int(off) % a.shape[1]; s = a[:, o:o + W]
    if s.shape[1] < W: s = np.hstack([s, a[:, :W - s.shape[1]]])
    K.blend(cv, s, 0, int(dy))
def town(cv, off, sp=0, warm=False, dy=0):
    b = lambda k: (int(sp * k) | 1) if sp * k > 3 else 0; s = '2' if warm else ''
    K.blend(cv, lay('sky' + s), 0, 0); scroll(cv, 'clouds' + s, off * .03, 0, dy * .1); scroll(cv, 'hills' + s, off * .12, 0, dy * .2); scroll(cv, 'houses', off * .55, b(.55), dy * .6); scroll(cv, 'fence', off * .85, b(.85), dy * .8); scroll(cv, 'road', off, b(1), dy)
    if warm: cv2.LUT(cv, WARM_LUT, dst=cv)
_x = np.arange(256); WARM_LUT = np.stack([np.clip(_x * .80, 0, 255), np.clip(_x * .95, 0, 255), np.clip(_x * 1.05 + 4, 0, 255)], -1).astype(np.uint8).reshape(256, 1, 3)
def vec(cv, fn, tint=None, blur=0):
    a, c = surf(W, H); fn(c)
    if blur: a = cv2.blur(a, (blur, 1))
    if tint: b = cv2.LUT(a[..., :3].copy(), np.stack([np.clip(_x * tint[2], 0, 255), np.clip(_x * tint[1], 0, 255), np.clip(_x * tint[0], 0, 255)], -1).astype(np.uint8).reshape(256, 1, 3)); a[..., :3] = np.minimum(b, a[..., 3:4])
    K.blend(cv, a, 0, 0)
def shadow(c, x, y, rx, ry=20, a=.30): ell(x, y, rx, ry)(c); c.set_source_rgba(.08, .06, .16, a); c.fill()
def dust(c, x, y, u, s=1., seed=0):
    r = random.Random(seed)
    for i in range(6): a = r.uniform(PI * .95, PI * 1.5); d = s * r.uniform(30, 130) * (1 - (1 - u) ** 3); q = s * r.uniform(12, 30) * (1 - u); ell(x + d * math.cos(a) * 1.4, y + d * math.sin(a) * .6, q + 4, q + 4)(c); c.set_source_rgba(*INK, .8 * (1 - u)); c.fill(); ell(x + d * math.cos(a) * 1.4, y + d * math.sin(a) * .6, q, q)(c); c.set_source_rgba(.96, .93, .86, 1 - u); c.fill()
def zoom(cv, cx, cy, z, rot=0, ox=0, oy=0):
    M = cv2.getRotationMatrix2D((cx, cy), rot, z); M[0, 2] += W / 2 - cx + ox; M[1, 2] += H / 2 - cy + oy; return cv2.warpAffine(cv, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def sc_walk(cv, t):
    a = t - T0; off = a * 330; ph = a * 2 * PI / 1.02; bob = abs(math.sin(ph)); town(cv, off, warm=True)
    def d(c): shadow(c, 960, 936, 160, 22); body_side(c, 960, 930, 1.30, ph, 'walk', t, pack=1.12, wind=.05, blink=1 if 1.25 < a < 1.36 else 0)
    vec(cv, d, (1.05, .93, .84)); scroll(cv, 'posts', off * 1.5 + 900, 9); return zoom(cv, lerp(900, 980, a / 2.2), lerp(560, 535, a / 2.2), lerp(1.03, 1.11, ease(a / 2.2)), 0, 0, 3 * math.sin(2 * ph))
def room(c, w, h):
    c.rectangle(0, 0, w, h); c.set_source_rgb(*rgb('f3d9a8')); c.fill()
    for i in range(0, w, 120): c.rectangle(i, 0, 56, 800); c.set_source_rgb(*rgb('ecca90')); c.fill()
    c.rectangle(0, 690, w, 110); c.set_source_rgb(*rgb('fff4dc')); c.fill(); line(c, [(0, 690), (w, 690)], 6); line(c, [(0, 800), (w, 800)], 7); c.rectangle(0, 803, w, h); c.set_source_rgb(*rgb('c98a55')); c.fill()
    for i in range(-6, 16): line(c, [(960 + (i * 190 - 960) * .8, 803), (960 + (i * 190 - 960) * 1.5, h)], 4, rgb('a86c3f'))
    ell(700, 960, 560, 74)(c); c.set_source_rgb(*rgb('b8434a')); c.fill(); ell(700, 960, 480, 56)(c); c.set_source_rgb(*rgb('e8735f')); c.fill(); ell(700, 960, 400, 40)(c); c.set_source_rgb(*rgb('f7d9a0')); c.fill()
    for x, y, ww, hh, q in ((250, 190, 170, 210, 0), (470, 240, 210, 150, 1)):   # photos: grandpa and the boy, the hill
        shp(c, rrect(x, y, ww, hh, 8), rgb('8a5a38'), rgb('613a24'), (-5, -5), 6); shp(c, rrect(x + 16, y + 16, ww - 32, hh - 32, 3), rgb('bfe6ee') if q else rgb('ffe9bf'), None, lw=4)
        if q: poly([(x + 18, y + hh - 18), (x + 70, y + 56), (x + 120, y + 92), (x + 160, y + 50), (x + ww - 18, y + hh - 18)])(c); c.set_source_rgb(*rgb('6fbd9d')); c.fill()
        else:
            shp(c, ell(x + 66, y + 104, 30, 34), rgb('f4bd95'), None, lw=4); shp(c, poly([(x + 36, y + 92), (x + 34, y + 60, x + 98, y + 60, x + 100, y + 90)]), rgb('7b7f8c'), None, lw=4); shp(c, poly([(x + 40, y + 112), (x + 46, y + 156, x + 88, y + 156, x + 92, y + 112), (x + 78, y + 122, x + 54, y + 122, x + 40, y + 112)]), (1, 1, 1), None, lw=4)
            for s in (-10, 12): ell(x + 66 + s, y + 100, 3.5, 4.5)(c); c.set_source_rgb(*INK); c.fill()
            shp(c, ell(x + 118, y + 140, 21, 22), SKIN, None, lw=4); shp(c, poly([(x + 96, y + 136), (x + 92, y + 104, x + 146, y + 104, x + 141, y + 136), (x + 128, y + 122, x + 112, y + 122, x + 96, y + 136)]), HAIR, None, lw=4)
    shp(c, rrect(820, 640, 330, 160, 8), rgb('9b6240'), rgb('74452b'), (-12, -6), 6); shp(c, rrect(806, 622, 358, 26, 6), rgb('b87a50'), None, lw=6)
    for i in range(3): line(c, [(926 + i * 0, 660 + i * 0), (926, 790)], 5); line(c, [(1040, 660), (1040, 790)], 5)
    shp(c, poly([(900, 622), (888, 560), (956, 560), (944, 622)]), rgb('4fb0c9'), rgb('347f99'), (-5, 0), 5); [shp(c, ell(922 + dx, 540 + dy, 16, 34, r), rgb('4fae62'), None, lw=4) for dx, dy, r in ((-22, 0, -.5), (0, -16, 0), (22, 0, .5))]
def clock(c, t):
    c.save(); c.translate(700 + 340, 270); c.rotate(.05 * math.sin(t * 55)); shp(c, ell(0, 0, 92, 92), (1, 1, 1), rgb('dfe5ee'), (-6, -8), 9)
    for i in range(12): a = i * PI / 6; line(c, [(70 * math.sin(a), -70 * math.cos(a)), (80 * math.sin(a), -80 * math.cos(a))], 6 if i % 3 == 0 else 3)
    line(c, [(0, 0), (-34, 32)], 11); line(c, [(0, 0), (60 * math.sin(t * .7), -60 * math.cos(t * .7))], 7); line(c, [(0, 0), (64 * math.sin(t * 7), -64 * math.cos(t * 7))], 4, rgb('e8303f')); ell(0, 0, 8, 8)(c); c.set_source_rgb(*INK); c.fill(); c.restore()
def sc_home(cv, t):
    if 'room' not in _L: lay('sky'); _L['room'] = tile(W, H, room)
    a = t - T(25); go = at(25, 'and') - T(25) - .35; ex = go + .62; fg = at(25, 'forget') - T(25) - .1; cv[:] = _L['room'][..., :3]
    def d(c):
        op = ease((a - go - .28) / .16); sl = .06 * math.exp(-max(0, a - ex) * 3) * math.sin(max(0, a - ex) * 16); x0 = 1420      # doorway
        shp(c, rrect(x0 - 20, 176, 360, 628, 6), (1, .98, .92), None, lw=7); c.save(); c.rectangle(x0, 196, 320, 606); c.clip(); g = C.LinearGradient(0, 200, 0, 800); g.add_color_stop_rgb(0, *rgb('6cc4ec')); g.add_color_stop_rgb(1, *rgb('eafaf6')); c.set_source(g); c.paint(); tree(c, x0 + 230, 760, 1.1, None); c.rectangle(x0, 752, 320, 60); c.set_source_rgb(*rgb('e9e2d2')); c.fill(); c.restore()
        w = lerp(320, 60, clamp(op + sl)); q = lerp(0, 34, op); shp(c, poly([(x0 + 320, 196), (x0 + 320, 800), (x0 + 320 - w, 800 + q), (x0 + 320 - w, 196 - q)]), rgb('3f8f86'), rgb('2c6a66'), (-10, 0), 7)
        if w > 120: ell(x0 + 320 - w + 32, 510, 11, 11)(c); c.set_source_rgb(1, .84, .36); c.fill()
        clock(c, t)
        bx, by = 620, 950; hop = 26 * math.exp(-max(0, a - go - .35) * 5) * abs(math.sin(max(0, a - go - .35) * 12)) if a > go + .35 else 0; sag = .05 * ease((a - fg) / .5) + .012 * math.sin(t * 2.4)      # the backpack that stays
        shadow(c, bx - 24, by + 6, 170, 22); c.save(); c.translate(bx, by - 4 - hop); c.scale(1.62 * (1 + sag), 1.62 * (1 - sag)); backpack_side(c, (0, -86), .10 + .10 * sag * 5); c.restore()
        if a < ex + .3:
            u = a - go; x = lerp(-60, 420, ease(a / .55)) if u < 0 else 420 + 2300 * u ** 1.35; ph = a * 2 * PI / (.50 if u < 0 else .36)
            if a > .55 and u < 0: ph = a * 2 * PI / .42
            for g in ((2, 1) if u > 0 else ()): pass
            shadow(c, x, 940, 130, 18); body_side(c, x, 934, 1.24, ph, 'run', t, wind=.25 if u < 0 else .9, shock=.7, look=2, sweat=1)
        if a > go + .1:
            for i in range(6): r = random.Random(i); u = a - go - .1 - i * .03; X, Y = 560 + 170 * i + 240 * u + 40 * math.sin(u * 5 + i), 520 - 420 * u * r.uniform(.6, 1) + 330 * u * u; c.save(); c.translate(X, min(Y + 200, 985 - 6 * i)); c.rotate(r.uniform(-1, 1) + (4 * math.sin(u * 3 + i) if Y + 200 < 985 else 0)); c.scale(1, .55 + .4 * abs(math.sin(u * 7 + i)) if Y + 200 < 985 else .4); shp(c, rrect(-30, -40, 60, 80, 3), (1, 1, 1), None, lw=4); [line(c, [(-18, -20 + j * 16), (18, -20 + j * 16)], 3, rgb('9fb3c8')) for j in range(3)]; c.restore() if u > 0 else c.restore()
        if a > fg + .15:        # one pebble rolls out
            u = clamp((a - fg - .15) / 1.0); X = 660 + 210 * (1 - (1 - u) ** 2.4); Y = 984 - 34 * abs(math.sin(u * 9)) * (1 - u); shadow(c, X, 1002, 24, 6); c.save(); c.translate(X, Y); c.rotate(u * 8); shp(c, ell(0, 0, 24, 16), rgb('aab0bd'), rgb('7d8494'), (-3, -4), 5); ell(-7, -5, 6, 3.4)(c); c.set_source_rgba(1, 1, 1, .8); c.fill(); c.restore()
        if a > fg + .2: [line(c, p, 9, rgb('e8303f')) for p in ([(700, 612), (736, 574)], [(716, 662), (766, 650)], [(658, 584), (668, 534)])]
    vec(cv, d, blur=0); z = ease((a - fg + .1) / .7); return zoom(cv, lerp(960, 760, z), lerp(560, 790, z), lerp(1.04, 1.75, z), 0, *(3 * math.sin(t * 60) * (a < go), 0))
_ps = at(26, 'pass')
def sc_bus(cv, t):
    a = t - T(26); off = a * 2300 + 400; town(cv, off, 74); u = ease((t - T(26) - .15) / (_ps + .65 - T(26))); bx = lerp(1330, 330, u); hx = lerp(250, 1370, u); br = 5 * abs(math.sin(t * 19)); st = clamp((t - _ps + .45) / .25)
    ph = a * 2 * PI / .40
    vec(cv, lambda c: (shadow(c, bx, 862, 640, 26, .35), bus(c, bx, 858, 1.14, t, a * 16, br, st, st)))
    def gh(c): body_side(c, hx - 60, 934, 1.24, ph - .5, 'run', t, wind=1.)
    A, c2 = surf(W, H); gh(c2); A = cv2.blur(A, (91, 1)); K.blend(cv, A, -30, 0, .55)
    def d(c):
        shadow(c, hx, 940, 150, 20)
        for j in range(3): q = a / .2 - j; i = math.floor(q); dust(c, hx - 60 - (q - i + j) * 180, 934, clamp((q - i + j) / 3), 1.1, int(i))
        body_side(c, hx, 936, 1.24, ph, 'run', t, wind=1., look=3 if t < _ps + .2 else -5, sweat=0)
    vec(cv, d); r = random.Random(int(t * 20)); ov = cv.copy()
    for _ in range(16): y = r.randint(60, 1040); x = r.randint(-200, W); cv2.line(ov, (x, y), (x + r.randint(200, 700), y), (255, 255, 255), r.randint(2, 6), cv2.LINE_AA)
    cv2.addWeighted(ov, .5, cv, .5, 0, dst=cv); k = math.exp(-max(0, t - _ps) * 6) if t > _ps else 0; return zoom(cv, lerp(960, 1040, u), 575, 1.05 + .08 * u, -.8 + 1.2 * u, 10 * k * math.sin(t * 80), 8 * k * math.cos(t * 70))
_yo = at(27, 'you', 1) - .1
def sc_look(cv, t):
    a = t - T(27); town(cv, a * 1700 + 6400, 60); cv[:] = cv2.GaussianBlur(cv, (0, 0), 5); L = cv.copy(); s1 = ease((t - at(27, 'looks') + .1) / .22); bl = 1 if .16 < a < .26 or 2.0 < a < 2.09 else 0
    def dr(c):     # bus cab around the driver
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.new_path(); c.rectangle(-80, -80, 2100, 1300); c.move_to(150, 190); c.line_to(1380, 190); c.line_to(1500, 850); c.line_to(110, 850); c.close_path(); c.set_source_rgb(*rgb('ffc22e')); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING); poly([(150, 190), (1380, 190), (1500, 850), (110, 850)])(c); c.set_source_rgb(*INK); c.set_line_width(38); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgb(*rgb('3b394a')); c.set_line_width(24); c.stroke(); c.rectangle(-80, 910, 2100, 26); c.set_source_rgb(*rgb('2a2833')); c.fill(); c.rectangle(-80, 60, 2100, 16); c.set_source_rgb(*rgb('ffd968')); c.fill(); shp(c, rrect(1610, 300, 120, 330, 34), rgb('3b394a'), rgb('26242f'), (-10, -8), 9); line(c, [(1500, 420), (1612, 440)], 26)
    def drv(c):
        b = 4 * math.sin(t * 21); driver(c, 560, 520 + b, 1.62, t, s1, (13 * s1, 4 * s1), bl); c.save(); c.translate(560, 1010 + b); c.scale(1, .42); c.rotate(.12 * math.sin(t * 6)); ell(0, 0, 300, 300)(c); c.set_source_rgb(*INK); c.set_line_width(62); c.stroke(); ell(0, 0, 300, 300)(c); c.set_source_rgb(*rgb('4b4a5c')); c.set_line_width(42); c.stroke(); c.restore()
        for q in (-1, 1): shp(c, rrect(560 + q * 250 - 48, 860 + b, 96, 84, 34), rgb('f4bd95'), rgb('d6926d'), (-6, -8), 7); [line(c, [(560 + q * 250 - 22 + j * 22, 866 + b), (560 + q * 250 - 22 + j * 22, 894 + b)], 5, rgb('c27c58')) for j in range(3)]
    def lf(c): c.rectangle(0, 0, W, H); c.set_source_rgba(.24, .42, .58, .55); c.fill(); drv(c); dr(c)
    vec(cv, lf); left = cv.copy(); x = 1920
    if t > _yo - .05:
        q = 1 - (1 - clamp((t - _yo + .05) / .2)) ** 3; x = int(lerp(1990, 960, q)); s2 = ease((t - _yo - .35) / .2); right = cv2.convertScaleAbs(L, alpha=1.04); vec(right, lambda c: bust_front(c, 1440 + (1 - q) * 300, 500 + 7 * abs(math.sin(t * 15)), 2.05, t, .55 * s2, (-9 * s2, 0), 1 if 1.95 < a < 2.05 else 0, wind=1., tilt=-.05 * s2))
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([[x + 60, 0], [W, 0], [W, H], [x - 60, H]], np.int32)], 255); out = left; out[m > 0] = right[m > 0]; cv2.line(out, (x + 60, 0), (x - 60, H), (26, 14, 18), 26, cv2.LINE_AA); cv2.line(out, (x + 60, 0), (x - 60, H), (255, 255, 255), 14, cv2.LINE_AA); left = out
    return zoom(left, 960, 540, 1.02 + .03 * a / 3)
_sl = at(28, 'slow') - .12
def sc_shrug(cv, t):
    a = t - T(28); town(cv, 1500); cv[:] = cv2.GaussianBlur(cv, (0, 0), 3); q = clamp((t - _sl) / .16); sh = (1.12 - .12 * clamp((t - _sl - .16) / .14)) * ease(q) if t > _sl else 0; lk = 11 * math.sin(clamp((a - .3) / .9) * PI) if a < 1.2 else 0
    def d(c): bust_front(c, 960, 430 - 10 * sh + 3 * math.sin(t * 2.6), 1.52, t, 0, (lk, 0), 1 if .12 < a < .22 or 1.42 < a < 1.52 else 0, brow=1 if .5 < a < _sl - T(28) else 0, tilt=.10 * sh, wind=.2, shrug=max(0, sh), squint=.55 * clamp(sh))
    vec(cv, d); bx = lerp(-1100, 3300, a / 2.7); vec(cv, lambda c: None) if False else None; return zoom(cv, 960, 540, 1.02 + .06 * a / 2.7)
SCN = [(T(24), sc_walk), (T(25), sc_home), (T(26), sc_bus), (T(27), sc_look), (T(28), sc_shrug)]
def draw(ctx, t0):
    t = t0 + T0; ctx.t = t; f = [s for s in SCN if t >= s[0] - 1e-6][-1]; ctx.cv[:] = f[1](ctx.cv, t); ctx.z = 1; ctx.cx, ctx.cy = 960, 540; ctx.ox = ctx.oy = 0
    if f[1] is sc_walk: S.yearcard(ctx, t, T0, 'YEAR 5', '40 POUNDS'); S.hud(ctx, t, S.hudval(t))
    if f[1] is sc_home: ctx.text('LATE!', 420, 200, 150, at(25, 'late') - .08, at(25, 'forget') - .1, col=K.RED, anim='slam', rot=-5)
    if f[1] is sc_bus: ctx.text('FASTER THAN\nTHE BUS', 440, 190, 100, _ps + .1, None, col=K.YEL, anim='slam')
    if f[1] is sc_shrug: ctx.text('SLOW BUS.', 1560, 230, 104, at(28, 'slow'), None, col=K.YEL)
    a = t - f[0]
    if 0 < a < .14 and f[1] in (sc_bus, sc_home): n = int(160 * (1 - a / .14)) | 1; ctx.cv[:] = cv2.blur(ctx.cv, (n, 1))
    K.captions(ctx, S.CH)
if __name__ == '__main__':
    if sys.argv[1] == 'full': K.render(draw, T1 - T0, sys.argv[2])
    else:
        c = K.Ctx(); ts = [float(x) for x in sys.argv[3:]]; cols = 3; M = np.zeros((-(-len(ts) // cols) * 360, cols * 640, 3), np.uint8)
        for j, t in enumerate(ts): c.begin(t); draw(c, t); M[(j // cols) * 360:(j // cols + 1) * 360, (j % cols) * 640:(j % cols + 1) * 640] = cv2.resize(c.cv, (640, 360), interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2], M, [1, 88])
