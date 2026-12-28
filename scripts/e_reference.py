"""Independent Python reference for scripts/e_partitions.c (area E), n <= ~14.
Cores via the hook count (t-core size = n - t * #hooks divisible by t), crank and rank from definitions.
Compares the multiset of (stats(lambda), stats(lambda')) rows per n.
Usage: python3 e_reference.py n0 n1 rows.bin"""
import sys
from collections import Counter
import numpy as np

NAMES = open('e_names.txt').read().split()
NS = len(NAMES)


def partitions(n, maxp=None):
    if maxp is None:
        maxp = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxp), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def conj(lam):
    return tuple(sum(1 for x in lam if x >= j) for j in range(1, (lam[0] if lam else 0) + 1))


def hooks(lam):
    c = conj(lam)
    return [lam[i] - j + c[j] - i - 1 for i in range(len(lam)) for j in range(lam[i])]


def stats(lam):
    n = sum(lam); k = len(lam); L = lam[0] if lam else 0
    sizes = sorted(set(lam), reverse=True)
    mult = Counter(lam)
    H = hooks(lam)
    ones = mult.get(1, 0)
    crank = L if ones == 0 else sum(1 for x in lam if x > ones) - ones
    runs = sum(1 for i, s in enumerate(sizes) if i == 0 or sizes[i - 1] != s + 1)
    lamz = list(lam) + [0]
    return (n, k, L, len(sizes), sum(1 for i, x in enumerate(lam) if x >= i + 1), 128 + L - k, 128 + crank, ones,
            max(mult.values()) if lam else 0, sum(1 for x in lam if x % 2 == 0), sum(1 for x in lam if x % 2),
            lam[-1] if lam else 0, mult[L] if lam else 0, runs, sum((-1) ** i * x for i, x in enumerate(lam)),
            sum(1 for h in H if h == 2), sum(1 for h in H if h % 2),
            n - 2 * sum(1 for h in H if h % 2 == 0), n - 3 * sum(1 for h in H if h % 3 == 0),
            128 + sum((-1) ** i * (x % 2) for i, x in enumerate(lam)), sum(1 for s in sizes if mult[s] == 1),
            sum(1 for s in sizes if s % 2 == 0), sum(1 for s in sizes if s % 2),
            sum(1 for i in range(k) if lamz[i] - lamz[i + 1] >= 2), sum(1 for i in range(k) if lamz[i] - lamz[i + 1] == 1),
            sum(1 for i, x in enumerate(lam) if x == i + 1), k - ones, L + k - 1 if lam else 0,
            sum(1 for h in H if h == 1), sum(1 for i, x in enumerate(lam) if x >= 2 * (i + 1)),
            sum(1 for i, x in enumerate(lam) if x >= i + 2),
            next(x for x in range(1, n + 3) if x not in mult), max([x for x in range(1, L) if x not in mult], default=0),
            sum(1 for x in lam if x > ones), sum(1 for h in H if h == 3), mult.get(2, 0),
            max([i + 1 for i, x in enumerate(lam) if x >= i + 2], default=0), max([s for s in sizes if mult[s] >= 2], default=0),
            sum(1 for s in sizes if mult[s] >= 2), sum(1 for i, x in enumerate(lam) if (x - i - 1) % 2 == 0),
            sum(1 for x in lam if x > k))


def main():
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    rows = np.fromfile(sys.argv[3], dtype=np.uint16).reshape(-1, 2 * NS)
    bad = 0
    for n in range(n0, n1 + 1):
        ref = Counter(stats(l) + stats(conj(l)) for l in partitions(n))
        got = Counter(tuple(int(v) for v in r) for r in rows[rows[:, 0] == n])
        ok = ref == got
        bad += not ok
        if not ok:
            a = next(iter(ref - got)); b = next(iter(got - ref))
            print(f"n={n} mismatch; ref {dict(zip(NAMES, a[:NS]))}\n   C   {dict(zip(NAMES, b[:NS]))}")
    print(f"n={n0}..{n1}: mismatching n: {bad}")


if __name__ == "__main__":
    main()
