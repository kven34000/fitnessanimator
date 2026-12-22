# cut2.py <png> <spr name> <n|0> [rows] [gap]  - figures by connected components after a dilation of <gap> px (pairs: bigger gap keeps two people together); 0 = every component bigger than 12 % of the biggest
# ordered by rows: a new row starts when the vertical centres jump; keeps all pixels of the group
import cv2, numpy as np, sys, os
src, name, N = sys.argv[1], sys.argv[2], int(sys.argv[3]); gap = int(sys.argv[4]) if len(sys.argv) > 4 else 10
im = cv2.imread(src).astype(np.float32); H, W = im.shape[:2]; b, g, r = im[..., 0], im[..., 1], im[..., 2]; mx = np.maximum(r, b)
a = 1 - np.clip((g - mx - 25) / 65, 0, 1); out = np.dstack([b, np.where(g > mx, mx, g), r, a * 255]).clip(0, 255).astype(np.uint8)
m = (a > .5).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); d = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * gap + 1, 2 * gap + 1)))
n, lab, st, ce = cv2.connectedComponentsWithStats(d); ar = [(st[i, 4], i) for i in range(1, n)]; ar.sort(reverse=True)
keep = [i for s, i in ar if s > .12 * ar[0][0]] if N == 0 else [i for s, i in ar[:N]]
B = sorted([(st[i, 1] + st[i, 3] / 2, i) for i in keep]); rows = [[B[0]]]
for y, i in B[1:]:
    if y - rows[-1][0][0] > H * .12: rows.append([])
    rows[-1].append((y, i))
D = os.path.dirname(os.path.abspath(__file__)) + f'/spr/{name}'; os.makedirs(D, exist_ok=True); [os.remove(f'{D}/{f}') for f in os.listdir(D) if f.startswith('f') and f.endswith('.png')]
k = 0
for R in rows:
    for _, i in sorted(R, key=lambda q: st[q[1], 0]):
        x, y, w, h = st[i, :4]; s = out[y:y + h, x:x + w].copy(); s[..., 3] = np.where(lab[y:y + h, x:x + w] == i, s[..., 3], 0); ys, xs = np.nonzero(s[..., 3] > 60); s = s[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; cv2.imwrite(f'{D}/f{k}.png', s); k += 1
print(name, k, [len(R) for R in rows])
