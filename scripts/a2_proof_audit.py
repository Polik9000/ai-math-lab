"""Revision of A2: check each step of the written proof separately on concrete values (independent of a2_proof_checks.py).
Usage: python3 a2_proof_audit.py NMAX CMAX"""
import sys
from fractions import Fraction
from math import factorial
from collections import Counter
NMAX, CMAX = int(sys.argv[1]), int(sys.argv[2])
cnt, bad = Counter(), Counter()
def chk(name, ok, info=None):
    cnt[name] += 1
    if not ok:
        bad[name] += 1
        if bad[name] <= 3: print('FAIL', name, info)
def primes(b): return [p for p in range(2, b + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
pos = lambda x: max(0, x)
def H(x):
    r = 1
    for k in range(x): r *= factorial(k)
    return r
# S0: MacMahon product = superfactorial form (small boxes)
for a in range(0, 7):
    for b in range(0, 7):
        for c in range(0, 7):
            pp = Fraction(1)
            for i in range(1, a + 1):
                for j in range(1, b + 1):
                    for k in range(1, c + 1): pp *= Fraction(i + j + k - 1, i + j + k - 2)
            chk('S0 MacMahon: součin = H(a)H(b)H(c)H(a+b+c)/(H(a+b)H(b+c)H(c+a))',
                pp == Fraction(H(a) * H(b) * H(c) * H(a + b + c), H(a + b) * H(b + c) * H(c + a)))
for c in range(1, CMAX + 1):
    for n in range(0, NMAX + 1):
        for p in primes(n + 2 * c):
            q = p
            E = 0
            while p ** (E + 1) <= n + c: E += 1
            P = p ** E
            astar = n - ((n + c) % P)
            if n >= c - 2: chk('S5 a* ∈ [0, n] (pro n ≥ c−2)', 0 <= astar <= n, (n, c, p))
            while q <= n + 2 * c:
                hp = [0]
                for y in range(n + 2 * c + 1): hp.append(hp[-1] + y // q)
                h = lambda x: hp[x]
                G = lambda x: h(x + c) - h(x)
                al, ga = divmod(c, q); T = q - ga; nu = n % q
                K = q * al * (al - 1) // 2 + al * ga
                for x in range(0, n + 1):
                    X, rho = divmod(x, q)
                    chk('S2 G(x) = c⌊x/q⌋ + αρ + (ρ−T)₊ + K', G(x) == c * X + al * rho + pos(rho - T) + K)
                A = pos(nu - 2 * T); B = pos(nu + q - 2 * T); C = pos(nu - T) - min(A, B - ga)
                Vs = []
                for a in range(0, n + 1):
                    b = n - a
                    V = h(a) + h(b) + h(c) + h(n + c) - h(n) - h(a + c) - h(b + c)
                    kap = (a % q + b % q - nu) // q
                    chk('S3 κ ∈ {0,1}', kap in (0, 1))
                    Phi = -kap * ga + pos(a % q - T) + pos(b % q - T)
                    chk('S3 V_q(a) = (ν−T)₊ − Φ(a)', V == pos(nu - T) - Phi)
                    if q <= n + c: chk('S4 V_q(a) ≤ C_q', V <= C, (n, c, q, a))
                    Vs.append(V)
                R = 2 * sum(k // q for k in range(c)) + sum(1 for t in range(c, 2 * c) if n + t >= q) \
                    - sum(1 for i in range(1, c + 1) for j in range(1, c + 1) if (n + i + j - 1) % q == 0)
                if q <= n + c:
                    chk('S6 C_q = R_q (q ≤ n+c)', C == R, (n, c, q))
                    if n >= c - 2: chk('S5 V_q(a*) = C_q (q | P)', Vs[astar] == C, (n, c, q))
                else:
                    chk('S5 V_q ≡ 0 pro q > n+c', all(v == 0 for v in Vs))
                    chk('S6 R_q = 0 pro q > n+c', R == 0, (n, c, q))
                q *= p
print(f'n ≤ {NMAX}, c ≤ {CMAX}')
for k in cnt: print(f'  {k}: {cnt[k]} případů, selhání {bad[k]}')
