"""Independent Python reference for scripts/g_sumsets.c (area G), small n.
Usage: python3 g_reference.py n0 n1 rows.bin"""
import sys
from itertools import combinations
from collections import Counter
import numpy as np
names = open('g_names.txt').read().split(); NS = len(names)
def blocks(X): return sum(1 for x in X if x - 1 not in X)
def stats(A, n):
    A = sorted(A); S = {a + b for a in A for b in A}; D = {a - b for a in A for b in A}
    S3 = {x + a for x in S for a in A}
    rep = Counter(A[i] + A[j] for i in range(len(A)) for j in range(i, len(A)))
    drep = Counter(A[j] - A[i] for i in range(len(A)) for j in range(i + 1, len(A)))
    As = [a for a in A if a]; Ss = {a + b for a in As for b in As}
    ordered = Counter(a + b for a in A for b in A)
    return (n, len(A), len(S), len(D), len(S3), sum(1 for v in rep.values() if v == 1), sum(1 for v in rep.values() if v == 2),
            max(rep.values()), len(set(A) & Ss), int(sorted(n - a for a in A) == A), 2 * n + 1 - len(S),
            len({A[i] + A[j] for i in range(len(A)) for j in range(i + 1, len(A))}), blocks(set(A)), blocks(S),
            len([x for x in S if x <= n]), sum(1 for v in drep.values() if v == 1), sum(v * v for v in ordered.values()),
            len(set(A) & S), len([d for d in D if d > 0]))
def main():
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    rows = np.fromfile(sys.argv[3], dtype=np.uint16).reshape(-1, NS)
    bad = 0
    for n in range(n0, n1 + 1):
        inner = list(range(1, n))
        ref = Counter()
        for r in range(len(inner) + 1):
            for c in combinations(inner, r): ref[stats([0] + list(c) + [n], n)] += 1
        got = Counter(tuple(int(v) for v in x) for x in rows[rows[:, 0] == n])
        if ref != got:
            bad += 1; a = next(iter(ref - got)); b = next(iter(got - ref))
            print(f"n={n}: ref {dict(zip(names, a))}\n      C   {dict(zip(names, b))}")
    print(f"n={n0}..{n1}: mismatching n: {bad}")
main()
