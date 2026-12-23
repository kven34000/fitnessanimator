# shortshots.py video... : stray frames (a picture that shows for 1-4 frames between two calm shots), loudness and length
import sys, subprocess, numpy as np, re
for v in sys.argv[1:]:
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vf', 'scale=96:54', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, 54, 96).astype(np.int16); D = lambda i, j: np.abs(a[i] - a[j]).mean(); d = np.abs(np.diff(a, axis=0)).mean((1, 2)); cuts = [i + 1 for i in range(len(d)) if d[i] > 18]; bad = []
    for x, y in zip(cuts, cuts[1:]):
        if y - x <= 4 and x > 3 and y < len(a) - 4 and d[x - 4:x - 1].max() < 10 and d[y:y + 3].max() < 10 and (y - x == 1 or d[x:y - 1].max() < 10): bad.append((round(x / 30, 2), y - x, 'returns' if D(x - 1, y) < 14 else ''))
    e = subprocess.run(['ffmpeg', '-nostdin', '-i', v, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]; P = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1]
    print(v.split('/')[-2], f'{len(a) / 30:.1f}s', 'LUFS', I, 'peak', P, 'stray:', bad)
