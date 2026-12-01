# Resolve nested/overlapping loc()/pan() ranges: the innermost (latest-starting) background wins,
# the outer one resumes after it. Exec at the end of a timeline.
_bg = [e for e in R.EL if e['k'] in ('loc', 'bgpan')]
_b = sorted(set([e['t0'] for e in _bg] + [e['t1'] for e in _bg]))
_segs = []
for _a, _c in zip(_b, _b[1:]):
    _m = (_a + _c) / 2
    _cov = [e for e in _bg if e['t0'] <= _m < e['t1']]
    if not _cov: continue
    _e = max(_cov, key=lambda e: (e['t0'], -e['t1']))
    if _segs and _segs[-1][2] is _e and abs(_segs[-1][1] - _a) < 1e-6: _segs[-1][1] = _c
    else: _segs.append([_a, _c, _e])
R.EL[:] = [e for e in R.EL if e['k'] not in ('loc', 'bgpan')]
for _a, _c, _e in reversed(_segs):
    _n = dict(_e); _n['t0'] = _a; _n['t1'] = _c
    if _n['k'] == 'loc': _n['seq'] = [(_a, _e['seq'][-1][1])]
    R.EL.insert(0, _n)
