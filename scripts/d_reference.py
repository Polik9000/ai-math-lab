"""Independent Python reference for scripts/d_semigroups.c (area D).

Enumerates numerical semigroups of genus g as g-subsets of [1, 2g-1] whose complement in N is
closed under addition (no tree), computes the same statistics with plain set code, and compares
the per-genus multiset of statistic vectors with the rows written by the C program.

Usage: python3 d_reference.py maxg rows.bin   (rows.bin from `d_semigroups maxg rows rows.bin`)
"""
import sys
from itertools import combinations
from collections import Counter

import numpy as np

NAMES = ["G", "F", "M", "E", "T", "SG", "FG", "CH", "L", "Q", "W", "GS", "GB", "HG", "LB", "G2",
         "ARF", "SYM", "PS", "MED", "SS", "IR", "DG"]


def semigroups(g):
    if g == 0:
        yield frozenset()
        return
    for gaps in combinations(range(1, 2 * g), g):
        gs = set(gaps)
        F = max(gaps)
        elems = [x for x in range(1, F + 1) if x not in gs]
        if not any((a + b) in gs for a in elems for b in elems if a <= b):
            yield frozenset(gs)


def stats(gaps):
    g = len(gaps)
    F = max(gaps) if gaps else -1
    c = F + 1
    inS = lambda x: x >= 0 and x not in gaps
    m = min(x for x in range(1, c + 2) if inS(x))
    S_small = [x for x in range(1, c + m + 1) if inS(x)]
    gens = [x for x in S_small if not any(inS(a) and inS(x - a) for a in range(1, x) if a >= 1 and x - a >= 1)]
    pf = [x for x in gaps if all(inS(x + s) for s in range(1, c + 1) if inS(s))]
    sg = [x for x in pf if inS(2 * x)]
    fg = [x for x in gaps if inS(2 * x) and inS(3 * x)]
    ch = [x for x in gens if x > F]
    gs = [x for x in gaps if any((a in gaps) and ((x - a) in gaps) for a in range(1, x))]
    gb = [x for x in gens if x < c]
    hg = [x for x in gaps if 2 * x > F]
    lb = [x for x in range(max(c - m, 0), c) if inS(x)]
    g2 = [x for x in range(m + 1, 2 * m) if x in gaps]
    arf = all(inS(x + y - z) for x in range(0, c + m) if inS(x) for y in range(0, x + 1) if inS(y)
              for z in range(0, y + 1) if inS(z))
    ss = [x for x in range(1, F + 1) if inS(x) and any((a in gaps) and ((x - a) in gaps) for a in range(1, x))]
    ir = [x for x in gaps if (F - x) in gaps]
    dg = [x for x in gaps if x < m or (x - m) in gaps]
    return (g, max(F, 0), m, len(gens), len(pf), len(sg), len(fg), len(ch), c - g, -(-c // m),
            sum(gaps) - g * (g + 1) // 2, len(gs), len(gb), len(hg), len(lb), len(g2), int(arf),
            int(g == 0 or 2 * g == c), int(2 * g == c + 1), int(len(gens) == m), len(ss), len(ir), len(dg))


def main():
    maxg = int(sys.argv[1])
    rows = np.fromfile(sys.argv[2], dtype=np.uint16).reshape(-1, len(NAMES))
    bad = 0
    for g in range(maxg + 1):
        ref = Counter(stats(s) for s in semigroups(g))
        got = Counter(tuple(int(v) for v in r) for r in rows[rows[:, 0] == g])
        ok = ref == got
        bad += not ok
        print(f"g={g}: reference {sum(ref.values())} semigroups, C {sum(got.values())}, multisets equal: {ok}")
        if not ok:
            for k in (ref - got):
                print("   only in reference:", dict(zip(NAMES, k)))
                break
            for k in (got - ref):
                print("   only in C:", dict(zip(NAMES, k)))
                break
    print("mismatching genera:", bad)


if __name__ == "__main__":
    main()
