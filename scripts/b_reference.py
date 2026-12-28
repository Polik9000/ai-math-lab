"""Independent brute-force reference for b_wordstats.c (small n). Usage: python b_reference.py n file.bin"""
import sys, numpy as np
n = int(sys.argv[1]); X = np.fromfile(sys.argv[2], dtype=np.uint16).reshape(1 << n, -1)
names = open('b_names.txt').read().split()
def facs(w): return {w[i:j] for i in range(len(w)) for j in range(i+1, len(w)+1)}
def borders(u): return [u[:k] for k in range(1, len(u)) if u[:k] == u[-k:]]
def occ(w, u): return sum(w[i:i+len(u)] == u for i in range(len(w)-len(u)+1))
def prim(u): return not any(len(u) % d == 0 and u[:d]*(len(u)//d) == u for d in range(1, len(u)))
def lyn(u): return all(u < u[i:] for i in range(1, len(u)))  # with '0'<'1', u < proper suffix
def closed(u): return len(u) <= 1 or any(occ(u, b) == 2 for b in borders(u))
from functools import lru_cache
@lru_cache(None)
def priv(u): return len(u) <= 1 or any(priv(b) and occ(u, b) == 2 for b in borders(u))
def maw(w):
    F = facs(w) | {''}; c = 0
    for L in range(1, len(w)+2):
        for x in range(1 << L):
            s = format(x, f'0{L}b')
            if s not in F and s[1:] in F and s[:-1] in F: c += 1
    return c
def runs(w):
    n = len(w); R = set()
    for i in range(n):
        for j in range(i+2, n+1):
            u = w[i:j]; p = next(p for p in range(1, len(u)+1) if all(u[k] == u[k+p] for k in range(len(u)-p)))
            if len(u) >= 2*p and (i == 0 or w[i-1] != w[i-1+p]) and (j == n or w[j] != w[j-p]): R.add((i, j))
    return len(R)
ref = {
 'D': lambda w: len(facs(w)), 'P': lambda w: sum(u == u[::-1] for u in facs(w)),
 'S': lambda w: sum(len(u) % 2 == 0 and u[:len(u)//2] == u[len(u)//2:] for u in facs(w)),
 'LY': lambda w: sum(lyn(u) for u in facs(w)), 'UB': lambda w: sum(not borders(u) for u in facs(w)),
 'CL': lambda w: sum(closed(u) for u in facs(w)), 'PV': lambda w: sum(priv(u) for u in facs(w)),
 'PM': lambda w: sum(prim(u) for u in facs(w)), 'MAW': maw, 'RUNS': runs,
 'UNI': lambda w: sum(occ(w, u) == 1 for u in facs(w)),
 'RS': lambda w: sum((u+'0' in F and u+'1' in F) for F in [facs(w) | {''}] for u in F),
}
bad = {k: 0 for k in ref}
for x in range(1 << n):
    w = ''.join(str((x >> i) & 1) for i in range(n))
    for k, f in ref.items():
        if f(w) != X[x, names.index(k)]: bad[k] += 1
print(f'n={n}: mismatches vs reference', bad)
