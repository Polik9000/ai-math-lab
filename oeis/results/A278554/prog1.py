#!/usr/bin/env python3
"""A278554, metoda 1: inkluze-exkluze pres vynechane tridy mod 4 a mod 9; mod 25 soucinem pres tridy.
Pocita podmnoziny A z {0..n-1}, ktere pro kazde prvocislo p (p^2<=n) vynechaji nejakou tridu mod p^2.
Pro n<=94 staci p=2,3,5: pro 49<=n<=94 je 98-n>=4 trid mod 49 jednoprvkovych a tvori blok po sobe
jdoucich pozic, takze A zasahujici vsechny tridy mod 49 zasahuje i vsechny tridy mod 4."""
from itertools import combinations
def count(n):
    use9, use25 = n >= 9, n >= 25
    tot = 0
    s4 = [(sum(1 << c for c in S), (-1) ** (len(S) + 1)) for r in range(1, 5) for S in combinations(range(4), r)] if n >= 4 else [(0, 1)]
    s9 = [(sum(1 << c for c in S), (-1) ** (len(S) + 1)) for r in range(1, 10) for S in combinations(range(9), r)] if use9 else [(0, 1)]
    for m4, e4 in s4:
        P = [i for i in range(n) if not m4 >> (i % 4) & 1]
        for m9, e9 in s9:
            U = [i for i in P if not m9 >> (i % 9) & 1]
            v = 2 ** len(U)
            if use25:
                c = [0] * 25
                for i in U: c[i % 25] += 1
                hit = 1
                for x in c: hit *= 2 ** x - 1
                v -= hit
            tot += e4 * e9 * v
    return tot
for n in range(0, 95): print(n, count(n), flush=True)
