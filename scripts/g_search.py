"""Area G search: affine bounds X >= a*K + b*n + c and X <= a*K + b*n + c (a in -3..3, b in -2..2, small c)
holding on all sets with {0,n} ⊆ A ⊆ [0,n], K = |A| >= 3, n in [N0, N1], tight for every n, plus pairwise
bounds X - Y and X + Y that are affine in K and n. Prints the number of equality cases per n (for OEIS).
Usage: python3 g_search.py rows.bin N0 N1"""
import sys, itertools
import numpy as np
names = open('g_names.txt').read().split(); NS = len(names)
r = np.fromfile(sys.argv[1], dtype=np.uint16).reshape(-1, NS).astype(np.int64)
N0, N1 = int(sys.argv[2]), int(sys.argv[3])
r = r[(r[:, 0] >= N0) & (r[:, 0] <= N1) & (r[:, 1] >= 3)]
col = {nm: r[:, i] for i, nm in enumerate(names)}
K, N = col['K'], col['N']
SKIP = {'N', 'K', 'SM', 'DD', 'H2', 'E2'}
stats = [nm for nm in names if nm not in SKIP]
exprs = {nm: col[nm] for nm in stats}
for a, b in itertools.combinations(stats, 2):
    exprs[f'{a}-{b}'] = col[a] - col[b]
    exprs[f'{a}+{b}'] = col[a] + col[b]
out = []
for name, v in exprs.items():
    for a in range(-3, 4):
        for b in range(-2, 3):
            w = v - a * K - b * N
            for kind, f in (('>=', np.min), ('<=', np.max)):
                cval = int(f(w))
                eq = (w == cval)
                per = [int(eq[N == n].sum()) for n in range(N0, N1 + 1)]
                if min(per) > 0:
                    out.append((name, kind, a, b, cval, per))
# keep, for each (name, kind), only the bounds with the fewest (a,b) complexity among those found
seen = set()
for name, kind, a, b, cval, per in sorted(out, key=lambda t: (t[0], t[1], abs(t[2]) + abs(t[3]))):
    if (name, kind) in seen: continue
    seen.add((name, kind))
    print(f'  {name} {kind} {a}K {b:+d}n {cval:+d}   #eq per n {per}')
