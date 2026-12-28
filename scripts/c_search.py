"""Area C search on trees: all ordered pairs (X,Y) with X <= Y on every tree with n in [4, nmax],
plus X <= Y + c (c small constant) and X*Y vs Z products. Prints equality statistics.
Usage: python c_search.py data.npz"""
import sys, numpy as np, itertools
d = np.load(sys.argv[1]); X = d['X']; names = list(d['names']); ix = {s: i for i, s in enumerate(names)}
n = X[:, ix['n']]; sel = n >= 4; X = X[sel]; n = n[sel]; g6 = d['g6'][sel]
K = len(names)
print('== X <= Y on all trees with 4 <= n <= max ==')
res = []
for i, j in itertools.permutations(range(K), 2):
    a, b = X[:, i], X[:, j]
    if (a <= b).all() and not (a == b).all():
        eq = (a == b); per_n = [int(eq[n == k].sum()) for k in range(4, n.max()+1)]
        res.append((names[i], names[j], per_n))
for r in res: print(f'  {r[0]} <= {r[1]}   equality count per n=4..: {r[2]}')
