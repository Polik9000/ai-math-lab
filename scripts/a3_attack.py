"""Revision of A3: try to refute  lcm_{0<=k<=n} prod_{t<c} C(n+t,k) = prod_{t=1..c} L(n+t)/(n+t)  for n >= 2c-5.
Per prime p: LHS valuation = max_k sum_t v_p C(n+t,k), computed with Legendre and prefix sums (O(n) per prime);
RHS valuation = sum_t (floor(log_p(n+t+1)) - v_p(n+t+1)).  Independent of a3_perprime.py (which used Kummer carries).
Usage: python3 a3_attack.py MODE SEED   (MODE: boundary | random | ppow | bigint)"""
import sys, random
import numpy as np
def primerange(a, b):
    """primes in [a, b) by a simple sieve"""
    if b <= 2: return []
    s = np.ones(b, dtype=bool); s[:2] = False
    for i in range(2, int(b ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0] if x >= a]
mode, seed = sys.argv[1], int(sys.argv[2]); rnd = random.Random(seed)
def vfact_arr(p, M):
    a = np.zeros(M + 1, dtype=np.int64); q = p
    while q <= M:
        a += np.arange(M + 1) // q; q *= p
    return a
def vp(m, p):
    e = 0
    while m % p == 0: m //= p; e += 1
    return e
def flog(m, p):
    e = 0; q = p
    while q <= m: q *= p; e += 1
    return e
def check(n, c):
    """return list of primes where LHS and RHS valuations differ"""
    bad = []
    k = np.arange(n + 1)
    for p in primerange(2, n + c + 1):
        vf = vfact_arr(p, n + c)            # vf[m] = v_p(m!), so v_p(m) = vf[m] - vf[m-1]
        flog_arr = np.zeros(n + c + 1, dtype=np.int64); q = p
        while q <= n + c:
            flog_arr[q:] += 1; q *= p
        pre = np.concatenate(([0], np.cumsum(vf)))           # pre[m+1] = sum_{j<=m} vf[j]
        top = int(vf[n:n + c].sum())
        # sum_t vf[n+t-k] = pre[n+c-k] - pre[n-k]
        low = pre[n + c - k] - pre[n - k]
        lhs = int((top - c * vf[k] - low).max())
        rhs = int((flog_arr[n + 1:n + c + 1] - (vf[n + 1:n + c + 1] - vf[n:n + c])).sum())
        if lhs != rhs: bad.append((p, lhs, rhs))
    return bad
def bigint(n, c):
    from math import comb, lcm, prod
    from functools import reduce
    L = lambda x: reduce(lcm, range(1, x + 1), 1)
    lhs = reduce(lcm, (prod(comb(n + t, kk) for t in range(c)) for kk in range(n + 1)))
    rhs = prod(L(n + t) // (n + t) for t in range(1, c + 1))
    return lhs == rhs
cases = []
if mode == 'boundary':      # n just above the claimed threshold, where the proof's margins are smallest
    cases = [(n, c) for c in range(2, 301) for n in range(max(0, 2 * c - 5), 2 * c + 16)]
elif mode == 'random':
    while len(cases) < 400:
        c = rnd.randrange(2, 200); n = rnd.randrange(max(600, 2 * c - 5), 20000); cases.append((n, c))
elif mode == 'ppow':        # n + 1 next to a prime power p^E (where E jumps) and c as large as allowed
    for p in (2, 3, 5, 7, 11, 13):
        q = p
        while q < 30000:
            for n in range(max(1, q - 4), q + 3):
                cmax = (n + 5) // 2
                for c in sorted({2, 3, max(2, cmax // 2), max(2, cmax - 1), max(2, cmax)}):
                    if n >= 2 * c - 5: cases.append((n - 1, c) if n - 1 >= 2 * c - 5 else (n, c))
            q *= p
elif mode == 'edge':        # the only configurations where the proof's inequality c < p^E (p-1) + 2 is tight: p = 2, n + 2 = 2^(E+1)
    for r in range(2, 17):
        for n in range(2 ** (r + 1) - 6, 2 ** (r + 1) + 3):
            for c in range(max(1, (n + 5) // 2 - 2), (n + 5) // 2 + 1):
                cases.append((n, c))
elif mode == 'climb':       # hill climbing on the smallest slack P - c - ((n+1) mod p^E) of the proof's key inequality
    def slack(n, c):
        best = 10 ** 9
        for p in primerange(2, n + c + 1):
            E = flog(n + 1, p); P = p ** (E + 1)
            if P <= n + c: best = min(best, P - c - (n + 1) % p ** E)
        return best
    seen = set()
    for run in range(30):
        c = rnd.randrange(2, 3000); n = 2 * c - 5 + rnd.randrange(0, 20)   # start next to the threshold, where slack is small
        cur = slack(n, c)
        for step in range(250):
            j = rnd.randrange(-200, 201); dn, dc = rnd.choice([(1, 0), (-1, 0), (0, 1), (0, -1), (2, 1), (-2, -1), (2 * j, j), (j, 0)])
            n2, c2 = n + dn, c + dc
            if c2 < 2 or n2 < 2 * c2 - 5: continue
            s2 = slack(n2, c2)
            if s2 <= cur or rnd.random() < 0.05: n, c, cur = n2, c2, s2
        seen.add((n, c)); print('climb', run, 'local min slack', cur, 'at', (n, c), flush=True)
    cases = sorted(seen)
elif mode == 'bigint':      # independent big-integer evaluation of both sides
    cases = [(n, c) for c in range(1, 9) for n in range(max(0, 2 * c - 5), 260)]
fails = 0
for n, c in cases:
    if mode == 'bigint':
        if not bigint(n, c): fails += 1; print('FAIL bigint', n, c)
    else:
        b = check(n, c)
        if b: fails += 1; print('FAIL', n, c, b[:3])
print(f'mode {mode}: {len(cases)} pairs (n, c) with n >= 2c-5, max n = {max(n for n, c in cases)}, max c = {max(c for n, c in cases)}, failures {fails}')
