"""Area G: hill climbing for the smallest span N (23..34) of a counterexample to |A-A| + |A| - 1 <= |3A| with {0,N} in A. Usage: python3 g_d3_minspan.py SEED"""
import random, sys
rnd = random.Random(int(sys.argv[1]))
def slack(A):
    D = {a - b for a in A for b in A}; S2 = {a + b for a in A for b in A}; S3 = {s + c for s in S2 for c in A}
    return len(S3) - len(D) - len(A) + 1
best = None
for N in range(23, 35):
    found = None
    for c in range(150):
        A = set(rnd.sample(range(N + 1), rnd.randrange(6, N // 2 + 2))) | {0, N}
        cur = slack(A)
        for it in range(1500):
            B = set(A); mv = rnd.randrange(3)
            if mv == 0 and len(B) > 3: B.discard(rnd.choice(sorted(B - {0, N})) if len(B) > 2 else 0)
            elif mv == 1: B.add(rnd.randrange(N + 1))
            else:
                inner = sorted(B - {0, N})
                if inner: x = rnd.choice(inner); B.discard(x); B.add(min(N, max(0, x + rnd.randrange(-3, 4))))
            s = slack(B)
            if s <= cur: A, cur = B, s
            if cur < 0: found = sorted(A); break
        if found: break
    print(N, found, flush=True)
    if found: break
