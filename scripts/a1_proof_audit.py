"""Revision of A1: check each step of the written proof on concrete values.  Usage: python3 a1_proof_audit.py NMAX MMAX"""
import sys
from math import lcm
from functools import reduce
from collections import Counter
NMAX, MMAX = int(sys.argv[1]), int(sys.argv[2])
cnt, bad = Counter(), Counter()
def chk(name, ok, info=None):
    cnt[name] += 1
    if not ok:
        bad[name] += 1
        if bad[name] <= 3: print('FAIL', name, info)
def primes(b): return [p for p in range(2, b + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def vp(x, p):
    e = 0
    while x % p == 0: x //= p; e += 1
    return e
Lc = [1]
for x in range(1, NMAX + MMAX + 2): Lc.append(lcm(Lc[-1], x))
cdiv = lambda a, b: -(-a // b)
def comps(n, m):
    if m == 1: yield (n,); return
    for k in range(n + 1):
        for r in comps(n - k, m - 1): yield (k,) + r
for m in range(2, MMAX + 1):
    for n in range(1, NMAX + 1):
        N, S = n + m - 1, n + m
        for p in primes(S):
            qs = []; q = p
            while q <= S * p: qs.append(q); q *= p
            beta = {q: n // q - max(0, N // q - (m - 1)) for q in qs}
            direct = sum(vp(Lc[N // j], p) for j in range(1, m)) - sum(vp(n + j, p) for j in range(1, m))
            chk('K1 v_p(pravá strana) = Σ β_i', direct == sum(beta.values()), (n, m, p))
            # step 3 on all compositions (small cases only)
            if n <= 12 and m <= 4:
                for k in comps(n, m):
                    for q in qs:
                        chk('K3 ⌊n/q⌋ − Σ⌊k_t/q⌋ ≤ β (každá úroveň)', n // q - sum(kt // q for kt in k) <= beta[q], (n, m, p, k, q))
            # step 4: construction
            e = 0
            while cdiv(S, p ** (e + 1)) > m: e += 1
            P = p ** e; Q, r = divmod(S, P)
            chk('K4 Q ≥ m, (Q = m ⇒ r > 0)', Q >= m and (Q > m or r > 0))
            chk('K4 Q ≤ mp − [r>0]', Q <= m * p - (r > 0))
            lo = [1] * (m - 1) + [1 if r == 0 else 0]; hi = [p] * (m - 1) + [p if r == 0 else p - 1]
            chk('K4 Q v dosažitelném rozsahu', sum(lo) <= Q <= sum(hi))
            y = lo[:]; rest = Q - sum(lo)
            for t in range(m):
                add = min(rest, hi[t] - lo[t]); y[t] += add; rest -= add
            x = [y[t] * P for t in range(m - 1)] + [y[m - 1] * P + r]
            chk('K4 1 ≤ x_t ≤ pP, Σ x_t = S', all(1 <= xt <= p * P for xt in x) and sum(x) == S)
            for q in qs:
                chk('K4 Σ⌈x_t/q⌉ = max(m, ⌈S/q⌉)', sum(cdiv(xt, q) for xt in x) == max(m, cdiv(S, q)), (n, m, p, q))
            k = [xt - 1 for xt in x]
            val = sum(n // q - sum(kt // q for kt in k) for q in qs)
            chk('K4 rozložení k_t dosahuje v_p(pravá strana)', val == sum(beta.values()), (n, m, p))
print(f'n ≤ {NMAX}, m ≤ {MMAX}')
for k in cnt: print(f'  {k}: {cnt[k]} případů, selhání {bad[k]}')
