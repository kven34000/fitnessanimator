# cutcell.py <png> <spr name> <cols> <rows> [keepframe]  - plain grid cut (bars, trunks and tables that touch the neighbours); every frame keeps the full cell when keepframe=1
import cv2, numpy as np, sys, os
src, name, C, R = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); full = len(sys.argv) > 5
im = cv2.imread(src).astype(np.float32); H, W = im.shape[:2]; b, g, r = im[..., 0], im[..., 1], im[..., 2]; mx = np.maximum(r, b)
a = 1 - np.clip((g - mx - 25) / 65, 0, 1); out = np.dstack([b, np.where(g > mx, mx, g), r, a * 255]).clip(0, 255).astype(np.uint8)
D = os.path.dirname(os.path.abspath(__file__)) + f'/spr/{name}'; os.makedirs(D, exist_ok=True); [os.remove(f'{D}/{f}') for f in os.listdir(D) if f.startswith('f') and f.endswith('.png')]
for k in range(C * R):
    y, x = divmod(k, C); s = out[y * H // R:(y + 1) * H // R, x * W // C:(x + 1) * W // C].copy(); ys, xs = np.nonzero(s[..., 3] > 60)
    if not full: s = s[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    cv2.imwrite(f'{D}/f{k}.png', s); print(k, s.shape[:2], end=' ')
print(name)
