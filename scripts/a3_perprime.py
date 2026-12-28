"""A3 per prime: v_p(lcm_k prod_{t<c} C(n+t,k)) vs sum_t v_p(L(n+t)/(n+t)). Prints failures (n,c,p)."""
import sys
import numpy as np
from sympy import primerange
N, C = int(sys.argv[1]), int(sys.argv[2])
fails = {}
for p in primerange(2, N+C+1):
    s = np.zeros(N+C+1, dtype=np.int64)
    for k in range(1, N+C+1): s[k] = s[k//p] + k % p
    def vL(x):  # v_p(L(x)) - v_p(x)
        e = 0; q = p
        while q <= x: e += 1; q *= p
        v = 0
        while x % p == 0: x //= p; v += 1
        return e - v
    for n in range(max(0, p - C), N+1):
        k = np.arange(n+1)
        acc = np.zeros(n+1, dtype=np.int64)
        for c in range(1, C+1):
            t = c-1; R = n+t
            acc += (s[k] + s[R-k] - s[R]) // (p-1)
            lhs = int(acc.max()); rhs = sum(vL(n+u) for u in range(1, c+1))
            if lhs != rhs: fails.setdefault(c, []).append((n, p, lhs, rhs))
for c in sorted(fails): print(c, len(fails[c]), "max failing n:", max(f[0] for f in fails[c]), "primes:", sorted({f[1] for f in fails[c]}))
