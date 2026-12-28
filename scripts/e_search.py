"""Area E search over all partitions of n in [N0, N1] (discovery).
 (1) equidistributed pairs X ~ Y + c (c in -2..2), flagged when explained pointwise (X = Y, or X(l) = Y(l')
     with l' the conjugate); for unexplained pairs, the third statistics Z for which (X, Z) ~ (Y + c, Z) too;
 (2) symmetric joint distributions (X, Y) ~ (Y, X) not explained by conjugation;
 (3) equal totals: sum over partitions of n of X equals that of Y + c*p(n) for every n, without equidistribution.
Usage: python3 e_search.py rows.bin N0 N1
"""
import sys
import itertools
import numpy as np

names = open('e_names.txt').read().split()
NS = len(names)
rows = np.fromfile(sys.argv[1], dtype=np.uint16).reshape(-1, 2 * NS).astype(np.int64)
N0, N1 = int(sys.argv[2]), int(sys.argv[3])
data = {n: rows[rows[:, 0] == n] for n in range(N0, N1 + 1)}
SKIP = {'N', 'H1'}
idx = [i for i in range(NS) if names[i] not in SKIP]


def eqdist(cols_a, cols_b):
    for d in data.values():
        a = d[:, cols_a] if isinstance(cols_a, int) else cols_a(d)
        b = d[:, cols_b] if isinstance(cols_b, int) else cols_b(d)
        if a.min() < 0 or b.min() < 0:
            return False
        if not np.array_equal(np.bincount(a, minlength=1024), np.bincount(b, minlength=1024)):
            return False
    return True


def pointwise(f, g):
    return all(np.array_equal(f(d), g(d)) for d in data.values())


print(f'== {sum(len(d) for d in data.values())} partitions, n = {N0}..{N1}')
print('== (1) equidistributions')
for i, j in itertools.combinations(idx, 2):
    for c in range(-2, 3):
        if not eqdist(i, lambda d, j=j, c=c: d[:, j] + c):
            continue
        same = pointwise(lambda d: d[:, i], lambda d: d[:, j] + c)
        conj = pointwise(lambda d: d[:, i], lambda d: d[:, NS + j] + c)
        tag = 'identical' if same else ('conjugation' if conj else 'UNEXPLAINED')
        line = f'  {names[i]} ~ {names[j]}{"%+d" % c if c else ""}   [{tag}]'
        if tag == 'UNEXPLAINED':
            ref = [names[z] for z in idx if z not in (i, j) and eqdist(lambda d, z=z: d[:, i] * 256 + d[:, z],
                                                                     lambda d, z=z: (d[:, j] + c) * 256 + d[:, z])]
            line += f'  refined by: {ref}'
        print(line)
print('== (2) symmetric joint distributions')
for i, j in itertools.combinations(idx, 2):
    if eqdist(lambda d: d[:, i] * 256 + d[:, j], lambda d: d[:, j] * 256 + d[:, i]):
        if pointwise(lambda d: d[:, i], lambda d: d[:, j]):
            continue
        conj = pointwise(lambda d: d[:, i], lambda d: d[:, NS + j]) and pointwise(lambda d: d[:, j], lambda d: d[:, NS + i])
        print(f'  ({names[i]}, {names[j]}) symmetric   [{"conjugation" if conj else "UNEXPLAINED"}]')
print('== (3) equal totals without equidistribution')
for i, j in itertools.permutations(idx, 2):
    if i > j:
        continue
    diffs = {int((d[:, i].sum() - d[:, j].sum())) for d in data.values()}
    if len(diffs) == 1 and not eqdist(i, j):
        print(f'  sum {names[i]} = sum {names[j]} {"%+d" % diffs.pop() if 0 not in diffs else ""}')
    else:
        per = {int((d[:, i].sum() - d[:, j].sum())) // len(d) if (d[:, i].sum() - d[:, j].sum()) % len(d) == 0 else None for d in data.values()}
        if len(per) == 1 and None not in per and 0 not in per:
            print(f'  sum {names[i]} = sum {names[j]} + {per.pop()} * p(n)')
