"""Area E: refinements of Euler's theorem. For n in [N0, N1] compare the distribution of statistic X on
partitions into distinct parts with the distribution of statistic Y (+c) on partitions into odd parts.
Also within each class: equidistributed pairs not explained pointwise.
Usage: python3 e_euler.py rows.bin N0 N1"""
import sys, itertools
import numpy as np
names = open('e_names.txt').read().split(); NS = len(names)
rows = np.fromfile(sys.argv[1], dtype=np.uint16).reshape(-1, 2 * NS).astype(np.int64)
N0, N1 = int(sys.argv[2]), int(sys.argv[3])
iK, iD, iEV = names.index('K'), names.index('D'), names.index('EV')
dist = {n: rows[(rows[:, 0] == n) & (rows[:, iK] == rows[:, iD])] for n in range(N0, N1 + 1)}
odd = {n: rows[(rows[:, 0] == n) & (rows[:, iEV] == 0)] for n in range(N0, N1 + 1)}
SKIP = {'N', 'H1'}
idx = [i for i in range(NS) if names[i] not in SKIP]
def h(v): return np.bincount(v, minlength=1024) if v.min() >= 0 else None
print(f'== n={N0}..{N1}: {sum(len(d) for d in dist.values())} distinct, {sum(len(d) for d in odd.values())} odd partitions')
print('== X on distinct ~ Y + c on odd')
for i in idx:
    for j in idx:
        for c in range(-2, 3):
            ok = True
            for n in dist:
                a, b = h(dist[n][:, i]), h(odd[n][:, j] + c)
                if a is None or b is None or not np.array_equal(a, b): ok = False; break
            if ok: print(f'  {names[i]}(distinct) ~ {names[j]}(odd){"%+d" % c if c else ""}')
for label, cls in (('distinct', dist), ('odd', odd)):
    print(f'== within {label}: X ~ Y + c not pointwise')
    for i, j in itertools.combinations(idx, 2):
        for c in range(-2, 3):
            ok = all((h(d[:, i]) is not None and h(d[:, j] + c) is not None and np.array_equal(h(d[:, i]), h(d[:, j] + c))) for d in cls.values())
            if ok and not all(np.array_equal(d[:, i], d[:, j] + c) for d in cls.values()):
                print(f'  {names[i]} ~ {names[j]}{"%+d" % c if c else ""}')
