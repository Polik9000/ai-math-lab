"""Revision of A1: try to refute  M(n,m) = lcm of multinomials n!/(k_1!...k_m!) = prod_{j<m} L(floor((n+m-1)/j)) / prod_{j<m} (n+j).
LHS valuation (own implementation): max_k v_p = (p-1)^{-1} * max (sum_t s_p(k_t) - s_p(n)) = max number of carries when adding
m numbers to n in base p, by a DP over digits with the carry as state.  Cross-checked against brute force and a knapsack DP.
RHS valuation: sum_i beta_i, beta_i = floor(n/q) - max(0, floor(N/q) - (m-1)), N = n+m-1, q = p^i.
Usage: python3 a1_attack.py MODE SEED   (MODE: brute | knap | random | ppow | climb)"""
import sys, random
import numpy as np
from math import factorial, lcm, prod
from functools import reduce
mode, seed = sys.argv[1], int(sys.argv[2]); rnd = random.Random(seed)
def primerange(a, b):
    if b <= 2: return []
    s = np.ones(b, dtype=bool); s[:2] = False
    for i in range(2, int(b ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0] if x >= a]
def digits(n, p):
    d = []
    while n: d.append(n % p); n //= p
    return d
def lhs_carry(n, m, p):
    """max total carries when writing n = k_1 + ... + k_m (k_t >= 0) in base p"""
    NEG = -10 ** 9
    best = [0] + [NEG] * (m)              # best[c] = max carries so far with carry c into the next digit (c <= m-1)
    for nd in digits(n, p):
        new = [NEG] * (m + 1)
        for cin, val in enumerate(best):
            if val == NEG: continue
            # column: D + cin = nd + p*co, 0 <= D <= m(p-1)
            lo = max(0, -((nd - cin) // p))   # ceil((cin - nd)/p)
            hi = (m * (p - 1) + cin - nd) // p
            for co in range(lo, min(hi, m) + 1):
                if val + co > new[co]: new[co] = val + co
        best = new
    return best[0]
def rhs(n, m, p):
    N = n + m - 1; s = 0; q = p
    while q <= N:
        s += n // q - max(0, N // q - (m - 1)); q *= p
    return s
def check(n, m):
    return [(p, lhs_carry(n, m, p), rhs(n, m, p)) for p in primerange(2, n + m + 1) if lhs_carry(n, m, p) != rhs(n, m, p)]
def compositions(n, m):
    if m == 1: yield (n,); return
    for k in range(n + 1):
        for r in compositions(n - k, m - 1): yield (k,) + r
def brute(n, m):
    L = lambda x: reduce(lcm, range(1, x + 1), 1)
    lhs = reduce(lcm, (factorial(n) // prod(factorial(k) for k in c) for c in compositions(n, m)))
    num = prod(L((n + m - 1) // j) for j in range(1, m)); den = prod(n + j for j in range(1, m))
    return num % den == 0 and lhs == num // den
def knap(n, m, p):
    """max sum_t s_p(k_t) over compositions, by max-plus knapsack; returns carries"""
    sp = np.array([sum(digits(k, p)) for k in range(n + 1)])
    cur = sp.copy()
    for _ in range(m - 1):
        new = np.full(n + 1, -10 ** 9)
        for k in range(n + 1): new[k:] = np.maximum(new[k:], cur[:n + 1 - k] + sp[k])
        cur = new
    return (int(cur[n]) - sum(digits(n, p))) // (p - 1)
cases = []; fails = 0
if mode == 'brute':
    for m in range(1, 6):
        for n in range(0, {1: 40, 2: 40, 3: 30, 4: 22, 5: 16}[m] + 1):
            cases.append((n, m))
            if not brute(n, m): fails += 1; print('FAIL brute', n, m)
            if check(n, m): fails += 1; print('FAIL carryDP vs formula', n, m)
elif mode == 'knap':
    for m in range(2, 9):
        for n in range(0, 121, 1 if m < 5 else 3):
            for p in primerange(2, n + m + 1):
                cases.append((n, m))
                if knap(n, m, p) != lhs_carry(n, m, p): fails += 1; print('FAIL knap vs carryDP', n, m, p)
else:
    if mode == 'random':
        while len(cases) < 200:
            m = rnd.choice([rnd.randrange(2, 20), rnd.randrange(20, 200)]); n = rnd.randrange(0, 60000); cases.append((n, m))
    elif mode == 'ppow':          # n + m and n + m - 1 next to prime powers; m near p, p^2, or larger than p
        for p in (2, 3, 5, 7, 13):
            q = p
            while q < 50000:
                for m in sorted({2, 3, p - 1, p, p + 1, p * p, 2 * p + 1, 50}):
                    if m < 2: continue
                    for d in range(-2, 3):
                        n = q + d - m
                        if n >= 0: cases.append((n, m))
                q *= p
        cases = sorted(set(cases))
    elif mode == 'climb':         # hill climbing on the slack of step 4: Q inside [m-1+[r=0], mp-[r>0]]
        def slack(n, m):
            S = n + m; best = 10 ** 9
            for p in primerange(2, S + 1):
                e = 0
                while -(-S // p ** (e + 1)) > m: e += 1
                P = p ** e; Q, r = divmod(S, P)
                best = min(best, Q - (m - 1 + (r == 0)), m * p - (r > 0) - Q)
            return best
        seen = set()
        for run in range(30):
            m = rnd.randrange(2, 120); n = rnd.randrange(1, 5000); cur = slack(n, m)
            for step in range(200):
                j = rnd.randrange(-200, 201)
                n2, m2 = rnd.choice([(n + 1, m), (n - 1, m), (n, m + 1), (n, m - 1), (n + j, m), (n + j, m - j // 10)])
                if m2 < 2 or n2 < 1: continue
                s2 = slack(n2, m2)
                if s2 <= cur or rnd.random() < 0.05: n, m, cur = n2, m2, s2
            seen.add((n, m)); print('climb', run, 'local min slack', cur, 'at', (n, m), flush=True)
        cases = sorted(seen)
    for n, m in cases:
        b = check(n, m)
        if b: fails += 1; print('FAIL', n, m, b[:3])
print(f'mode {mode}: {len(cases)} cases, max n = {max(c[0] for c in cases)}, max m = {max(c[1] for c in cases)}, failures {fails}')
