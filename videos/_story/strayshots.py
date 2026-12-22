# finds shots shorter than 0.4 s (a flash of a wrong picture). python3 strayshots.py video.mp4
import cv2, sys, numpy as np
v = cv2.VideoCapture(sys.argv[1]); fps = v.get(5); P = []; cuts = []; n = 0
while True:
    ok, f = v.read()
    if not ok: break
    g = cv2.resize(f, (64, 36), interpolation=cv2.INTER_AREA).astype(np.int16)[:29]; P.append(g); n += 1
d = [0] + [float(np.abs(P[i] - P[i - 1]).mean()) for i in range(1, n)]
cuts = [i for i in range(1, n) if d[i] > 22 and d[i] > 2.5 * np.median(d[max(0, i - 12):i + 13])]
print(len(cuts), 'cuts; shortest:', sorted((round((b - a) / fps, 2), round(a / fps, 2)) for a, b in zip(cuts, cuts[1:]))[:14])
for i in range(3, n - 12):   # leaves and comes back: A B A
    for L in (1, 2, 3, 4, 5, 6):
        if d[i] > 14 and np.abs(P[i + L] - P[i - 1]).mean() < .35 * d[i] and np.abs(P[i + L - 1] - P[i - 1]).mean() > 14: print('flash', round(i / fps, 2), L, 'frames'); break
