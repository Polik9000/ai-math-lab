"""Area B, second pass: (a) MAW = BS + 2 on raw data n=1..20; (b) symmetric joint distributions
#{s=i,t=j} = #{s=j,t=i}; (c) equidistribution restricted to classes (Lyndon words, palindromes, primitive words)."""
import numpy as np, itertools
names = open('b_names.txt').read().split(); K = len(names); ix = {s: i for i, s in enumerate(names)}
def load(n): return np.fromfile(f'../results/raw/w{n}.bin', dtype=np.uint16).reshape(1 << n, K).astype(np.int64)
bad = 0; tot = 0
for n in range(1, 21):
    X = load(n); tot += len(X); bad += int((X[:, ix['MAW']] != X[:, ix['BS']] + 2).sum())
print(f'(a) MAW=BS+2 on n=1..20: words {tot}, failures {bad}')
D = {n: load(n) for n in range(2, 15)}
skip = {'ONES', 'INV', 'MAJ'}
print('(b) symmetric joint distributions (n=2..14):')
for i, j in itertools.combinations(range(K), 2):
    ok = True
    for n, X in D.items():
        M = np.zeros((300, 300), dtype=np.int64); np.add.at(M, (X[:, i], X[:, j]), 1)
        if not np.array_equal(M, M.T): ok = False; break
    if ok: print('   ', names[i], names[j], 'identical pointwise' if all(np.array_equal(X[:, i], X[:, j]) for X in D.values()) else '')
print('(c) equidistribution within classes (n=2..14):')
def rev(n):
    x = np.arange(1 << n); r = np.zeros_like(x)
    for b in range(n): r |= ((x >> b) & 1) << (n-1-b)
    return r
classes = {'Lyndon': lambda X, n: X[:, ix['CFL']] == 1, 'palindrome': lambda X, n: X[:, ix['LPF']] == n,
           'primitive': lambda X, n: X[:, ix['ROT']] == n, 'unbordered': lambda X, n: X[:, ix['BORD']] == 0}
for cname, cf in classes.items():
    for i, j in itertools.combinations(range(K), 2):
        if all(np.array_equal(np.bincount(X[cf(X, n), i], minlength=400), np.bincount(X[cf(X, n), j], minlength=400)) for n, X in D.items()):
            if not all(np.array_equal(X[cf(X, n), i], X[cf(X, n), j]) for n, X in D.items()):
                print(f'    {cname}: {names[i]} ~ {names[j]}')
