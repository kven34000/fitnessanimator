# scripts/<slug>.txt -> videos/<slug>/{script_en,vo_cast,vo_narrator}.py. python3 build_script.py [slug ...]  (no slug: only the table of sizes)
import sys, os, re, glob, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def parse(p):
    L = []
    for l in open(p):
        l = l.strip()
        if not l or l[0] == '#': continue
        m = re.match(r'(\[[^\]]+\]\s*)?(.*)', l); tag, body = m[1] or '', m[2]; parts = []
        for k, x in enumerate(re.split(r'\|(?=[NGHDWS]:)', body)):
            sp, tx = (x[0], x[2:]) if re.match(r'[NGHDWS]:', x) else ('N', x)
            if tx.strip(): parts.append((sp, tx.strip()))
        L.append((tag.strip(), parts))
    return L
def narr(L): return '\n'.join((t + ' ' if t and k == [q[0] for q in ps].index('N') else '') + s for t, ps in L if any(q[0] == 'N' for q in ps) for k, (sp, s) in enumerate(ps) if sp == 'N')
if __name__ == '__main__':
    tot = 0
    for p in sorted(glob.glob(f'{R}/_scripts/[0-9]*.txt')):
        n = os.path.basename(p)[:-4]; L = parse(p); w = sum(len(s.split()) for _, ps in L for _, s in ps); c = len(narr(L)); tot += c
        print(f'{n:20s} phrases {len(L):3d} words {w:4d} narrator chars {c} ~{w / 3.35 / 60 + .15:.1f} min, voices {"".join(sorted({q[0] for _, ps in L for q in ps}))}')
        if n in sys.argv[1:]:
            d = f'{R}/{n}'; os.makedirs(f'{d}/vo', exist_ok=True)
            open(f'{d}/script_en.py', 'w').write('# generated from _scripts by _story/build_script.py\n_L = ' + json.dumps([' '.join(s for _, s in ps) for _, ps in L], indent=0, ensure_ascii=False) + '\nSEG = []\n_t = 0.0\nfor s in _L:\n    SEG.append((round(_t, 2), s)); _t += len(s.split()) / 2.7 + 0.45\nDUR = round(_t + 1.5, 1)\n')
            open(f'{d}/vo/tts_text.txt', 'w').write(narr(L)); json.dump([[t, ps] for t, ps in L], open(f'{d}/vo/parts.json', 'w'), ensure_ascii=False, indent=0)
    print('narrator chars total', tot, 'credits', round(tot * .2))
