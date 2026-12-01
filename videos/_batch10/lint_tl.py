# check loc()/pan() coverage: overlaps and gaps; card first line length
import re, sys
for p in sys.argv[1:]:
    s = open(p).read()
    L = []
    for m in re.finditer(r"^(?:loc|pan)\((S\[(\d+)\]|w\((\d+), ([\d.]+)\)), (S\[(\d+)\]|DUR|w\((\d+), ([\d.]+)\))", s, re.M):
        a = float(m.group(2)) if m.group(2) else float(m.group(3)) + float(m.group(4))
        b = 999 if m.group(5) == 'DUR' else (float(m.group(6)) if m.group(6) else float(m.group(7)) + float(m.group(8)))
        L.append((a, b, m.group(0)[:40]))
    L.sort()
    for (a0, b0, t0), (a1, b1, t1) in zip(L, L[1:]):
        if a1 < b0 - 1e-6: print(p, 'OVERLAP', t0, '|', t1)
        if a1 > b0 + 1e-6: print(p, 'GAP', t0, '|', t1)
    for m in re.finditer(r"card\(.*?\[(.*?)\]\)", s):
        ls = re.findall(r"'([^']*)'", m.group(1))
        if ls and len(ls[0]) > 10: print(p, 'CARD1', ls[0])
        for x in ls[1:]:
            if len(x) > 21: print(p, 'CARDn', x)
