"""Revision of A2: try to refute
   lcm_{0<=a<=n} PP(a, n-a, c) = H(c)^2 prod_{j=c}^{2c-1} L(n+j) / prod_{i,i'=1}^{c} (n+i+i'-1)   for n >= c-2.
Per prime p (numpy): v_p PP(a,b,c) = vH(a)+vH(b)+vH(c)+vH(n+c)-vH(n)-vH(a+c)-vH(b+c), vH(x) = sum_{k<x} v_p(k!).
Usage: python3 a2_attack.py MODE SEED   (MODE: boundary | random | ppow | climb | bigint)"""
import sys, random
import numpy as np
mode, seed = sys.argv[1], int(sys.argv[2]); rnd = random.Random(seed)
def primerange(a, b):
    if b <= 2: return []
    s = np.ones(b, dtype=bool); s[:2] = False
    for i in range(2, int(b ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0] if x >= a]
def check(n, c):
    M = n + 2 * c
    bad = []
    a = np.arange(n + 1)
    s = np.arange(2, 2 * c + 1); mult = np.minimum(s - 1, 2 * c + 1 - s)     # pairs (i,i') with i+i' = s
    for p in primerange(2, M + 1):
        vf = np.zeros(M + 1, dtype=np.int64); q = p
        while q <= M: vf += np.arange(M + 1) // q; q *= p
        vH = np.concatenate(([0], np.cumsum(vf)))[:M + 1]                     # vH[x] = sum_{k<x} vf[k]
        vp = np.zeros(M + 1, dtype=np.int64); vp[1:] = vf[1:] - vf[:-1]        # v_p(m)
        fl = np.zeros(M + 1, dtype=np.int64); q = p
        while q <= M: fl[q:] += 1; q *= p                                       # v_p L(m)
        lhs = int((vH[a] + vH[n - a] + vH[c] + vH[n + c] - vH[n] - vH[a + c] - vH[n - a + c]).max())
        rhs = int(2 * vH[c] + fl[n + c:n + 2 * c].sum() - (mult * vp[n + s - 1]).sum())
        if lhs != rhs: bad.append((p, lhs, rhs))
    return bad
def bigint(n, c):
    from fractions import Fraction
    from math import lcm, prod
    from functools import reduce
    def PP(a, b):
        r = Fraction(1)
        for i in range(1, a + 1):
            for j in range(1, b + 1):
                for k in range(1, c + 1): r *= Fraction(i + j + k - 1, i + j + k - 2)
        assert r.denominator == 1; return r.numerator
    L = lambda x: reduce(lcm, range(1, x + 1), 1)
    Hc = prod(prod(range(1, k + 1)) for k in range(c))
    lhs = reduce(lcm, (PP(aa, n - aa) for aa in range(n + 1)))
    rhs = Fraction(Hc ** 2 * prod(L(n + j) for j in range(c, 2 * c)), prod(n + i + j - 1 for i in range(1, c + 1) for j in range(1, c + 1)))
    return rhs.denominator == 1 and lhs == rhs.numerator
cases = []
if mode == 'boundary':
    cases = [(n, c) for c in range(1, 401) for n in range(max(0, c - 2), c + 12)]
elif mode == 'random':
    while len(cases) < 300:
        c = rnd.randrange(2, 600); n = rnd.randrange(max(c - 2, 300), 15000); cases.append((n, c))
elif mode == 'ppow':          # n + c (and n + 2c - 1) next to prime powers, c from small to n + 2
    for p in (2, 3, 5, 7, 11):
        q = p
        while q < 12000:
            for c in sorted({2, 3, 5, max(2, q // 3), max(2, q // 2), max(2, q - 3)}):
                for d in range(-3, 4):
                    for target in (q + d - c, q + d - 2 * c + 1):
                        if target >= max(0, c - 2): cases.append((target, c))
            q *= p
    cases = sorted(set(cases))
elif mode == 'climb':         # hill climbing on min_p [n - ((n+c) mod P)], the slack of a* in [0, n]
    def slack(n, c):
        best = 10 ** 9
        for p in primerange(2, n + c + 1):
            P = 1
            while P * p <= n + c: P *= p
            best = min(best, n - (n + c) % P)
        return best
    seen = set()
    for run in range(30):
        c = rnd.randrange(3, 2000); n = c - 2 + rnd.randrange(0, 30); cur = slack(n, c)
        for step in range(200):
            j = rnd.randrange(-100, 101)
            n2, c2 = rnd.choice([(n + 1, c), (n - 1, c), (n, c + 1), (n, c - 1), (n + 1, c + 1), (n + j, c + j), (n + j, c)])
            if c2 < 1 or n2 < max(0, c2 - 2): continue
            s2 = slack(n2, c2)
            if s2 <= cur or rnd.random() < 0.05: n, c, cur = n2, c2, s2
        seen.add((n, c)); print('climb', run, 'local min slack', cur, 'at', (n, c), flush=True)
    cases = sorted(seen)
elif mode == 'bigint':
    cases = [(n, c) for c in range(1, 6) for n in range(max(0, c - 2), 31)]
fails = 0
for n, c in cases:
    ok = bigint(n, c) if mode == 'bigint' else not check(n, c)
    if not ok: fails += 1; print('FAIL', n, c, check(n, c)[:3] if mode != 'bigint' else '')
print(f'mode {mode}: {len(cases)} pairs (n, c) with n >= c-2, max n = {max(n for n, c in cases)}, max c = {max(c for n, c in cases)}, failures {fails}')
