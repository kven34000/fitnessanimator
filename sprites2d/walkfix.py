# second half of a walk cycle (other arm in front): torso of one phase on the legs of another. Run once from sprites2d/spr
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def comp(torso, legs, out, hem_t, hem_l, off=0):
    A = np.array(Image.open(torso).convert('RGBA')); B = np.array(Image.open(legs).convert('RGBA'))
    yt, yl = int(A.shape[0] * hem_t), int(B.shape[0] * hem_l)
    L = B.copy(); L[:yl] = 0; lab, n = ndi.label(L[..., 3] > 60); keep = set(np.unique(lab[-60:])) - {0}; m = ndi.binary_dilation(np.isin(lab, list(keep)), iterations=2); L[..., 3] = L[..., 3] * m
    T = A.copy(); r, g, b, a = [T[..., i].astype(int) for i in range(4)]
    skin = (r > 90) & (r - b > 25) & (g > 55) & (a > 200); low = np.zeros_like(skin); low[yt:int(A.shape[0] * .64)] = 1
    lab, n = ndi.label(skin & low); sz = ndi.sum(skin & low, lab, range(1, n + 1)); hand = ndi.binary_dilation(ndi.binary_fill_holes(np.isin(lab, [i + 1 for i, s in enumerate(sz) if s > 250])), iterations=4)
    ok = np.zeros(skin.shape, bool); ok[:yt] = 1; T[..., 3] = T[..., 3] * (ok | hand)
    def hip(X, y): xs = np.nonzero(X[y, :, 3] > 128)[0]; return (xs.min() + xs.max()) / 2
    dark = lambda X, y: np.nonzero((X[y:y + 14, :, 3] > 200).all(0) & (X[y:y + 14, :, :3].max(2) < 60).all(0))[0]
    ha, hb = np.median(dark(A, yt + 6)), np.median(dark(B, yl + 6)); dx = int(hb - ha) + off; dy = yl - yt
    pad = 200; H, W = B.shape[0] + pad, B.shape[1] + 2 * pad; C = Image.new('RGBA', (W, H)); C.alpha_composite(Image.fromarray(L), (pad, pad)); C.alpha_composite(Image.fromarray(T), (pad + dx, pad + dy)); C = C.crop(C.getbbox()); C.save(out); print(out, C.size, dx, dy)
if __name__ == '__main__': comp('teenwalk2/f5.png', 'teenwalk2/f4.png', 'teenwalk2/f8.png', .545, .55, 14)
