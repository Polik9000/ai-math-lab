"""Area G, candidate G1: try to refute  |A-A| + |A| - 1 <= |A+A+A|  for finite A ⊂ Z.
Bitset arithmetic with Python ints. Modes: random sets of many shapes and sizes, then hill climbing that
minimises slack = |3A| - |A-A| - |A| + 1 (a counterexample has slack < 0).
Usage: python3 g_d3_attack.py SEED TRIALS CLIMBS"""
import sys, random
seed, trials, climbs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rnd = random.Random(seed)
def sizes(A):
    m = min(A); A = [a - m for a in A]; n = max(A)
    bits = 0
    for a in A: bits |= 1 << a
    s2 = 0
    for a in A: s2 |= bits << a
    s3 = 0
    for a in A: s3 |= s2 << a
    d = 0
    for a in A: d |= bits << (n - a)
    return len(A), bin(s2).count('1'), bin(s3).count('1'), bin(d).count('1')
def slack(A):
    k, s2, s3, d = sizes(A)
    return s3 - d - k + 1
def gen():
    t = rnd.randrange(7)
    k = rnd.randrange(3, 40)
    if t == 0:  # uniform in [0, N]
        N = rnd.choice([k, 2 * k, 5 * k, k * k, 10 ** rnd.randrange(2, 6)])
        return rnd.sample(range(N + 1), min(k, N + 1))
    if t == 1:  # Sidon-ish greedy random
        A = [0]; diffs = set()
        while len(A) < k:
            x = A[-1] + rnd.randrange(1, 4 * k * k)  # wide steps: with steps < 4k all small differences get used up and the loop never ends
            nd = {x - a for a in A}
            if not (nd & diffs): diffs |= nd; A.append(x)
        return A
    if t == 2:  # union of arithmetic progressions with different differences
        A = set()
        for _ in range(rnd.randrange(1, 4)):
            a, d, L = rnd.randrange(200), rnd.randrange(1, 30), rnd.randrange(2, 15)
            A |= {a + d * i for i in range(L)}
        return sorted(A)
    if t == 3:  # 2-dim GAP projected, with holes
        d1, d2 = rnd.randrange(1, 10), rnd.randrange(10, 200)
        L1, L2 = rnd.randrange(2, 8), rnd.randrange(2, 6)
        A = [i * d1 + j * d2 for i in range(L1) for j in range(L2) if rnd.random() < 0.8]
        return A if len(A) >= 3 else [0, 1, 3]
    if t == 4:  # interval plus far points
        m = rnd.randrange(1, 30)
        return list(range(m + 1)) + [rnd.randrange(m + 2, 10 ** 4) for _ in range(rnd.randrange(1, 5))]
    if t == 5:  # random subset of a long AP with small lacunary part
        return sorted({rnd.randrange(50) for _ in range(k)} | {2 ** i for i in range(rnd.randrange(1, 10))})
    # t == 6: MSTD-type: symmetric base plus fringe
    n = rnd.randrange(10, 60)
    base = {x for x in range(n + 1) if rnd.random() < 0.5} | {0, n}
    return sorted(base | {n - x for x in base if rnd.random() < 0.7})
worst = (10 ** 9, None)
for _ in range(trials):
    A = sorted(set(gen()))
    if len(A) < 2: continue
    s = slack(A)
    if s < worst[0]: worst = (s, A)
    if s < 0: print('COUNTEREXAMPLE', A); break
print('random: trials', trials, 'min slack', worst[0], 'at k =', len(worst[1]))
# hill climbing: minimise slack relative to |A| (normalised by k so that it does not just shrink)
best_overall = 10 ** 9
for c in range(climbs):
    k = rnd.randrange(4, 25); N = rnd.choice([2 * k, 4 * k, k * k])
    A = set(rnd.sample(range(N + 1), k)) | {0}
    cur = slack(sorted(A))
    for it in range(3000):
        B = set(A)
        mv = rnd.randrange(3)
        if mv == 0 and len(B) > 3: B.discard(rnd.choice(sorted(B)))
        elif mv == 1: B.add(rnd.randrange(N + 1))
        else:
            x = rnd.choice(sorted(B)); B.discard(x); B.add(max(0, x + rnd.randrange(-3, 4)))
        if len(B) < 3: continue
        s = slack(sorted(B))
        if s <= cur: A, cur = B, s
        if cur < 0: print('COUNTEREXAMPLE', sorted(A)); sys.exit()
    best_overall = min(best_overall, cur)
print('hill climbing:', climbs, 'climbs x 3000 steps, min slack', best_overall)
