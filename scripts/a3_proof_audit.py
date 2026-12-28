"""Revision of A3: check each step of the written proof separately on concrete values.
Usage: python3 a3_proof_audit.py NMAX CMAX"""
import sys
from math import comb
from collections import Counter
NMAX, CMAX = int(sys.argv[1]), int(sys.argv[2])
def primes(b): return [p for p in range(2, b + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
def vp(m, p):
    e = 0
    while m and m % p == 0: m //= p; e += 1
    return e
def flog(m, p):
    e, q = 0, p
    while q <= m: q *= p; e += 1
    return e
cnt, bad = Counter(), Counter()
def chk(name, ok):
    cnt[name] += 1
    if not ok: bad[name] += 1
P = primes(NMAX + CMAX + 2)
for N in range(0, NMAX + 1):
    for p in [q for q in P if q <= N + 1]:
        e = flog(N + 1, p)
        vals = []
        for k in range(N + 1):
            v = vp(comb(N, k), p)
            kum = sum(1 for j in range(1, e + 3) if (k % p ** j) > (N % p ** j))
            chk('L1 Kummer: v_p C(N,k) = #{j: k mod p^j > N mod p^j}', v == kum)
            vals.append(v)
        chk('L2 Farhi: max_k v_p C(N,k) = e - v_p(N+1)', max(vals) == e - vp(N + 1, p))
        chk('L2: k = p^e - 1 dosahuje maxima', vals[p ** e - 1] == max(vals))
for c in range(1, CMAX + 1):
    for n in range(max(0, 2 * c - 5), NMAX + 1):
        for p in [q for q in P if q <= n + c]:
            E = flog(n + 1, p); PE = p ** E; Pn = p ** (E + 1)
            ks = n - ((n + 1) % PE)
            chk('k* v [0, n] a k* ≡ -1 (mod p^E)', 0 <= ks <= n and (ks + 1) % PE == 0)
            chk('P = p^(E+1) >= n+2', Pn >= n + 2)
            if c >= 2: chk('p^(E+2) > n+c (úroveň E+2 nenastane)', p ** (E + 2) > n + c)
            chk('p^E (p-1) >= c-1', PE * (p - 1) >= c - 1)
            for t in range(c):
                N = n + t
                chk('k* dosahuje maxima v řádku n+t', vp(comb(N, ks), p) == flog(N + 1, p) - vp(N + 1, p))
print(f'n <= {NMAX}, c <= {CMAX}')
for k in cnt: print(f'  {k}: {cnt[k]} případů, selhání {bad[k]}')
