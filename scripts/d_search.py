"""Area D search over all numerical semigroups of genus g in [G0, G1] (discovery).
 (1) pairs of statistics X, Y with the same distribution on every genus, also after a shift
     X ~ Y + c, a mirror X ~ g - Y + c, and refined jointly with M (multiplicity) or F;
 (2) symmetric joint distributions (X, Y) ~ (Y, X);
 (3) pointwise bounds of X - Y and X + Y - g that do not depend on g, with the number of equality cases;
 (4) per-statistic sequences (max, #argmax, min, #argmin, sum) for OEIS lookups.
Usage: python3 d_search.py rows.bin G0 G1
"""
import sys
import itertools
import numpy as np

names = open('d_names.txt').read().split()
K = len(names)
rows = np.fromfile(sys.argv[1], dtype=np.uint16).reshape(-1, K).astype(np.int64)
G0, G1 = int(sys.argv[2]), int(sys.argv[3])
data = {g: rows[rows[:, 0] == g] for g in range(G0, G1 + 1)}
SKIP = {'G', 'DG', 'IR'}  # genus itself and two sanity-check statistics (DG = g, IR = 2g - c)
idx = [i for i in range(K) if names[i] not in SKIP]
ig, im, iF = names.index('G'), names.index('M'), names.index('F')


def hist(v, off=0):
    v = v + off
    if v.min() < 0:
        return None
    return tuple(np.bincount(v, minlength=200))


def same(i, j, f=lambda d, g: d, h=lambda d, g: d):
    for g, d in data.items():
        a, b = f(d[:, i], g), h(d[:, j], g)
        if a.min() < 0 or b.min() < 0:
            return False
        if not np.array_equal(np.bincount(a, minlength=300), np.bincount(b, minlength=300)):
            return False
    return True


print(f'== {sum(len(d) for d in data.values())} semigroups, genus {G0}..{G1}')
print('== (1) equidistributions')
for i, j in itertools.combinations(idx, 2):
    if all(np.array_equal(d[:, i], d[:, j]) for d in data.values()):
        print(f'  {names[i]} == {names[j]} pointwise')
        continue
    for c in range(-3, 4):
        if same(i, j, h=lambda b, g, c=c: b + c):
            ref_m = same(i, j, f=lambda a, g: a * 64 + 0, h=lambda b, g, c=c: (b + c) * 64) and all(
                np.array_equal(np.bincount((d[:, i]) * 64 + d[:, im], minlength=20000),
                               np.bincount((d[:, j] + c) * 64 + d[:, im], minlength=20000)) for d in data.values())
            ref_f = all(np.array_equal(np.bincount((d[:, i]) * 64 + d[:, iF], minlength=20000),
                                       np.bincount((d[:, j] + c) * 64 + d[:, iF], minlength=20000)) for d in data.values())
            print(f'  {names[i]} ~ {names[j]} + {c}   refined by M: {ref_m}  by F: {ref_f}')
    for c in range(-3, 4):
        if same(i, j, h=lambda b, g, c=c: g - b + c):
            print(f'  {names[i]} ~ g - {names[j]} + {c}')
print('== (2) symmetric joint distributions')
for i, j in itertools.combinations(idx, 2):
    if all(np.array_equal(d[:, i], d[:, j]) for d in data.values()):
        continue
    if all(np.array_equal(np.bincount(d[:, i] * 256 + d[:, j], minlength=65536),
                          np.bincount(d[:, j] * 256 + d[:, i], minlength=65536)) for d in data.values()):
        print(f'  ({names[i]}, {names[j]}) symmetric')
print('== (3) pointwise bounds independent of g (with #equality per genus)')
for i, j in itertools.permutations(idx, 2):
    if i > j:
        continue
    for expr, f in (('-', lambda d, g: d[:, i] - d[:, j]), ('+ g', lambda d, g: d[:, i] + d[:, j] - g)):
        vals = [f(d, g) for g, d in data.items()]
        his = {int(v.max()) for v in vals}
        los = {int(v.min()) for v in vals}
        label = f'{names[i]} - {names[j]}' if expr == '-' else f'{names[i]} + {names[j]} - g'
        if len(his) == 1:
            h = his.pop()
            eq = [int((v == h).sum()) for v in vals]
            print(f'  {label} <= {h}   #eq {eq}')
        if len(los) == 1:
            lo = los.pop()
            eq = [int((v == lo).sum()) for v in vals]
            print(f'  {label} >= {lo}   #eq {eq}')
print('== (4) per-statistic sequences')
for i in idx:
    mx = [int(d[:, i].max()) for d in data.values()]
    cmx = [int((d[:, i] == m).sum()) for d, m in zip(data.values(), mx)]
    mn = [int(d[:, i].min()) for d in data.values()]
    cmn = [int((d[:, i] == m).sum()) for d, m in zip(data.values(), mn)]
    sm = [int(d[:, i].sum()) for d in data.values()]
    print(f'  {names[i]}: max {mx}\n      #argmax {cmx}\n      min {mn} #argmin {cmn}\n      sum {sm}')
