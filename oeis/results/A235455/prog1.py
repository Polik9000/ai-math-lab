#!/usr/bin/env python3
"""A235455, metoda 1: Burnside pro D_4.
Identita: ctverice s kolinearni trojici = soucet pres primky (m bodu, m>=3) C(m,3)*(n^2-m) + C(m,4)
(dve ruzne kolinearni trojice ve ctverici sdili 2 body, tedy lezi na jedne primce).
Rotace a osove soumernosti: primy vycet invariantnich ctveric (slozenych z drah) s testem kolinearity."""
import sys
from math import gcd, comb
from itertools import combinations
def col(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) == (b[1]-a[1])*(c[0]-a[0])
def good(q): return not any(col(*t) for t in combinations(q, 3))
def total(n):
    N = n * n; bad = 0
    for dx in range(n):
        for dy in range(-(n-1), n):
            if (dx == 0 and dy != 1) or (dx > 0 and gcd(dx, abs(dy)) != 1): continue
            for x in range(n):
                for y in range(n):
                    if 0 <= x-dx < n and 0 <= y-dy < n: continue
                    m, X, Y = 0, x, y
                    while 0 <= X < n and 0 <= Y < n: m += 1; X += dx; Y += dy
                    if m >= 3: bad += comb(m, 3) * (N - m) + comb(m, 4)
    return comb(N, 4) - bad
def fixed(n, g):
    seen, o = set(), {1: [], 2: [], 4: []}
    for p in ((x, y) for x in range(n) for y in range(n)):
        if p in seen: continue
        orb = [p]; q = g(p)
        while q != p: orb.append(q); q = g(q)
        seen.update(orb); o[len(orb)].append(orb)
    f = sum(good(q) for q in o[4])
    f += sum(good(a + b) for a, b in combinations(o[2], 2))
    f += sum(good(a + b + c) for b, c in combinations(o[1], 2) for a in o[2]) if len(o[1]) > 1 else 0
    f += sum(good(sum(q, [])) for q in combinations(o[1], 4)) if 4 <= len(o[1]) <= 8 else 0  # body osy jsou kolinearni
    return f
def a(n):
    m = n - 1
    s = total(n) + 2*fixed(n, lambda p: (m-p[1], p[0])) + fixed(n, lambda p: (m-p[0], m-p[1])) \
        + 2*fixed(n, lambda p: (m-p[0], p[1])) + 2*fixed(n, lambda p: (p[1], p[0]))
    assert s % 8 == 0
    return s // 8
for n in range(2, int(sys.argv[1]) + 1): print(n, a(n), flush=True)
