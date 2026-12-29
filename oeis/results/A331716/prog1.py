#!/usr/bin/env python3
"""A331716, metoda 1: matice = mnozina ruznych neprazdnych radku (podmnozin [n]), kazdy sloupec ma 3 jednicky; pocitaji se
drahy S_n na sloupcich. All(l) = pocet tau-invariantnich mnozin radku (sloupce smi byt stejne) = koeficient u prod x_c^3
v soucinu pres drahy podmnozin (1+prod x_c^w). Ruznost sloupcu: inverzni plethysmus p_i -> x^i - x^(2i) (viz A326949).
numpy int64; velikost hlidana soucasnym vypoctem v plovouci carce."""
import sys, numpy as np
from math import factorial, comb
from fractions import Fraction
from collections import Counter
def parts(n, m=None):
    m = m or n
    if n == 0: yield []; return
    for k in range(min(n, m), 0, -1):
        for r in parts(n-k, k): yield [k] + r
def All(l):
    n = sum(l); r = len(l)
    if r == 0: return 1
    st, cyc = 0, []; tau = [0]*n
    for x in l: cyc.append(sum(1 << (st+i) for i in range(x))); [tau.__setitem__(st+i, st+(i+1) % x) for i in range(x)]; st += x
    seen = bytearray(1 << n); a = np.zeros((4,)*r, dtype=np.int64); a[(0,)*r] = 1
    for s in range(1, 1 << n):
        if seen[s]: continue
        L = 0; x = s
        while not seen[x]:
            seen[x] = 1; L += 1; y = 0; z = x
            while z: b = z & -z; y |= 1 << tau[b.bit_length()-1]; z ^= b
            x = y
        w = [L * (s & c).bit_count() // k for c, k in zip(cyc, l)]
        if max(w) > 3: continue
        hi = tuple(slice(q, None) for q in w); lo = tuple(slice(0, 4-q) for q in w)
        b = a[lo].copy(); a[hi] += b
        assert a.max() < 1 << 61
    return int(a[(3,)*r])
N = int(sys.argv[1]); t = [Fraction(0)]*(N+1)
for j in range(N+1):
    for l in parts(j):
        z = 1; poly = {0: 1}
        for i, m in Counter(l).items():
            z *= i**m * factorial(m); q = Counter()
            for e, c in poly.items():
                for r in range(m+1): q[e + i*(m-r) + 2*i*r] += c*comb(m, r)*(-1)**r
            poly = q
        w = Fraction(All(l), z)
        for e, c in poly.items():
            if e <= N: t[e] += c*w
for n in range(N+1): assert t[n].denominator == 1; print(n, t[n])
