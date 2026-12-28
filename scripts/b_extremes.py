"""List maximizers of MAW and UB (as 0/1 strings) for given n; shifted equidistribution search."""
import sys, numpy as np, itertools
names = open('b_names.txt').read().split(); K = len(names)
def load(n): return np.fromfile(f'../results/raw/w{n}.bin', dtype=np.uint16).reshape(1 << n, K).astype(np.int64)
def s(x, n): return ''.join(str((x >> i) & 1) for i in range(n))
for n in (7, 8, 9, 12, 15):
    X = load(n)
    for st in ('MAW', 'UB'):
        v = X[:, names.index(st)]; m = v.max()
        print(n, st, 'max', m, sorted(s(x, n) for x in np.nonzero(v == m)[0])[:12])
print('== shifted / reflected equidistribution, n=1..14 ==')
D = {n: load(n) for n in range(1, 15)}
H = lambda a: np.bincount(a + 50, minlength=700)
for i, j in itertools.permutations(range(K), 2):
    for c in range(-3, 4):
        if all(np.array_equal(H(D[n][:, i]), H(D[n][:, j] + c)) for n in D) and not (c == 0 and i > j):
            print(f'  {names[i]} ~ {names[j]} + {c}')
        if all(np.array_equal(H(D[n][:, i]), H(n + c - D[n][:, j])) for n in D) and i < j:
            print(f'  {names[i]} ~ n + {c} - {names[j]}')
