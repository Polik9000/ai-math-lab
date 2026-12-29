#!/usr/bin/env python3
"""A256120/A277275/A277276, metoda 1 (tvar formule se nikdy nevypisuje).
Formule s m listy ma delku 4m-3+(pocet negaci). Promenne se cisluji podle prvniho vyskytu, k = pocet promennych.
 k<=4:   DP nad vsemi 2^(2^4) pravdivostnimi tabulkami; AND/OR/-> pres podmnozinovou zeta transformaci, <-> pres Walshovu.
         Prave k promennych: inkluze-exkluze pres mensi mnoziny promennych a deleni k!.
 k=m:    kazda promenna jednou => formule neni konstantni, prispevek 0.
 k=m-1:  jedna promenna 2x;  k=m-2: jedna 3x, nebo dve 2x. Promenne vyskytujici se jednou jsou nezavisle, takze staci
         sledovat MNOZINU funkci opakovanych promennych, kterou podformule nabude; mnoziny se skladaji po prvcich.
 Pro n<=28 je m<=7, takze k<=4, k=m-1, k=m-2 pokryji vsechno.   python3 prog1.py 28  -> 'n taut contr'"""
import sys, numpy as np
from math import comb, factorial
from collections import defaultdict
NM = int(sys.argv[1]); assert NM <= 28
def table_dp(k):
    B = 1 << k; Z = 1 << B; idx = np.arange(Z)
    def zeta(a, inv=False):   # soucet pres nadmnoziny
        a = a.copy()
        for b in range(B):
            v = a.reshape(-1, 2, 1 << b)
            if inv: v[:, 0] -= v[:, 1]
            else: v[:, 0] += v[:, 1]
        return a
    def wal(a):
        a = a.copy()
        for b in range(B):
            v = a.reshape(-1, 2, 1 << b); x = v[:, 0].copy(); v[:, 0] += v[:, 1]; v[:, 1] = x - v[:, 1]
        return a
    F = [None, np.zeros(Z, dtype=np.int64)]
    for i in range(k): F[1][sum(1 << t for t in range(B) if t >> i & 1)] += 1
    T, W, U = [None], [None], [None]      # zeta F, walsh F, zeta F(negovane)
    T.append(zeta(F[1])); W.append(wal(F[1])); U.append(zeta(F[1][::-1]))
    out = {1: (int(F[1][Z-1]), int(F[1][0]))}
    for n in range(2, NM + 1):
        a = np.zeros(Z, dtype=np.int64); o = a.copy(); x = a.copy()
        for i in range(1, n - 3):
            j = n - 3 - i
            a += T[i] * T[j]              # A&B
            o += U[i] * U[j] + T[i] * U[j]  # ~(A|B)=~A&~B ; ~(A->B)=A&~B
            x += W[i] * W[j]              # A^B
        f = zeta(a, True) + zeta(o, True)[::-1]
        xx = wal(x); assert not (xx % Z).any(); f += (xx // Z)[::-1]
        f += F[n-1][::-1]
        assert f.min() >= 0 and float(f.sum()) * Z < 9e18
        F.append(f); T.append(zeta(f)); W.append(wal(f)); U.append(zeta(f[::-1]))
        out[n] = (int(f[Z-1]), int(f[0]))
    return out
D = {k: table_dp(k) for k in range(0, 5)}
def exact(k, n, c):   # prave k promennych, az na prejmenovani
    s = sum((-1) ** (k-j) * comb(k, j) * D[j][n][c] for j in range(k + 1)); assert s % factorial(k) == 0
    return s // factorial(k)
def by_leaves_exact(kmax=4):  # vraci soucet pres k<=4 (vsechna m)
    return {n: [sum(exact(k, n, c) for k in range(1, 5)) for c in (0, 1)] for n in range(1, NM + 1)}
# mnoziny funkci dvou promennych a,b: funkce = 4bitova tabulka, mnozina = 16bitova maska
OPS = [lambda f, g: f & g, lambda f, g: f | g, lambda f, g: (15 ^ f) | g, lambda f, g: 15 ^ f ^ g]
memo = {}
def comp(s, t, o):
    key = (s, t, o)
    if key not in memo:
        r = 0
        for f in range(16):
            if s >> f & 1:
                for g in range(16):
                    if t >> g & 1: r |= 1 << OPS[o](f, g)
        memo[key] = r
    return memo[key]
def neg(s): return sum(1 << (15 ^ f) for f in range(16) if s >> f & 1)
def set_dp(amax, bmax, fmax):   # klic: (#a,#b,#cerstvych,mnozina)
    L = [None, {(1, 0, 0, 1 << 0b1010): 1, (0, 0, 1, 1 | 1 << 15): 1}]
    if bmax: L[1][(0, 1, 0, 1 << 0b1100)] = 1
    for n in range(2, NM + 1):
        d = defaultdict(int)
        for (a, b, c, s), v in L[n-1].items(): d[(a, b, c, neg(s))] += v
        for i in range(1, n - 3):
            for (a, b, c, s), v in L[i].items():
                for (a2, b2, c2, t), w in L[n-3-i].items():
                    if a + a2 <= amax and b + b2 <= bmax and c + c2 <= fmax:
                        for o in range(4): d[(a+a2, b+b2, c+c2, comp(s, t, o))] += v * w
        L.append(dict(d))
    return L
one = set_dp(3, 0, 5); two = set_dp(2, 2, 3)
res = by_leaves_exact()
for n in range(1, NM + 1):
    for c, S in ((0, 1 << 15), (1, 1)):
        g = lambda L, *key: L[n].get((*key, S), 0)
        # k=5: m=6 (a dvakrat), m=7 (a trikrat, nebo {a,b} po dvou; dvojice je neusporadana => /2);  k=6: m=7 (a dvakrat)
        ab = g(two, 2, 2, 3); assert ab % 2 == 0
        res[n][c] += g(one, 2, 0, 4) + g(one, 3, 0, 4) + ab // 2 + g(one, 2, 0, 5)
for n in range(1, NM + 1): print(n, *res[n])
