# Hand-drawn (code only) characters, bus and town for NeonFit. cairo vectors, no generated images.
import math, random
import cairocffi as C, numpy as np, cv2
INK = (0.07, 0.055, 0.10); PI = math.pi
clamp = lambda x, a=0., b=1.: a if x < a else b if x > b else x
lerp = lambda a, b, u: a + (b - a) * u
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
def dk(c, k=.72, b=.06): return (c[0] * k, c[1] * k, min(1, c[2] * k + b * (1 - k)))
SKIN, SKIN_S = rgb('f6c9a4'), rgb('dd9f7f'); HOOD, HOOD_S = rgb('4a4d63'), rgb('33354a'); HAIR, HAIR_S, HRED = rgb('23202e'), rgb('151320'), rgb('e8303f')
PANT, PANT_S = rgb('2b2a3a'), rgb('1c1b29'); SHOE, SOLE = rgb('d92f3c'), rgb('f7f3ea'); MASK, MASK_S = rgb('1b1a24'), rgb('0f0e16'); PACK, PACK_S, STRAP = rgb('e2413b'), rgb('ab2734'), rgb('8a5a38')

def surf(w, h): a = np.zeros((h, w, 4), np.uint8); return a, C.Context(C.ImageSurface(C.FORMAT_ARGB32, w, h, memoryview(a).cast('B'), w * 4))
def shp(c, path, fill, shade=None, off=(-9, -7), lw=5):
    """one drawn shape: ink line, flat colour, one hard shadow inside"""
    if lw: path(c); c.set_source_rgb(*INK); c.set_line_width(lw * 2); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    path(c); c.set_source_rgb(*(shade or fill)); c.fill()
    if shade: c.save(); path(c); c.clip(); c.translate(*off); path(c); c.set_source_rgb(*fill); c.fill(); c.restore()
def cap(c, a, b, ra, rb):
    an = math.atan2(b[1] - a[1], b[0] - a[0]); c.new_path(); c.arc(a[0], a[1], ra, an + PI / 2, an + 3 * PI / 2); c.arc(b[0], b[1], rb, an - PI / 2, an + PI / 2); c.close_path()
def limb(c, pts, rs, fill, shade, lw=5, off=(-6, -5)):
    seg = list(zip(pts, pts[1:], rs, rs[1:]))
    c.set_source_rgb(*INK)
    for a, b, ra, rb in seg: cap(c, a, b, ra + lw, rb + lw); c.fill()
    for col, o in ((shade, (0, 0)), (fill, off)):
        c.save()
        if o != (0, 0):
            c.new_path()
            for a, b, ra, rb in seg:
                an = math.atan2(b[1] - a[1], b[0] - a[0]); c.new_sub_path(); c.arc(a[0], a[1], ra, an + PI / 2, an + 3 * PI / 2); c.arc(b[0], b[1], rb, an - PI / 2, an + PI / 2); c.close_path()
            c.clip()
        c.translate(*o); c.set_source_rgb(*col)
        for a, b, ra, rb in seg: cap(c, a, b, ra, rb); c.fill()
        c.restore()
def line(c, pts, w, col=INK, curve=None):
    c.new_path(); c.move_to(*pts[0])
    if curve: c.curve_to(*curve[0], *curve[1], *pts[1])
    else:
        for p in pts[1:]: c.line_to(*p)
    c.set_source_rgb(*col); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def poly(pts):
    def f(c):
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            if len(p) == 2: c.line_to(*p)
            else: c.curve_to(*p)
        c.close_path()
    return f
def ell(x, y, rx, ry, rot=0):
    def f(c): c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * PI); c.close_path(); c.restore()
    return f
def rrect(x, y, w, h, r):
    def f(c): c.new_path(); c.arc(x + w - r, y + r, r, -PI / 2, 0); c.arc(x + w - r, y + h - r, r, 0, PI / 2); c.arc(x + r, y + h - r, r, PI / 2, PI); c.arc(x + r, y + r, r, PI, 1.5 * PI); c.close_path()
    return f
def blades(vs, tips, bulge=.16):
    """hair: valley, tip, valley ... every lock is a curved blade"""
    def f(c):
        c.new_path(); c.move_to(*vs[0])
        for i, t in enumerate(tips):
            a, b = vs[i], vs[i + 1]
            for p, q, s in ((a, t, 1), (t, b, .35)):
                dx, dy = q[0] - p[0], q[1] - p[1]; m = (p[0] + dx * .55 + dy * bulge * s, p[1] + dy * .55 - dx * bulge * s)
                c.curve_to(p[0] + (m[0] - p[0]) * .7, p[1] + (m[1] - p[1]) * .7, q[0] + (m[0] - q[0]) * .6, q[1] + (m[1] - q[1]) * .6, *q)
        c.close_path()
    return f

# ---------------- head, side view (faces right), origin = centre of the skull ----------------
def head_side(c, wind=0., t=0., look=0., blink=0., shock=0., sweat=0.):
    sw = lambda p, k: (p[0] - (14 * k + 34 * wind * k) + 5 * k * math.sin(t * 13 + p[1] * .05) * (.3 + wind), p[1] + 9 * k * math.sin(t * 11 + p[0] * .04) * (.3 + wind))
    back = blades([(-40, -70), (-76, -34), (-74, 6), (-44, 48)], [sw((-112, -58), .9), sw((-114, -4), .9), sw((-86, 50), .7)], .2)
    shp(c, back, HAIR_S, None, lw=6)
    shp(c, poly([(-34, 30), (-30, 78), (14, 84), (18, 40)]), SKIN_S, None, lw=5)   # neck
    face = poly([(-20, -56), (20, -70, 52, -50, 57, -22), (60, -8, 66, 2, 71, 13), (72, 22, 62, 22, 60, 30), (58, 52, 40, 66, 18, 64), (-10, 60, -34, 40, -40, 10), (-44, -20, -40, -46, -20, -56)])
    shp(c, face, SKIN, SKIN_S, (7, -8), 6)
    shp(c, ell(-20, 6, 12, 17, -.15), SKIN, SKIN_S, (3, -3), 4); line(c, [(-24, 0), (-18, 12)], 3, SKIN_S)
    mask = poly([(52, 2), (66, 6, 76, 14, 74, 24), (70, 46, 52, 68, 24, 69), (6, 66, -4, 58, -8, 46), (4, 30, 26, 8, 52, 2)])
    shp(c, mask, MASK, MASK_S, (5, -7), 5); line(c, [(-8, 44), (-18, 18)], 4); line(c, [(52, 3), (-14, -4)], 4)
    line(c, [(24, 34), (58, 26)], 3, rgb('34323f'), ((34, 28), (48, 26))); line(c, [(22, 50), (52, 44)], 3, rgb('34323f'), ((32, 46), (44, 45)))
    ex, ey, h = 36, -10, (17 + 5 * shock) * (1 - blink)                       # eye
    if h > 3:
        shp(c, ell(ex, ey, 13, h, .06), (1, 1, 1), None, lw=3); c.save(); ell(ex, ey, 13, h, .06)(c); c.clip()
        r = 9.5 - 4 * shock; ell(ex + 4 + look, ey + 1, r * .82, r * 1.25)(c); c.set_source_rgb(*rgb('7a1f2b')); c.fill(); ell(ex + 5 + look, ey + 2, r * .42, r * .7)(c); c.set_source_rgb(*INK); c.fill(); ell(ex + 1 + look, ey - 5, 3.2, 4)(c); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
    line(c, [(19, ey - h + 3), (52, ey - h + 7)], 7, INK, ((28, ey - h - 8), (44, ey - h - 6)))
    by = -40 - 10 * shock; line(c, [(18, by + 2), (54, by + (10 if not shock else -2))], 7, HAIR, ((28, by - 7), (42, by - 5)))
    vs = [(62, -40), (40, -40), (14, -34), (-8, -14), (-26, 4), (-58, -4), (-80, -38), (-66, -76), (-28, -98), (18, -98), (54, -78), (66, -48)]
    tp = [sw((60, -20), .2), sw((33, -20), .2), sw((8, -2), .25), sw((-16, 34), .3), sw((-66, 26), .6), sw((-108, -22), .9), sw((-110, -72), .9), sw((-76, -118), .9), sw((-14, -134), .8), sw((44, -122), .6), sw((84, -84), .4)]
    shp(c, blades(vs, tp, .2), HAIR, HAIR_S, (6, -9), 6)
    for i, (a, tip, b) in enumerate((((52, -66), sw((45, -24), .2), (32, -72)), ((6, -98), sw((-10, -128), .8), (-16, -98)), ((-54, -84), sw((-100, -70), .9), (-66, -66)))): blades([a, b], [tip], .18)(c); c.set_source_rgb(*HRED); c.fill()
    line(c, [(-44, -58), (4, -80)], 6, rgb('4d4866'), ((-34, -70), (-14, -79)))
    if sweat:
        for i in range(3): u = (t * 1.6 + i / 3) % 1; x, y = -70 - 90 * u - 20 * i, -60 - 30 * math.sin(u * 3) + 20 * i; c.save(); c.translate(x, y); c.rotate(-1.2); poly([(0, -13), (9, 2, 9, 12, 0, 12), (-9, 12, -9, 2, 0, -13)])(c); c.set_source_rgba(.6, .88, 1, .95 * (1 - u)); c.fill(); c.restore()

def shoe(c, p, an, near=True):
    c.save(); c.translate(*p); c.rotate(an); k = 1 if near else .8; f = lambda q: tuple(x * k for x in q)
    shp(c, poly([(-19, -20), (18, -20), (24, 2, 50, 4, 54, 20), (55, 28), (-22, 28), (-28, 10, -24, -6, -19, -20)]), f(SHOE), f(dk(SHOE, .7)), (4, -5), 5)
    shp(c, poly([(-24, 22), (55, 22), (60, 34, 54, 36, 48, 36), (-18, 36), (-28, 36, -28, 28, -24, 22)]), f(SOLE), None, lw=4); shp(c, rrect(-20, -24, 40, 12, 5), f(rgb('2a2833')), None, lw=3)
    for i in range(3): line(c, [(14 + i * 8, -8 + i * 6), (24 + i * 8, -12 + i * 6)], 4, f((1, 1, 1)))
    c.restore()
def fist(c, p, an, near=True):
    k = 1 if near else .82; c.save(); c.translate(*p); c.rotate(an); s = tuple(x * k for x in SKIN); d = tuple(x * k for x in SKIN_S); shp(c, rrect(-14, -16, 32, 32, 13), s, d, (-3, -4), 5)
    for i in range(3): line(c, [(8, -8 + i * 8), (17, -8 + i * 8)], 3, d)
    line(c, [(-6, 4), (6, 10)], 7, s); c.restore()
def backpack_side(c, p, an, k=1., puff=0.):
    c.save(); c.translate(*p); c.rotate(an); c.scale(k * (1 + puff), k * (1 - puff))
    shp(c, poly([(24, -86), (-20, -100, -78, -92, -88, -40), (-98, 10, -96, 60, -84, 84), (-50, 100, 0, 98, 26, 88), (32, 30, 32, -40, 24, -86)]), PACK, PACK_S, (8, -9), 6)
    shp(c, poly([(-98, 12), (-128, 14, -130, 70, -110, 80), (-94, 84, -88, 80, -84, 76), (-90, 50, -94, 30, -98, 12)]), PACK, PACK_S, (6, -5), 5)
    shp(c, poly([(26, -88), (-20, -104, -84, -94, -92, -38), (-60, -28, -10, -30, 28, -34)]), rgb('f0564c'), PACK_S, (4, -8), 5); shp(c, rrect(-62, -44, 15, 42, 5), STRAP, dk(STRAP), (-2, -2), 4); shp(c, rrect(-66, -12, 23, 14, 4), rgb('f1c65a'), None, lw=4)
    c.save(); c.translate(-46, 44); c.rotate(-.2); shp(c, rrect(-17, -17, 34, 34, 5), rgb('4fb0c9'), None, lw=4); c.set_dash([6, 5]); rrect(-12, -12, 24, 24, 3)(c); c.set_source_rgb(1, 1, 1); c.set_line_width(3); c.stroke(); c.set_dash([]); c.restore(); c.restore()

# ---------------- full body, side view ----------------
def fk(hip, th, kn, L1=112, L2=112):
    k = (hip[0] + L1 * math.sin(th), hip[1] + L1 * math.cos(th)); a = th - kn; return k, (k[0] + L2 * math.sin(a), k[1] + L2 * math.cos(a)), a
def pose_run(ph):
    P = []
    for q in (ph, ph + PI): s = math.sin(q); P.append((math.radians(10 + 50 * s), math.radians(16 + 92 * max(0, math.cos(q + .35)) ** 1.3), math.radians(-6 + 34 * max(0, -math.cos(q)) ** 2 * 0 + 26 * max(0, math.cos(q)))))
    return dict(legs=P, lean=.30, arms=[(-math.radians(54) * math.sin(ph) - .30, 1.62 - .22 * math.sin(ph)), (math.radians(54) * math.sin(ph) - .30, 1.62 + .22 * math.sin(ph))], hop=20 * max(0, math.sin(2 * ph + 2.4)))
def pose_walk(ph):
    P = []
    for q in (ph, ph + PI): s = math.sin(q); P.append((math.radians(2 + 25 * s), math.radians(7 + 50 * max(0, math.cos(q + .25)) ** 1.6), math.radians(16 * max(0, math.cos(q)))))
    return dict(legs=P, lean=.05, arms=[(-math.radians(24) * math.sin(ph) + .04, .30), (math.radians(24) * math.sin(ph) + .04, .30)], hop=0)
def body_side(c, x, ground, k, ph, mode='run', t=0., pack=0., **hd):
    """x = pelvis, ground = floor line; feet are solved so that the lower one stands on the floor"""
    p = (pose_run if mode == 'run' else pose_walk)(ph); c.save(); c.translate(x, ground); c.scale(k, k); foot = 36
    legs = []
    for th, kn, fa in p['legs']: kk, an, a = fk((0, 0), th, kn); legs.append((kk, an, a, fa))
    low = max(l[1][1] + foot * math.cos(min(1.2, abs(l[2]) * .5)) for l in legs); hy = -low - p['hop']; lean = p['lean'] + .03 * math.sin(2 * ph); up = lambda d, s=0: (d * math.sin(lean) + s * math.cos(lean), hy - d * math.cos(lean) + s * math.sin(lean))
    def leg(i, near):
        kk, an, a, fa = legs[i]; f = (lambda q: q) if near else (lambda q: tuple(v * .72 for v in q)); s = (-6 if near else 6, 0)
        A, B, D = (s[0], hy), (kk[0], kk[1] + hy), (an[0], an[1] + hy); limb(c, [A, B, D], [33, 25, 17], f(PANT), f(PANT_S)); shoe(c, (D[0], D[1] + 2), -a * .75 + (-fa * .2), near)
        line(c, [(B[0] - 12, B[1] + 4), (B[0] + 8, B[1] + 10)], 4, f(PANT_S))
    def arm(i, near):
        a, e = p['arms'][i]; sh = up(150, -4 if near else 8); el = (sh[0] + 74 * math.sin(a), sh[1] + 74 * math.cos(a)); b = a + e; hn = (el[0] + 70 * math.sin(b), el[1] + 70 * math.cos(b)); f = (lambda q: q) if near else (lambda q: tuple(v * .74 for v in q))
        limb(c, [sh, el, hn], [25, 21, 17], f(HOOD), f(HOOD_S)); h2 = (hn[0] + 17 * math.sin(b), hn[1] + 17 * math.cos(b)); fist(c, h2, PI / 2 - b, near)
    arm(1, False); leg(1, False)
    if pack: q = up(92, -62); backpack_side(c, q, lean, .92 * pack, .03 * math.sin(2 * ph + .6))
    leg(0, True)
    a, b, d, e = up(-14, -36), up(-14, 34), up(168, 30), up(168, -34); m1, m2 = up(80, 44), up(90, -44)
    hem = up(-30, 0); shp(c, poly([a, (*up(40, -44), *up(120, -48), *e), (*up(186, -18), *up(186, 16), *d), (*up(130, 50), *up(50, 40), *b), (*up(-26, 20), *up(-26, -20), *a)]), HOOD, HOOD_S, (8, -5), 6)
    line(c, [up(0, -34), up(2, 32)], 4, HOOD_S); line(c, [up(60, 34), up(28, 14)], 4, HOOD_S)
    if pack: line(c, [up(166, -14), up(70, -34)], 21, INK, (up(150, 36), up(96, 26))); line(c, [up(166, -14), up(70, -34)], 13, STRAP, (up(150, 36), up(96, 26)))
    hc = up(232, 16); w = hd.get('wind', 0)
    shp(c, poly([up(186, 26), (*up(160, 6), *up(150, -40), *up(168, -66 - 10 * w)), (*up(196, -74 - 12 * w), *up(214, -44), *up(206, -14))]), HOOD, HOOD_S, (5, -6), 6)
    c.save(); c.translate(*hc); c.rotate(lean * .35 + .03 * math.sin(2 * ph + 1)); c.scale(1.02, 1.02); head_side(c, t=t, **hd); c.restore()
    for s in (0, 12): line(c, [up(182, 26 + s * .5), up(140 - 6 * math.sin(2 * ph + s), 40 + s - 26 * w)], 4, (1, 1, 1))
    arm(0, True); c.restore(); return hy * k

# ---------------- bust, front view ----------------
def eye_front(c, x, y, s, shock, look, blink, squint=0.):
    h = (27 + 9 * shock) * (1 - blink) * (1 - .45 * squint); w = 21 + 3 * shock
    if h > 4:
        e = ell(x, y, w, h); shp(c, e, (1, 1, 1), None, lw=4); c.save(); e(c); c.clip(); r = 15 - 7 * shock; px, py = x + look[0], y + 3 + look[1]
        ell(px, py, r, r * 1.3)(c); c.set_source_rgb(*rgb('8c2230')); c.fill(); ell(px, py + r * .5, r * .8, r * .6)(c); c.set_source_rgb(*rgb('d8485a')); c.fill(); ell(px, py, r * .5, r * .75)(c); c.set_source_rgb(*INK); c.fill(); ell(px - 6 * (1 - shock * .5), py - 8, 5 * (1 - .4 * shock), 6 * (1 - .4 * shock))(c); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
    line(c, [(x - 25 * s - 0, y - h + (8 if not shock else 5)), (x + 25 * s, y - h + 4)], 9, INK, ((x - 12 * s, y - h - 8), (x + 12 * s, y - h - 8)))
def bust_front(c, x, y, k, t, shock=0., look=(0, 0), blink=0., brow=0., tilt=0., wind=.25, shrug=None, squint=0.):
    """x, y = centre of the skull. shrug 0..1 raises the arms with open palms"""
    c.save(); c.translate(x, y); c.scale(k, k); sy = -26 * (shrug or 0)
    if shrug is not None:
        for s in (-1, 1):
            sh = (s * 104, 196 + sy); el = (s * lerp(142, 176, shrug), lerp(330, 318, shrug)); ha = (s * lerp(150, 268, shrug), lerp(470, 246, shrug)); an = math.atan2(ha[1] - el[1], ha[0] - el[0])
            c.save(); c.translate(ha[0] + 16 * math.cos(an), ha[1] + 16 * math.sin(an)); c.rotate(lerp(PI / 2, -PI / 2 + s * .95, shrug)); c.scale(1, s)
            for j, (fa, L) in enumerate(((-.42, 42), (-.14, 50), (.13, 49), (.40, 42))): limb(c, [(14, -15 + j * 10), (14 + L * math.cos(fa), -15 + j * 10 + L * math.sin(fa))], [9, 7.5], SKIN, SKIN_S, 5, (-2, -2))
            limb(c, [(2, -16), (18, -44)], [10, 8], SKIN, SKIN_S, 5, (-2, -2)); shp(c, rrect(-16, -24, 44, 48, 18), SKIN, SKIN_S, (-4, -4), 5); rrect(4, -17, 22, 36, 9)(c); c.set_source_rgb(*SKIN); c.fill(); c.restore()
            limb(c, [sh, el, ha], [40, 34, 25], HOOD, HOOD_S, 6, (-8, -6)); limb(c, [(ha[0] - 10 * math.cos(an), ha[1] - 10 * math.sin(an)), ha], [27, 27], HOOD_S, HOOD_S, 5)
    shp(c, poly([(-52, 92), (-118, 112 + sy, -168, 132 + sy, -170, 226 + sy), (-164, 380, -132, 520, -134, 700), (134, 700), (132, 520, 164, 380, 170, 226 + sy), (168, 132 + sy, 118, 112 + sy, 52, 92)]), HOOD, HOOD_S, (12, -6), 7)
    shp(c, poly([(-44, 60), (-42, 130), (0, 158, 0, 158, 42, 130), (44, 60)]), SKIN_S, None, lw=5)
    shp(c, poly([(-58, 70), (-116, 88, -122, 150, -60, 168), (-20, 186, 20, 186, 60, 168), (122, 150, 116, 88, 58, 70), (60, 120, 30, 146, 0, 148), (-30, 146, -60, 120, -58, 70)]), HOOD, HOOD_S, (6, -8), 6)
    for s in (-1, 1): line(c, [(s * 26, 164), (s * 30 + 4 * math.sin(t * 3 + s), 256)], 6, (1, 1, 1)); line(c, [(s * 30 + 4 * math.sin(t * 3 + s), 250), (s * 30 + 4 * math.sin(t * 3 + s), 262)], 11, (.85, .85, .9))
    line(c, [(-70, 440), (70, 440)], 6, HOOD_S, ((-60, 380), (60, 380)))
    c.save(); c.rotate(tilt); wv = lambda p, a: (p[0] + 10 * a * wind * math.sin(t * 5 + p[1] * .03) - 24 * wind * a * .4, p[1] + 5 * a * math.sin(t * 4 + p[0] * .05) * (.4 + wind))
    bk = blades([(-80, -80), (-104, -30), (-96, 30), (96, 30), (104, -30), (80, -80)], [wv((-140, -52), .8), wv((-134, 16), .8), (0, 60), wv((134, 16), .8), wv((140, -52), .8)], .2); shp(c, bk, HAIR_S, None, lw=7)
    for s in (-1, 1): shp(c, ell(s * 88, 14, 17, 25, s * .15), SKIN, SKIN_S, (0, -5), 5)
    shp(c, poly([(-86, -30), (-88, 40, -66, 96, 0, 112), (66, 96, 88, 40, 86, -30), (80, -96, -80, -96, -86, -30)]), SKIN, SKIN_S, (0, -10), 7)
    shp(c, poly([(-84, 26), (-50, 34, -30, 26, 0, 20), (30, 26, 50, 34, 84, 26), (80, 74, 50, 114, 0, 118), (-50, 114, -80, 74, -84, 26)]), MASK, MASK_S, (0, -12), 6)
    for yy, w in ((50, 46), (68, 40), (86, 28)): line(c, [(-w, yy), (w, yy)], 3.5, rgb('383544'), ((-w * .5, yy + 9), (w * .5, yy + 9)))
    line(c, [(0, 22), (0, 40)], 3.5, rgb('383544'))
    for s in (-1, 1):
        eye_front(c, s * 40, -10, s, shock, look, blink, squint); b = -58 - 16 * shock - 18 * max(0, brow * s); line(c, [(s * 18, b + 8 * (1 - shock) - (4 if brow * s > 0 else 0)), (s * 64, b + 4)], 10, HAIR, ((s * 30, b - 6), (s * 50, b - 9)))
    vs = [(-94, 16), (-88, -40), (-60, -58), (-26, -60), (8, -58), (42, -60), (72, -52), (92, 16), (108, -30), (98, -88), (58, -124), (4, -136), (-52, -126), (-94, -92), (-108, -34)]
    tp = [wv((-88, 40), .3), wv((-78, -14), .25), wv((-46, -26), .25), wv((-8, -30), .25), wv((30, -24), .25), wv((66, -16), .25), wv((88, 40), .3), wv((130, -8), .6), wv((140, -72), .7), wv((100, -140), .8), wv((38, -172), .9), wv((-28, -174), .9), wv((-86, -146), .8), wv((-138, -82), .7)]
    shp(c, blades(vs, tp, .19), HAIR, HAIR_S, (0, -13), 7)
    for a, tip, b in (((-26, -104), wv((-44, -32), .25), (-54, -96)), ((36, -106), wv((30, -30), .25), (12, -108)), ((20, -136), wv((34, -166), .9), (-8, -138)), ((-92, -76), wv((-130, -80), .7), (-88, -96))): blades([a, b], [tip], .17)(c); c.set_source_rgb(*HRED); c.fill()
    line(c, [(-66, -100), (-4, -122)], 8, rgb('4d4866'), ((-52, -113), (-28, -121))); c.restore(); c.restore()

# ---------------- bus driver, front bust ----------------
def driver(c, x, y, k, t, shock=0., look=(0, 0), blink=0.):
    c.save(); c.translate(x, y); c.scale(k, k); BL, BLS = rgb('3f7fc4'), rgb('2a5a96')
    shp(c, poly([(-60, 90), (-150, 110, -190, 150, -196, 420), (196, 420), (190, 150, 150, 110, 60, 90)]), BL, BLS, (12, -6), 7); shp(c, poly([(-44, 88), (0, 150), (-30, 176), (-78, 104)]), (1, 1, 1), None, lw=5); shp(c, poly([(44, 88), (0, 150), (30, 176), (78, 104)]), (1, 1, 1), None, lw=5); shp(c, poly([(-14, 142), (14, 142), (22, 290), (0, 316), (-22, 290)]), rgb('c8333c'), rgb('8f1f2d'), (4, 0), 5)
    j = 22 * shock; 
    for s in (-1, 1): shp(c, ell(s * 98, 10, 20, 27), rgb('f0b48c'), rgb('cf8a66'), (0, -5), 6)
    shp(c, poly([(-98, -30), (-104, 40, -84, 100 + j, 0, 116 + j), (84, 100 + j, 104, 40, 98, -30), (88, -90, -88, -90, -98, -30)]), rgb('f4bd95'), rgb('d6926d'), (0, -11), 7)
    if shock > .05: shp(c, ell(0, 84 + j * .3, 24 + 6 * shock, 6 + 25 * shock), rgb('6b1826'), None, lw=5); c.save(); ell(0, 84 + j * .3, 30, 31 * shock)(c); c.clip(); ell(0, 108 + j * .3, 20, 14)(c); c.set_source_rgb(*rgb('e4606c')); c.fill(); c.restore()
    for s in (-1, 1): eye_front(c, s * 38, -8, s, shock, look, blink); line(c, [(s * 16, -54 - 22 * shock), (s * 64, -50 - 26 * shock)], 13, rgb('5b3b2a'), ((s * 30, -66 - 22 * shock), (s * 50, -66 - 26 * shock)))
    shp(c, ell(0, 28, 21, 18), rgb('ee9c78'), rgb('cb7657'), (-3, -4), 5)
    q = 5 * math.sin(t * 22) * shock; shp(c, poly([(0, 42), (30, 34, 58, 44, 70, 66 + q), (44, 70, 20, 68, 0, 58), (-20, 68, -44, 70, -70, 66 - q), (-58, 44, -30, 34, 0, 42)]), rgb('6a4632'), rgb('46291c'), (0, -4), 5)
    up = 34 * shock; c.save(); c.translate(0, -up); c.rotate(.05 * math.sin(t * 9) * shock)
    shp(c, poly([(-104, -62), (-134, -120, -96, -164, 0, -166), (96, -164, 134, -120, 104, -62)]), rgb('2f4f86'), rgb('1f3560'), (10, -8), 7); shp(c, poly([(-102, -84), (-40, -96, 40, -96, 102, -84), (106, -52), (40, -64, -40, -64, -106, -52)]), rgb('1b2a49'), None, lw=6)
    shp(c, poly([(-92, -58), (-40, -70, 40, -70, 92, -58), (80, -26, -80, -26, -92, -58)]), rgb('14182a'), None, lw=5); shp(c, poly([(0, -140), (16, -126), (10, -104), (-10, -104), (-16, -126)]), rgb('f3c64b'), None, lw=5); c.restore(); c.restore()

# ---------------- bus (side view, drives right), origin = ground under the middle ----------------
def wheel(c, x, r, a):
    shp(c, ell(x, -r, r, r), rgb('26242f'), None, lw=6); shp(c, ell(x, -r, r * .60, r * .60), rgb('c9ccd6'), rgb('8b8fa0'), (-4, -5), 4)
    for i in range(5): b = a + i * 2 * PI / 5; ell(x + r * .36 * math.cos(b), -r + r * .36 * math.sin(b), r * .10, r * .10)(c); c.set_source_rgb(*INK); c.fill()
    ell(x, -r, r * .16, r * .16)(c); c.set_source_rgb(*rgb('5d6070')); c.fill()
def kid(c, x, y, i, t, stare):
    H = [rgb('7a3f22'), rgb('f0c052'), rgb('2a2430'), rgb('c4502e')][i % 4]; S = [rgb('f3c39c'), rgb('c98d63'), rgb('8b5a3c'), rgb('f6cfae')][i % 4]; y += 4 * math.sin(t * 15 + i) - 10 * stare
    shp(c, ell(x, y + 58, 36, 34), [rgb('58b8a8'), rgb('ee7b4d'), rgb('8a6cc9'), rgb('f2d04e')][i % 4], None, lw=4); shp(c, ell(x, y, 29, 31), S, None, lw=4)
    shp(c, poly([(x - 31, y + 2), (x - 40, y - 42, x + 40, y - 42, x + 31, y + 2), (x + 18, y - 16, x - 12, y - 18, x - 31, y + 2)]), H, None, lw=4); r = 6 + 5 * stare
    for s in (-1, 1): shp(c, ell(x + 6 + s * 10, y + 4, r, r + 1), (1, 1, 1), None, lw=2.5); ell(x + 8 + s * 10, y + 4 + 3 * stare, 3, 3.4)(c); c.set_source_rgb(*INK); c.fill()
    if stare > .3: shp(c, ell(x + 6, y + 20, 6, 7 * stare), rgb('7c2030'), None, lw=2.5)
def bus(c, x, g, k, t, spin, bump=0., stare=0., drv_shock=0.):
    Y, YS, YL = rgb('ffc22e'), rgb('e59a1c'), rgb('ffd968'); c.save(); c.translate(x, g); c.scale(k, k); c.save(); c.translate(0, -bump); c.rotate(.004 * math.sin(t * 17))
    shp(c, rrect(-560, -66, 1110, 26, 8), rgb('3a3846'), None, lw=5)
    body = poly([(-560, -60), (-572, -330), (-572, -372, -548, -390, -510, -392), (300, -392), (330, -392, 346, -376, 352, -346), (368, -214), (500, -198), (548, -190, 560, -160, 560, -120), (560, -60)])
    shp(c, body, Y, YS, (0, -16), 8); c.save(); body(c); c.clip(); c.rectangle(-580, -400, 960, 22); c.set_source_rgb(*YL); c.fill()
    for yy in (-196, -166, -96): c.rectangle(-580, yy, 960, 9); c.set_source_rgb(*rgb('2a2833')); c.fill()
    c.restore()
    for i in range(6):
        wx = -540 + i * 122; w = rrect(wx, -350, 104, 128, 14); shp(c, w, rgb('4a6f92'), None, lw=6); c.save(); w(c); c.clip()
        if i != 2 or True: kid(c, wx + 52, -268, i, t, stare)
        c.new_path(); c.move_to(wx + 10, -222); c.line_to(wx + 60, -350); c.line_to(wx + 84, -350); c.line_to(wx + 34, -222); c.close_path(); c.set_source_rgba(1, 1, 1, .20); c.fill(); c.restore()
    shp(c, rrect(204, -352, 78, 284, 10), rgb('f0ae24'), None, lw=6)
    for a in (208, 246): shp(c, rrect(a + 2, -340, 30, 150, 6), rgb('9cc7dd'), None, lw=4); shp(c, rrect(a + 2, -178, 30, 96, 6), rgb('9cc7dd'), None, lw=4)
    ws = poly([(296, -350), (332, -350), (356, -222), (296, -222)]); shp(c, ws, rgb('9fd4ea'), None, lw=6); c.save(); ws(c); c.clip(); driver(c, 318, -262, .30, t, drv_shock, (6, 2)); c.restore()
    shp(c, rrect(376, -276, 26, 62, 8), rgb('2a2833'), None, lw=5); line(c, [(352, -250), (378, -250)], 8)
    shp(c, ell(520, -146, 21, 23), rgb('fff3bf'), rgb('f0c65a'), (3, -4), 6); shp(c, rrect(522, -104, 40, 20, 6), rgb('ff7a3c'), None, lw=4); shp(c, rrect(-578, -120, 18, 40, 5), rgb('e23b42'), None, lw=4)
    for s in (400, 440): line(c, [(s, -178), (s + 60, -172)], 5, YS)
    shp(c, rrect(500, -78, 84, 26, 10), rgb('34323f'), None, lw=6); shp(c, rrect(-600, -78, 60, 26, 10), rgb('34323f'), None, lw=6)
    for wx in (-360, 420): ell(wx, -58, 84, 84)(c); c.save(); c.clip(); body(c); c.set_source_rgb(*rgb('3a3040')); c.fill(); c.restore()
    c.restore()
    for wx in (-360, 420): wheel(c, wx, 62, spin)
    c.restore()

# ---------------- town layers ----------------
def tile(w, h, fn, *a):
    arr, c = surf(w, h); fn(c, w, h, *a); return arr
def L_sky(c, w, h, top='3aa3e0', bot='d9f3f7', sun=(1500, 220)):
    g = C.LinearGradient(0, 0, 0, h * .72)
    for i, s in enumerate((top, bot)): g.add_color_stop_rgb(i, *rgb(s))
    c.set_source(g); c.paint(); g = C.RadialGradient(*sun, 20, *sun, 620); g.add_color_stop_rgba(0, 1, .97, .8, .95); g.add_color_stop_rgba(.12, 1, .96, .75, .55); g.add_color_stop_rgba(1, 1, .95, .7, 0); c.set_source(g); c.paint()
def L_clouds(c, w, h, seed=2, col='ffffff', sh='bfe0ef'):
    r = random.Random(seed)
    for i in range(6):
        x, y, s = i * w / 6 + r.uniform(40, 160), r.uniform(120, 330), r.uniform(.7, 1.35); bl = [(-120, 0, 60), (-60, -40, 74), (10, -66, 92), (84, -34, 76), (140, 0, 56)]
        for dy, cc in ((14, sh), (0, col)):
            c.new_path()
            for a, b, q in bl: c.new_sub_path(); c.arc(x + a * s, y + b * s + dy, q * s, 0, 2 * PI)
            c.new_sub_path(); rr = 40 * s; c.rectangle(x - 170 * s, y + dy - 10, 350 * s, 62 * s); c.set_source_rgb(*rgb(cc)); c.save(); c.clip(); c.rectangle(x - 260 * s, y - 220 * s, 520 * s, 220 * s + 34 * s); c.fill(); c.restore()
def L_hills(c, w, h, base=640, cols=('8fcfb0', '6fbd9d')):
    for j, cc in enumerate(cols):
        c.new_path(); c.move_to(0, h)
        for i in range(0, w + 1, 12): c.line_to(i, base + j * 46 - 70 * math.sin(i / w * 2 * PI * (2 + j) + j) - 32 * math.sin(i / w * 2 * PI * (5 + j)))
        c.line_to(w, h); c.close_path(); c.set_source_rgb(*rgb(cc)); c.fill()
def tree(c, x, y, s, r, g='4fae62', gs='2f8650'):
    shp(c, poly([(x - 13 * s, y), (x - 9 * s, y - 130 * s), (x + 9 * s, y - 130 * s), (x + 14 * s, y)]), rgb('8a5a3c'), rgb('603a29'), (-4, 0), 5); bl = [(-52, -150, 56), (0, -214, 70), (54, -156, 58), (0, -142, 62)]
    c.set_source_rgb(*INK); [(c.new_path(), c.arc(x + a * s, y + b * s, q * s + 6, 0, 2 * PI), c.fill()) for a, b, q in bl]; c.set_source_rgb(*rgb(gs)); [(c.new_path(), c.arc(x + a * s, y + b * s, q * s, 0, 2 * PI), c.fill()) for a, b, q in bl]
    c.save(); c.new_path(); [(c.new_sub_path(), c.arc(x + a * s, y + b * s, q * s, 0, 2 * PI)) for a, b, q in bl]; c.clip(); c.set_source_rgb(*rgb(g)); [(c.new_path(), c.arc(x + (a - 10) * s, y + (b - 14) * s, q * s, 0, 2 * PI), c.fill()) for a, b, q in bl]; c.restore()
def L_houses(c, w, h, g=770, seed=5):
    r = random.Random(seed); W_ = ['f7e3c4', 'f3b9a0', 'bfe0dc', 'f9d27d', 'd9c7ec', 'f4f0e6']; Rf = ['c8503f', '4d6d9c', '7a5444', '2f7f79']; n = 7; sp = w / n
    for i in range(n):
        x = i * sp + 40; ww = sp * r.uniform(.60, .70); hh = r.uniform(190, 270); wc, rc = rgb(W_[(i * 5 + 1) % 6]), rgb(Rf[i % 4]); shp(c, rrect(x, g - hh, ww, hh, 4), wc, dk(wc, .82), (-26, 0), 6)
        ov = 26; rh = r.uniform(84, 120); shp(c, poly([(x - ov, g - hh + 8), (x + ww * .22, g - hh - rh), (x + ww * .80, g - hh - rh), (x + ww + ov, g - hh + 8)]), rc, dk(rc), (-10, -12), 6)
        for q in range(1, 4): yy = g - hh + 8 - rh * q / 4; line(c, [(x - ov + (ww * .22 + ov) * q / 4 + 8, yy), (x + ww + ov - (ww * .2 + ov) * q / 4 - 8, yy)], 3, dk(rc, .78))
        dx = x + ww * (.12 if i % 2 else .68); shp(c, rrect(dx, g - 128, 66, 128, 8), rgb(['7a4a34', '356a86', '9c3b3b'][i % 3]), None, lw=5); ell(dx + 52, g - 62, 5, 5)(c); c.set_source_rgb(1, .85, .4); c.fill()
        for q in range(2): wx = x + ww * ((.44 if i % 2 else .10) + q * .27); shp(c, rrect(wx, g - hh + 46, 72, 82, 6), rgb('a9dcee'), rgb('7fbdd8'), (0, 18), 5); line(c, [(wx + 36, g - hh + 48), (wx + 36, g - hh + 126)], 5); shp(c, rrect(wx - 8, g - hh + 128, 88, 12, 3), (1, 1, 1), None, lw=4)
        tree(c, x + ww + sp * .20, g + 6, r.uniform(.9, 1.15), r)
def L_fence(c, w, h, g=800):
    r = random.Random(8); n = 22
    for i in range(n):
        x = i * w / n; bl = r.uniform(52, 74); c.new_path(); c.arc(x + w / n / 2, g, bl + 5, PI, 0); c.close_path(); c.set_source_rgb(*INK); c.fill()
    for i in range(n): r2 = random.Random(8 + i); x = i * w / n; c.new_path(); c.arc(x + w / n / 2, g, 60, PI, 0); c.close_path(); c.set_source_rgb(*rgb('3f9a5c')); c.fill(); c.new_path(); c.arc(x + w / n / 2 - 8, g - 12, 44, PI, 0); c.close_path(); c.set_source_rgb(*rgb('63bd72')); c.fill()
def L_road(c, w, h, g=800):
    c.rectangle(0, g, w, 46); c.set_source_rgb(*rgb('e9e2d2')); c.fill(); c.rectangle(0, g + 40, w, 14); c.set_source_rgb(*rgb('b9b0a2')); c.fill(); c.rectangle(0, g + 54, w, h); c.set_source_rgb(*rgb('6b6f80')); c.fill(); c.rectangle(0, g + 54, w, 26); c.set_source_rgb(*rgb('595c6d')); c.fill()
    line(c, [(0, g), (w, g)], 6)
    for i in range(int(w / 120)): line(c, [(i * 120 + 10, g + 4), (i * 120 - 6, g + 40)], 4, rgb('c9c0b0'))
    for i in range(int(w / 320)): x = i * 320; poly([(x + 20, h - 58), (x + 200, h - 58), (x + 186, h - 34), (x, h - 34)])(c); c.set_source_rgb(*rgb('f6efd9')); c.fill()
def L_posts(c, w, h, g=880):
    for i in range(2): x = 300 + i * w / 2; shp(c, rrect(x - 11, 60, 22, g - 60, 6), rgb('4d5268'), rgb('363a4e'), (-5, 0), 6); line(c, [(x, 74), (x + 104, 60)], 16); line(c, [(x, 74), (x + 104, 60)], 8, rgb('4d5268')); shp(c, rrect(x + 76, 52, 74, 24, 10), rgb('fff0b8'), None, lw=6)
