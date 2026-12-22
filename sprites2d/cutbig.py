# cutbig.py <png> <name> cols rows [min area]  - every big connected figure of the whole sheet, ordered by grid cell; limbs that cross a cell border stay whole
import cv2, numpy as np, sys, os
src, name, C, R = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); amin = int(sys.argv[5]) if len(sys.argv) > 5 else 30000
im = cv2.imread(src).astype(np.float32); H, W = im.shape[:2]; b, g, r = im[..., 0], im[..., 1], im[..., 2]; mx = np.maximum(r, b)
a = 1 - np.clip((g - mx - 25) / 65, 0, 1); out = np.dstack([b, np.where(g > mx, mx, g), r, a * 255]).clip(0, 255).astype(np.uint8)
n, l, s, c = cv2.connectedComponentsWithStats((out[..., 3] > 60).astype(np.uint8)); big = [i for i in range(1, n) if s[i, 4] > amin]
big.sort(key=lambda i: (int(c[i][1] * R // H), c[i][0])); D = os.path.dirname(os.path.abspath(__file__)) + f'/spr/{name}'; os.makedirs(D, exist_ok=True); [os.remove(f'{D}/{f}') for f in os.listdir(D) if f.endswith('.png')]
for k, i in enumerate(big):
    x, y, w, h = s[i, :4]; m = cv2.dilate((l[y:y + h, x:x + w] == i).astype(np.uint8), np.ones((3, 3))); q = out[y:y + h, x:x + w].copy(); q[m == 0] = 0; cv2.imwrite(f'{D}/f{k}.png', q)
print(name, len(big), 'of', C * R)
