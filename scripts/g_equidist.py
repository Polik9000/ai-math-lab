"""Area G: pairs of statistics X, Y (and shifts Y+c) with the same distribution over all sets
{0,n} ⊆ A ⊆ [0,n] for every n in [N0, N1], but not equal pointwise and not explained by the reflection
A -> n - A (which preserves every statistic here except possibly none). Also refined by K.
Usage: python3 g_equidist.py rows.bin N0 N1"""
import sys, itertools
import numpy as np
names = open('g_names.txt').read().split(); NS = len(names)
r = np.fromfile(sys.argv[1], dtype=np.uint16).reshape(-1, NS).astype(np.int64)
N0, N1 = int(sys.argv[2]), int(sys.argv[3])
SKIP = {'N', 'SM', 'E2'}
idx = [i for i in range(NS) if names[i] not in SKIP]
by_n = {n: r[r[:, 0] == n] for n in range(N0, N1 + 1)}
def h(v): return np.bincount(v - v.min(), minlength=1) if len(v) else v, v.min()
for i, j in itertools.permutations(idx, 2):
    for c in range(-3, 4):
        ok = True
        for n, R in by_n.items():
            a, b = R[:, i], R[:, j] + c
            if b.min() < 0 or not np.array_equal(np.sort(a), np.sort(b)): ok = False; break
        if ok and not all(np.array_equal(R[:, i], R[:, j] + c) for R in by_n.values()):
            refK = all(np.array_equal(np.sort(R[R[:, 1] == k][:, i]), np.sort(R[R[:, 1] == k][:, j] + c)) for R in by_n.values() for k in set(R[:, 1]))
            print(f'{names[i]} ~ {names[j]}{c:+d}  refined by K: {refK}')
