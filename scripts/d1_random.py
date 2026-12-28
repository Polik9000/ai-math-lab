"""Revision of D1: random and targeted search for counterexamples to D1(a) and D1(b) far beyond genus 31.
Semigroups as numpy boolean arrays up to F + 1; r(x) = #{(a,b) in G^2 : a+b = x} by convolution.
Usage: python3 d1_random.py SEED N"""
import sys, random
from math import gcd
from functools import reduce
import numpy as np
seed, N = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(seed)

def from_gens(gens, cap=400000):
    """membership array of <gens> up to and including F+1, via the Apéry set w.r.t. m (Dijkstra on Z_m)"""
    import heapq
    if reduce(gcd, gens) != 1: return None
    m = min(gens); dist = [None] * m; dist[0] = 0; pq = [(0, 0)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for a in gens:
            v = (u + a) % m
            if dist[v] is None or d + a < dist[v]: dist[v] = d + a; heapq.heappush(pq, (d + a, v))
    F = max(dist) - m
    if F + 2 > cap: return None
    n = np.arange(F + 2); return n >= np.array(dist)[n % m]
def from_set(A, c):
    """close {0} ∪ A ∪ [c, ∞) under addition (A ⊆ [1, c)); return membership up to c"""
    inS = np.zeros(c + 1, dtype=bool); inS[0] = True; inS[c] = True
    for a in sorted(A): inS[a] = True
    for n in range(1, c):
        if not inS[n]:
            idx = np.nonzero(inS[1:n])[0] + 1
            if len(idx) and inS[n - idx].any(): inS[n] = True
    # recompute closure until stable (elements added later can create sums)
    changed = True
    while changed:
        changed = False
        for n in range(1, c):
            if not inS[n]:
                idx = np.nonzero(inS[1:n])[0] + 1
                if len(idx) and inS[n - idx].any(): inS[n] = True; changed = True
    F = int(np.nonzero(~inS)[0].max()) if (~inS).any() else -1
    return inS[:F + 2] if F >= 1 else None
def check(inS):
    gap = ~inS; F = len(inS) - 2; G = np.nonzero(gap)[0]; g = len(G)
    m = int(np.nonzero(inS[1:])[0][0]) + 1
    L = 1 << (2 * len(gap)).bit_length(); fa = np.fft.rfft(gap.astype(np.float64), L)
    r = np.rint(np.fft.irfft(fa * fa, L)[:F + 1]).astype(np.int64)   # r[x] = # ordered pairs of gaps summing to x (FFT, exact after rounding)
    sym = (2 * g == F + 1); psym = (2 * g == F + 2)
    nonsum = [int(x) for x in G if r[x] == 0]
    if m == 2: ok_a = len(nonsum) == g
    else: ok_a = nonsum == [1] + ([F] if sym else [])
    ok_b = True
    if m >= 4:
        nd = [int(x) for x in G if r[x] <= 1]
        exp = [1, 2] + ([F] if (sym or psym) else [])
        Gs = set(int(x) for x in G)
        if Gs == set(range(1, m)) | {2 * m - 2, 2 * m - 1} or Gs == {1, 2, 3, 6, 7, 11}: exp = sorted(exp + [2 * m - 2])
        ok_b = nd == exp
    return ok_a, ok_b, g, F, m, sym, psym
def random_semigroup():
    t = rnd.randrange(6)
    if t == 0:   # few random generators
        m = rnd.randrange(3, 80); k = rnd.randrange(2, 6)
        return from_gens([m] + [rnd.randrange(m + 1, rnd.choice([2 * m, 3 * m, m * m])) for _ in range(k)])
    if t == 1:   # two generators: symmetric
        a = rnd.randrange(3, 120); b = rnd.randrange(a + 1, 4 * a)
        return from_gens([a, b])
    if t == 2:   # interval-generated <m, m+1, ..., m+k>
        m = rnd.randrange(3, 200); k = rnd.randrange(1, m)
        return from_gens(list(range(m, m + k + 1)))
    if t == 3:   # random elements below conductor, then closure
        m = rnd.randrange(3, 60); c = rnd.randrange(m + 2, 6 * m)
        A = [m] + [a for a in range(m + 1, c) if rnd.random() < rnd.choice([0.05, 0.2, 0.5])]
        return from_set(A, c)
    if t == 4:   # multiplicity 4 or 5 with large genus
        m = rnd.choice([4, 5]); return from_gens([m] + [rnd.randrange(m + 1, 40 * m) for _ in range(rnd.randrange(1, 3))])
    # t == 5: random truncation of a random semigroup at a random gap
    S = from_gens([rnd.randrange(3, 50)] + [rnd.randrange(50, 400) for _ in range(2)])
    if S is None: return None
    G = np.nonzero(~S)[0]; x = int(rnd.choice(G))
    T = np.ones(x + 2, dtype=bool); T[:x + 1] = S[:x + 1]; T[x] = False
    return T if x >= 1 else None
stats = {'n': 0, 'fail_a': 0, 'fail_b': 0, 'gmax': 0, 'sym': 0, 'psym': 0, 'm4': 0, 'g>31': 0}
for _ in range(N):
    S = random_semigroup()
    if S is None or len(S) < 3: continue
    ok_a, ok_b, g, F, m, sym, psym = check(S)
    stats['n'] += 1; stats['gmax'] = max(stats['gmax'], g); stats['sym'] += sym; stats['psym'] += psym
    stats['m4'] += m >= 4; stats['g>31'] += g > 31
    if not ok_a: stats['fail_a'] += 1; print('FAIL (a)', g, F, m, list(np.nonzero(~S)[0])[:40])
    if not ok_b: stats['fail_b'] += 1; print('FAIL (b)', g, F, m, list(np.nonzero(~S)[0])[:40])
# targeted: the exceptional families for large m, and their near neighbours
for m in range(4, 400):
    for gens in ([m] + list(range(m + 1, 2 * m - 2)) + [2 * m, 2 * m + 1],      # S_m: {0}∪[m,2m−3]∪[2m,∞)
                 list(range(m, 2 * m - 2)) + [2 * m - 1],                   # T_m (pseudo-symmetric, child 2m−1)
                 list(range(m, 2 * m - 1)), [m, m + 1], [m, m + 2] if m % 2 else [m, m + 1, m + 3]):
        S = from_gens(gens)
        if S is None: continue
        ok_a, ok_b, g, F, m_, sym, psym = check(S)
        stats['n'] += 1; stats['gmax'] = max(stats['gmax'], g); stats['g>31'] += g > 31
        if not (ok_a and ok_b): print('FAIL targeted', gens[:6], ok_a, ok_b); stats['fail_a'] += not ok_a; stats['fail_b'] += not ok_b
print(f'seed {seed}:', stats)
