# NeonFit "What If" story engine: OpenCV, uint8. World = 1920x1080, camera (cx, cy, zoom), everything lives in the world, captions/HUD on screen.
import os, json, math, random, functools
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 30
ROOT = '/home/claude/fitnessanimator'
SPR = f'{ROOT}/sprites2d/spr'; BGD = f'{ROOT}/sprites2d/bg'
GF = '/usr/share/fonts/truetype/google-fonts'
F_BLACK = f'{ROOT}/engine/fonts/Mont900.ttf'; F_TITLE = f'{ROOT}/engine/fonts/Russo.ttf'
YEL, RED, GRN, WHT, BLK = (255, 214, 40), (255, 52, 64), (70, 255, 130), (255, 255, 255), (12, 10, 14)
clamp = lambda x, a=0., b=1.: a if x < a else b if x > b else x
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def out3(x): x = clamp(x); return 1 - (1 - x) ** 3
def in2(x): x = clamp(x); return x * x
def back(x, s=1.9): x = clamp(x) - 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, u): return a + (b - a) * u
def pop(t, t0, d=0.28): return back((t - t0) / d) if t >= t0 else 0.0
@functools.lru_cache(None)
def font(p, s): return ImageFont.truetype(p, int(s))

# ---------- sprites ----------
class Fr: __slots__ = ('mips', 'ax', 'ay', 'w', 'h', 'uid')
_uid = [0]
def _premul(rgba):
    a = rgba[..., 3:4].astype(np.uint16); out = rgba.copy(); out[..., :3] = (rgba[..., :3].astype(np.uint16) * a // 255).astype(np.uint8); return out
def make_fr(rgb_a, ax=None, ay=None):
    f = Fr(); bgra = _premul(cv2.cvtColor(rgb_a, cv2.COLOR_RGBA2BGRA)); f.h, f.w = bgra.shape[:2]
    f.mips = [(1.0, bgra)]
    for s in (0.7, 0.5, 0.35, 0.25, 0.16, 0.1):
        if min(f.w, f.h) * s >= 8: f.mips.append((s, cv2.resize(bgra, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)))
    f.ax = f.w / 2 if ax is None else ax; f.ay = f.h if ay is None else ay; _uid[0] += 1; f.uid = _uid[0]
    return f
class Sheet:
    def __init__(s, name, anchor='torso', ref=None):
        s.fr = []; hs = []
        i = 0
        while os.path.exists(f'{SPR}/{name}/f{i}.png'):
            im = np.array(Image.open(f'{SPR}/{name}/f{i}.png').convert('RGBA'))
            a = im[..., 3] > 100; ys, xs = np.nonzero(a); y1 = ys.max() + 1; h = y1 - ys.min(); hs.append(h)
            if anchor == 'torso': m = (ys > ys.min() + 0.18 * h) & (ys < ys.min() + 0.5 * h); ax = float(np.median(xs[m]))
            elif anchor == 'feet': m = ys > y1 - 0.09 * h; ax = float(xs[m].min() + xs[m].max()) / 2
            elif anchor == 'right': m = ys > y1 - 0.12 * h; ax = float(xs[m].max()) - 300
            elif anchor == 'heel': m = ys > y1 - 0.07 * h; ax = float(xs[m].min())
            else: ax = im.shape[1] / 2
            s.fr.append(make_fr(im, ax, y1)); i += 1
        s.ref = ref or sorted(hs)[len(hs) // 2]
_sh = {}
ANCH = {}; REFH = {}
def sheet(n):
    if n not in _sh: _sh[n] = Sheet(n, ANCH.get(n, 'torso'), REFH.get(n))
    return _sh[n]
_tint = {}
def tinted(f, tint, li):
    k = (f.uid, tint, li)
    if k not in _tint:
        if len(_tint) > 160: _tint.clear()
        b = f.mips[li][1]; r, g, bl = tint
        lut = np.zeros((256, 1, 4), np.uint8); x = np.arange(256)
        for c, v in enumerate((bl, g, r)): lut[:, 0, c] = np.clip(x * v, 0, 255)
        lut[:, 0, 3] = x
        out = cv2.LUT(b, lut); out[..., :3] = np.minimum(out[..., :3], out[..., 3:4]); _tint[k] = out
    return _tint[k]

def blend(dst, src, x, y, alpha=1.0):
    h, w = src.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; d = dst[y0:y1, x0:x1]
    if alpha < 0.999: s = cv2.convertScaleAbs(s, alpha=max(0, alpha))
    inv = cv2.cvtColor(cv2.bitwise_not(s[..., 3]), cv2.COLOR_GRAY2BGR)
    cv2.add(cv2.multiply(d, inv, scale=1 / 255.0), s[..., :3], dst=d)

# ---------- backgrounds ----------
_bg = {}
def bgimg(n):
    if n not in _bg:
        im = cv2.imread(f'{BGD}/{n}.png' if os.path.exists(f'{BGD}/{n}.png') else f'{BGD}/{n}.jpg'); wd = 2752 if im.shape[1] < 2 * im.shape[0] else round(1548 * im.shape[1] / im.shape[0]); im = cv2.resize(im, (wd, 1548), interpolation=cv2.INTER_AREA) if im.shape[1] != wd else im   # panoramas keep their width
        _bg[n] = im
    return _bg[n]
_vig = None
def vignette():
    global _vig
    if _vig is None:
        y, x = np.mgrid[0:H:4, 0:W:4].astype(np.float32); r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2))
        v = (255 * (1 - 0.42 * np.clip((r - 0.55) / 0.85, 0, 1) ** 1.6)).astype(np.uint8)
        _vig = cv2.cvtColor(cv2.resize(v, (W, H), interpolation=cv2.INTER_LINEAR), cv2.COLOR_GRAY2BGR)
    return _vig
def _soft(w, h, col=(0, 0, 0), a=150, blur=0.18):
    im = np.zeros((h, w, 4), np.uint8); cv2.ellipse(im, (w // 2, h // 2), (int(w * 0.36), int(h * 0.3)), 0, 0, 360, (*col, a), -1, cv2.LINE_AA)
    return _premul(cv2.GaussianBlur(im, (0, 0), h * blur))
_shadow = None

class Ctx:
    def __init__(s): s.cv = np.zeros((H, W, 3), np.uint8); s.tint = (1., 1., 1.); s.pan = 0.; s.cyc = None; s.zk = 1.
    def begin(s, t): s.t = t; s.pan = 0.; s.cyc = None; s.zk = 1.; s.cx, s.cy, s.z = 960., 540., 1.; s.ox = s.oy = 0.; s.tint = (1., 1., 1.); s.rot = 0.
    def cam(s, cx, cy, z):
        z *= s.zk; s.z = z; hw, hh = W / 2 / z, H / 2 / z
        s.cx = clamp(cx, hw, W - hw) if z >= 1 else 960; s.cy = clamp(cy, hh, H - hh) if z >= 1 else 540
    def move(s, u, a, b): u = ease(u); s.cam(lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u))
    def shake(s, t0, amp=16, d=0.45):
        k = (s.t - t0) / d
        if 0 <= k < 1: q = amp * (1 - k) ** 1.5; s.ox += q * math.sin(s.t * 91); s.oy += q * math.cos(s.t * 73)
    def tremble(s, amp): s.ox += amp * math.sin(s.t * 83); s.oy += amp * math.cos(s.t * 97)
    def P(s, x, y): return (x - s.cx) * s.z + W / 2 + s.ox, (y - s.cy) * s.z + H / 2 + s.oy
    def bg(s, n, tint=None, blur=0, dark=0.0, par=1.0):
        im = bgimg(n); k = im.shape[0] / H; z = s.z / k
        cx, cy = lerp(960, s.cx, par) + s.pan, lerp(540, s.cy, par)
        zz = max(z, (1.0 + 30 / 960 if s.ox or s.oy else 1.0) / k) if s.z <= 1.03 else z
        M = np.array([[zz, 0, W / 2 + s.ox - cx * k * zz], [0, zz, H / 2 + s.oy - cy * k * zz]], np.float32)
        if blur:
            q = 4; M2 = M / q; sm = cv2.warpAffine(im, M2, (W // q, H // q), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
            sm = cv2.GaussianBlur(sm, (0, 0), blur / q); cv2.resize(sm, (W, H), dst=s.cv, interpolation=cv2.INTER_LINEAR)
        else: cv2.warpAffine(im, M, (W, H), dst=s.cv, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if tint or dark:
            r, g, b = tint or (1, 1, 1); q = 1 - dark; lut = np.zeros((256, 1, 3), np.uint8); x = np.arange(256)
            for c, v in enumerate((b, g, r)): lut[:, 0, c] = np.clip(x * v * q, 0, 255)
            cv2.LUT(s.cv, lut, dst=s.cv)
    def scroll(s, n, off, blur=0, y0=0.0, z=1.15):
        im = bgimg(n); key = ('sc', n, blur)
        if key not in _bg:
            h2 = int(H * z); w2 = int(W * z); a = cv2.resize(im, (w2, h2), interpolation=cv2.INTER_AREA)
            if blur: a = cv2.blur(np.hstack([a[:, ::-1], a, a[:, ::-1]]), (blur, 1))[:, w2:2 * w2]
            _bg[key] = np.hstack([a, a[:, ::-1], a])
        a = _bg[key]; w2 = a.shape[1] // 3; o = int(off) % (2 * w2); oy = int((a.shape[0] - H) * (0.5 + y0) + s.oy); oy = int(clamp(oy, 0, a.shape[0] - H))
        if o + W > a.shape[1]: o = a.shape[1] - W
        s.cv[:] = a[oy:oy + H, o:o + W]
    def fr(s, f, x, y, sc, rot=0., flip=False, alpha=1., tint=None, sx=1., sy=1., world=True):
        if sc <= 0.004 or alpha <= 0.01: return
        if world: px, py = s.P(x, y); S = sc * s.z
        else: px, py = x, y; S = sc
        li = 0
        for i, (m, _) in enumerate(f.mips):
            if m >= S * 0.98 * max(sx, sy): li = i
        m, im = f.mips[li]; T = tint if tint is not None else (s.tint if world else None)
        if T and T != (1., 1., 1.): im = tinted(f, T, li)
        a = math.radians(rot); q = S / m; fx = -1 if flip else 1
        A = np.array([[math.cos(a) * q * sx * fx, -math.sin(a) * q * sy], [math.sin(a) * q * sx * fx, math.cos(a) * q * sy]], np.float64)
        an = np.array([f.ax * m, f.ay * m]); b = np.array([px, py]) - A @ an
        cs = np.array([[0, 0], [im.shape[1], 0], [0, im.shape[0]], [im.shape[1], im.shape[0]]]) @ A.T + b
        x0, y0 = np.floor(cs.min(0)).astype(int) - 1; x1, y1 = np.ceil(cs.max(0)).astype(int) + 1
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0: return
        M = np.hstack([A, (b - [x0, y0])[:, None]])
        o = cv2.warpAffine(im, M, (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_LINEAR)
        blend(s.cv, o, int(x0), int(y0), alpha)
    def spr(s, n, i, x, y, h, shadow=True, sh_w=None, **k):
        sh = sheet(n); f = sh.fr[i % len(sh.fr)]; sc = h / sh.ref
        if shadow and k.get('alpha', 1) > 0.3: s.shadow(x, y, sh_w or h * 0.42, k.get('alpha', 1))
        s.fr(f, x, y, sc, **k)
    def shadow(s, x, y, w, alpha=1.):
        global _shadow
        if _shadow is None: _shadow = make_fr(np.zeros((8, 8, 4), np.uint8)); im = _soft(400, 90); _shadow.mips = [(1.0, im)]; _shadow.ax, _shadow.ay = 200, 45
        s.fr(_shadow, x, y, w / 290, alpha=0.75 * alpha, tint=(1., 1., 1.))
    def walk(s, n, x, y, h, stride=0.62, seq=None, x0=0, **k):
        """phase follows the distance walked; with s.cyc (seconds per two steps) it follows the clock and the background pans (s.pan) under the feet"""
        nfr = len(sheet(n).fr); seq = seq or list(range(nfr)); u = ((s.t / s.cyc) if s.cyc else (x - x0) / (h * stride * 2)) % 1.0
        i = seq[int(u * len(seq)) % len(seq)]; s.spr(n, i, x, y, h, **k); return u
    def act(s, n, seq, x, y, h, amp=.006, sp=2.2, snap=.035, **k):
        """pose sequence [(time, frame), ...]: the last pose whose time has come, with a small settle after every change"""
        i, t0 = seq[0][1], seq[0][0]
        for j, (a, f) in enumerate(seq):   # a pose that would live less than 3 frames is skipped: it reads as a stray frame
            if s.t >= a and (j + 1 == len(seq) or seq[j + 1][0] - a >= .095): i, t0 = f, a
        q = snap * math.exp(-max(0, s.t - t0) * 16) if t0 != seq[0][0] else 0; b = amp * math.sin(s.t * sp); s.spr(n, i, x, y, h, **{**dict(sy=1 + b - q, sx=1 - .6 * b + .6 * q), **k}); return i
    def breathe(s, amp=0.008, sp=2.6): return dict(sy=1 + amp * math.sin(s.t * sp), sx=1 - amp * 0.6 * math.sin(s.t * sp))
    # --- light / fx ---
    def glow(s, x, y, r, col, a=0.6, world=True):
        if world: x, y = s.P(x, y); r *= s.z
        q = 4; r2 = int(r / q); 
        if r2 < 2 or a <= 0.01: return
        k = _gk(r2); d = 2 * r2; x0, y0 = int(x - r), int(y - r); X0, Y0 = max(0, x0), max(0, y0); X1, Y1 = min(W, x0 + d * q), min(H, y0 + d * q)
        if X1 <= X0 or Y1 <= Y0: return
        g = cv2.resize(k, (d * q, d * q), interpolation=cv2.INTER_LINEAR)[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        lay = cv2.merge([cv2.convertScaleAbs(g, alpha=a * c / 255) for c in (col[2], col[1], col[0])]); roi = s.cv[Y0:Y1, X0:X1]; cv2.add(roi, lay, dst=roi)
    def flash(s, t0, d=0.22, col=(255, 255, 255), a=0.9):
        k = (s.t - t0) / d
        if 0 <= k < 1: q = a * (1 - k) ** 1.5; cv2.addWeighted(s.cv, 1 - q, np.full_like(s.cv, col[::-1]), q, 0, dst=s.cv)
    def fade(s, a):
        if a > 0.004: cv2.convertScaleAbs(s.cv, dst=s.cv, alpha=1 - clamp(a))
    def speed(s, a=0.5, n=40, col=(255, 255, 255), seed=0):
        r = random.Random(int(s.t * 18) + seed); lay = s.cv.copy()
        for _ in range(n):
            y = r.randint(0, H); x = r.randint(-300, W); L = r.randint(250, 900); cv2.line(lay, (x, y), (x + L, y), col, r.randint(2, 6), cv2.LINE_AA)
        cv2.addWeighted(lay, a, s.cv, 1 - a, 0, dst=s.cv)
    def radial(s, x, y, a=0.5, n=46, r0=420, col=(255, 255, 255)):
        x, y = s.P(x, y); r = random.Random(int(s.t * 14)); lay = s.cv.copy()
        for _ in range(n):
            an = r.uniform(0, 6.283); R0 = r0 * r.uniform(0.9, 1.4); w = r.uniform(0.006, 0.02); R1 = 2300
            p = np.array([[x + R0 * math.cos(an), y + R0 * math.sin(an)], [x + R1 * math.cos(an - w), y + R1 * math.sin(an - w)], [x + R1 * math.cos(an + w), y + R1 * math.sin(an + w)]], np.int32)
            cv2.fillPoly(lay, [p], col, cv2.LINE_AA)
        cv2.addWeighted(lay, a, s.cv, 1 - a, 0, dst=s.cv)
    def dust(s, t0, x, y, n=16, r=70, d=0.7, col=(205, 190, 170), seed=1):
        k = (s.t - t0) / d
        if not 0 <= k < 1: return
        rn = random.Random(seed)
        for i in range(n):
            an = rn.uniform(math.pi, 2 * math.pi); v = rn.uniform(0.6, 2.4) * r; px = x + math.cos(an) * v * out3(k); py = y + math.sin(an) * v * 0.45 * out3(k)
            s.fr(_puff(col), px, py, r * rn.uniform(0.5, 1.1) * (0.4 + k) / 100, alpha=0.7 * (1 - k) ** 1.3, tint=(1., 1., 1.))
    def fall(s, kind, n=70, sp=1.0, seed=3):
        rn = random.Random(seed)
        for i in range(n):
            z = rn.uniform(0.5, 1.4); v = {'snow': 110, 'leaf': 150, 'mote': -26}[kind] * z * sp; y = (rn.uniform(0, H + 60) + v * s.t) % (H + 60) - 30
            x = (rn.uniform(0, W) + 60 * math.sin(s.t * 0.9 + i) + (35 if kind != 'mote' else 6) * s.t * z) % (W + 40) - 20
            if kind == 'snow': cv2.circle(s.cv, (int(x), int(y)), int(2 + 3 * z), (255, 250, 245), -1, cv2.LINE_AA)
            elif kind == 'leaf':
                an = s.t * 120 * z + i * 40; cv2.ellipse(s.cv, (int(x), int(y)), (int(11 * z), int(5 * z)), an, 0, 360, [(40, 140, 240), (30, 90, 215), (60, 190, 245)][i % 3], -1, cv2.LINE_AA)
            else: s.glow(x, y, 16 * z, (255, 225, 160), 0.35 + 0.25 * math.sin(s.t * 2 + i), world=False)
    # --- text ---
    def text(s, txt, x, y, size, t0=None, t1=None, col=WHT, stroke=None, rot=0., f=F_TITLE, world=False, box=None, alpha=1., anim='pop'):
        k = 1.0
        if t0 is not None:
            if s.t < t0: return
            k = pop(s.t, t0) if anim == 'pop' else 1.0
            if anim == 'slam': u = clamp((s.t - t0) / 0.16); k = lerp(2.6, 1.0, in2(u)); alpha *= u
            if anim == 'fade': alpha *= clamp((s.t - t0) / 0.35)
        if t1 is not None:
            if s.t >= t1: return
            alpha *= clamp((t1 - s.t) / 0.12)
        im = text_fr(txt, size, col, stroke if stroke is not None else max(6, size // 9), f, box); s.fr(im, x, y, k, rot=rot, alpha=alpha, world=world, tint=(1., 1., 1.))
_gks = {}
def _gk(r):
    if r not in _gks:
        y, x = np.mgrid[0:2 * r, 0:2 * r].astype(np.float32); d = np.hypot(x - r, y - r) / r; _gks[r] = (255 * np.clip(1 - d, 0, 1) ** 2).astype(np.uint8)
    return _gks[r]
_pf = {}
def _puff(col):
    if col not in _pf: f = make_fr(np.zeros((8, 8, 4), np.uint8)); f.mips = [(1.0, _soft(200, 200, col[::-1], 200, 0.12))]; f.ax = f.ay = 100; _pf[col] = f
    return _pf[col]
@functools.lru_cache(800)
def text_fr(txt, size, col, stroke, fp, box):
    fn = font(fp, size); lines = txt.split('\n'); bbs = [fn.getbbox(l) for l in lines]; lh = int(size * 1.12)
    w = max(b[2] - b[0] for b in bbs); pad = stroke + 26 + (int(size * 0.35) if box else 0); hh = lh * len(lines)
    im = Image.new('RGBA', (w + 2 * pad, hh + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if box: d.rounded_rectangle([12, 12, im.width - 12, im.height - 12], int(size * 0.32), fill=box + (255,), outline=(255, 255, 255, 255), width=max(4, size // 14))
    if not box:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        for i, l in enumerate(lines): ds.text((im.width / 2, pad + lh * i + lh / 2 + 8), l, font=fn, fill=(0, 0, 0, 190), anchor='mm', stroke_width=stroke, stroke_fill=(0, 0, 0, 190))
        im = sh.filter(ImageFilter.GaussianBlur(7)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text((im.width / 2, pad + lh * i + lh / 2), l, font=fn, fill=col + (255,), anchor='mm', stroke_width=0 if box else stroke, stroke_fill=BLK + (255,))
    return make_fr(np.array(im), im.width / 2, im.height / 2)

# ---------- captions ----------
def chunk(words):
    out, cur = [], []
    for i, (w, a, b) in enumerate(words):
        cur.append((w, a, b)); nx = words[i + 1] if i + 1 < len(words) else None; L = len(' '.join(x[0] for x in cur))
        if nx is None or w[-1] in '.,?!:' or len(cur) >= 4 or L + len(nx[0]) > 22 or nx[1] - b > 0.35: out.append(cur); cur = []
    res = []
    for j, c in enumerate(out):
        e = out[j + 1][0][1] if j + 1 < len(out) else c[-1][2] + 0.5; res.append((c[0][1] - 0.03, min(e - 0.03, c[-1][2] + 0.45), c))
    return res
@functools.lru_cache(400)
def cap_fr(ws, act, size=78):
    fn = font(F_BLACK, size); sp = fn.getlength(' ') * 1.15; wd = [fn.getlength(w) for w in ws]; tot = sum(wd) + sp * (len(ws) - 1); pad = 34
    im = Image.new('RGBA', (int(tot) + 2 * pad, int(size * 1.35) + 2 * pad), (0, 0, 0, 0)); sh = im.copy(); ds = ImageDraw.Draw(sh); y = im.height / 2; x = pad
    for w, l in zip(ws, wd): ds.text((x, y + 7), w, font=fn, fill=(0, 0, 0, 210), anchor='lm', stroke_width=12, stroke_fill=(0, 0, 0, 210)); x += l + sp
    im = sh.filter(ImageFilter.GaussianBlur(6)); d = ImageDraw.Draw(im); x = pad
    for i, (w, l) in enumerate(zip(ws, wd)): d.text((x, y), w, font=fn, fill=(YEL if i == act else WHT) + (255,), anchor='lm', stroke_width=11, stroke_fill=BLK + (255,)); x += l + sp
    return make_fr(np.array(im), im.width / 2, im.height / 2)
def captions(c, chunks, y=968):
    for (a, b, ws) in chunks:
        if a <= c.t < b:
            act = 0
            for i, w in enumerate(ws):
                if c.t >= w[1] - 0.04: act = i
            c.fr(cap_fr(tuple(w[0].upper().rstrip('.,') for w in ws), act), 960, y, 0.86 + 0.14 * back((c.t - a) / 0.14), world=False); return

# ---------- render ----------
def _part(a):
    import subprocess
    draw, f0, f1, out = a; cv2.setNumThreads(1); c = Ctx()
    ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0', '-c:v', 'libx264',
                           '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE)
    for f in range(f0, f1): c.begin(f / FPS); draw(c, f / FPS); ff.stdin.write(c.cv.tobytes())
    ff.stdin.close()
    if ff.wait(): raise SystemExit(3)
def render(draw, dur, out, t0=0., workers=2):
    """every worker renders its own chunk to its own file, then the chunks are joined without re-encoding"""
    import subprocess
    from multiprocessing import Process
    a, b = int(t0 * FPS), int(dur * FPS); q = [a + (b - a) * i // workers for i in range(workers + 1)]; tmp = [f'{out}.p{i}.mp4' for i in range(workers)]
    ps = [Process(target=_part, args=((draw, q[i], q[i + 1], tmp[i]),)) for i in range(workers)]
    [p.start() for p in ps]; [p.join() for p in ps]
    if any(p.exitcode for p in ps): raise SystemExit(f'RENDER FAILED: worker exit codes {[p.exitcode for p in ps]}')   # a dead worker used to give a video without its middle
    open(out + '.txt', 'w').write(''.join(f"file '{p}'\n" for p in tmp))
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', out + '.txt', '-c', 'copy', out], check=True)
    for p in tmp + [out + '.txt']: os.remove(p)
