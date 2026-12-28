"""Area F probe: do the area-A identities A1 (multinomials) and A3 (consecutive rows) hold with ordinary
integers replaced by a Lucas sequence u (u-binomials [n,k]_u = prod u_{n-i+1}/u_i, u-factorials)?
Prints, per sequence, the n for which each identity fails (n <= NMAX)."""
from math import gcd
from functools import reduce
from itertools import combinations_with_replacement
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60
def lcm(a, b): return a // gcd(a, b) * b
def seq(P, Q, N):
    u = [0, 1]
    for i in range(2, N + 2): u.append(P * u[-1] - Q * u[-2])
    return [abs(x) for x in u]
def fact(u, n):
    r = 1
    for i in range(1, n + 1): r *= u[i]
    return r
def binom(u, n, k): return fact(u, n) // (fact(u, k) * fact(u, n - k))
def Lu(u, x): return reduce(lcm, u[1:x + 1], 1)
def compositions_parts(n, m):
    # all multisets of <= m positive parts summing to n (as partitions), multinomial depends only on multiset
    def rec(rem, maxp, left):
        if rem == 0: yield (); return
        if left == 0: return
        for p in range(min(rem, maxp), 0, -1):
            for r in rec(rem - p, p, left - 1): yield (p,) + r
    yield from rec(n, n, m)
SEQS = [("integers", None), ("Fib", (1, -1)), ("q=2", (3, 2)), ("q=3", (4, 3)), ("Pell", (2, -1)), ("P=3,Q=1", (3, 1))]
for name, pq in SEQS:
    u = list(range(0, 400)) if pq is None else seq(*pq, 400)
    # A3: lcm_{k<=n} prod_{t<c} [n+t,k] == prod_{t=1..c} Lu(n+t)/u_{n+t}  for n >= 2c-5
    a3 = {}
    for c in (2, 3, 4, 5, 6):
        bad = []
        for n in range(max(1, 2 * c - 5), NMAX):
            lhs = reduce(lcm, [reduce(lambda a, b: a * b, [binom(u, n + t, k) for t in range(c)]) for k in range(n + 1)])
            rhs = 1
            for t in range(1, c + 1): rhs *= Lu(u, n + t) // u[n + t]
            if lhs != rhs: bad.append(n)
        a3[c] = bad[:8]
    # A1: lcm of multinomials of n with <= m parts == prod_{j=1}^{m-1} Lu(floor((n+m-1)/j)) / prod_{j=1}^{m-1} u_{n+j}
    a1 = {}
    for m in (2, 3, 4):
        bad = []
        for n in range(1, min(NMAX, 40)):
            lhs = 1
            for parts in compositions_parts(n, m):
                v = fact(u, n)
                for p in parts: v //= fact(u, p)
                lhs = lcm(lhs, v)
            num = 1; den = 1
            for j in range(1, m): num *= Lu(u, (n + m - 1) // j); den *= u[n + j]
            if num % den or lhs != num // den: bad.append(n)
        a1[m] = bad[:8]
    print(f"{name:9s} A3 failures (c: first n): {a3}\n          A1 failures (m: first n): {a1}")
