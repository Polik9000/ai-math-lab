"""Area F: valuation-level test of A1 and A3 for strong divisibility sequences.
For a strong divisibility sequence u and a prime p, p^e | u_n  iff  r_e | n, with r_1 | r_2 | ... .
So v_p(u_n) = #{e : r_e | n}. We test the A1/A3 identities level-free for divisor chains R:
  v(x) = #{e: r_e | x},  vL(x) = #{e: r_e <= x} (valuation of lcm(u_1..u_x)),  vf(x) = sum_e floor(x / r_e).
Chains: (a) 'lucas' shape (z,...,z, z p, z p^2, ...), (b) arbitrary ratios.
Usage: python3 f_chain_test.py NMAX"""
import sys, random
from itertools import product
NMAX = int(sys.argv[1])
def mk(R):
    v = lambda x: sum(1 for r in R if x % r == 0)
    vL = lambda x: sum(1 for r in R if r <= x)
    vf = lambda x: sum(x // r for r in R)
    return v, vL, vf
def parts_upto(n, m):
    def rec(rem, maxp, left):
        if rem == 0: yield (); return
        if left == 0: return
        for p in range(min(rem, maxp), 0, -1):
            for r in rec(rem - p, p, left - 1): yield (p,) + r
    yield from rec(n, n, m)
def test_A3(R, c, n0, n1):
    v, vL, vf = mk(R); bad = []
    for n in range(n0, n1):
        lhs = max(sum(vf(n + t) - vf(k) - vf(n + t - k) for t in range(c)) for k in range(n + 1))
        rhs = sum(vL(n + t) - v(n + t) for t in range(1, c + 1))
        if lhs != rhs: bad.append(n)
    return bad
def test_A1(R, m, n1):
    v, vL, vf = mk(R); bad = []
    for n in range(1, n1):
        lhs = max(vf(n) - sum(vf(p) for p in parts) for parts in parts_upto(n, m))
        rhs = sum(vL((n + m - 1) // j) for j in range(1, m)) - sum(v(n + j) for j in range(1, m))
        if lhs != rhs: bad.append(n)
    return bad
random.seed(1)
chains = []
for z in (1, 2, 3, 4, 5, 6, 7, 8, 12):
    for p in (2, 3, 5, 7):
        for rep in (1, 2, 3):
            R = [z] * rep; r = z
            while r * p <= 4 * NMAX: r *= p; R.append(r)
            chains.append(('lucas', tuple(R)))
for _ in range(60):
    R = [random.choice([1, 2, 3, 4, 6])]; 
    while R[-1] <= 2 * NMAX: R.append(R[-1] * random.choice([1, 2, 2, 3, 3, 4, 5, 6]))
    chains.append(('arbitrary', tuple(R)))
summary = {}
for kind, R in chains:
    for c in (2, 3, 4, 5):
        b = test_A3(R, c, max(1, 2 * c - 5), NMAX)
        summary.setdefault((kind, 'A3', c), []).append((R[:5], b[:3]) if b else None)
    for m in (2, 3, 4):
        b = test_A1(R, m, min(NMAX, 36))
        summary.setdefault((kind, 'A1', m), []).append((R[:5], b[:3]) if b else None)
for key, lst in sorted(summary.items()):
    fails = [x for x in lst if x]
    print(f"{key}: {len(lst)} chains, failing {len(fails)}" + (f"  e.g. {fails[:3]}" if fails else ""))
