"""Area C, second pass: look for structure in the generating polynomials written by c_polys.

For each family F (IND, MIS, DOM, MDOM, TDOM, MTDOM, PERF, EFF, CDOM) and each point x in
{-1, -2, 2, 3} report the set of values of F(x) over all graphs of a class, per n, if it is small.
Also: F(1) mod m (m = 2, 3, 4) constant per n, and pairwise relations F(-1) = a*G(-1) + b with
a in {1,-1}, holding on every graph of the class.

Usage: python3 c_poly_search.py results/raw/polys_trees_2_16.txt [label]
"""
import sys
from collections import defaultdict
from itertools import combinations

FAM = ["IND", "MIS", "DOM", "MDOM", "TDOM", "MTDOM", "PERF", "EFF", "CDOM"]


def load(path):
    rows = []
    for line in open(path):
        parts = line.split()
        g6 = parts[0]
        n = ord(g6[0]) - 63
        polys = {}
        for p in parts[1:]:
            name, coeffs = p.split(":")
            polys[name] = [int(c) for c in coeffs.split(",")]
        rows.append((n, g6, polys))
    return rows


def ev(c, x):
    return sum(ci * x ** i for i, ci in enumerate(c))


def main():
    rows = load(sys.argv[1])
    rows = [r for r in rows if r[0] >= 3]
    label = sys.argv[2] if len(sys.argv) > 2 else sys.argv[1]
    ns = sorted({r[0] for r in rows})
    print(f"== {label}: {len(rows)} graphs, n = {ns[0]}..{ns[-1]}")
    print("-- value sets of F(x) per n (shown when every n has <= 4 distinct values)")
    for f in FAM:
        for x in (-1, -2, 2, 3):
            vals = defaultdict(set)
            for n, g6, P in rows:
                vals[n].add(ev(P[f], x))
            if all(len(vals[n]) <= 4 for n in ns):
                print(f"  {f}({x}):", {n: sorted(vals[n]) for n in ns})
    print("-- F(1) mod m constant on each n")
    for f in FAM:
        for m in (2, 3, 4):
            vals = defaultdict(set)
            for n, g6, P in rows:
                vals[n].add(ev(P[f], 1) % m)
            if all(len(vals[n]) == 1 for n in ns):
                print(f"  {f}(1) mod {m}:", {n: vals[n].pop() for n in ns})
    print("-- relations F(-1) = a G(-1) + b on all graphs (a = +-1)")
    for f, g in combinations(FAM, 2):
        for a in (1, -1):
            bs = {ev(P[f], -1) - a * ev(P[g], -1) for n, g6, P in rows}
            if len(bs) == 1:
                print(f"  {f}(-1) = {a}*{g}(-1) + {bs.pop()}")
    print("-- products / sign relations F(-1)*G(-1) constant")
    for f, g in combinations(FAM, 2):
        prods = {ev(P[f], -1) * ev(P[g], -1) for n, g6, P in rows}
        if len(prods) <= 2:
            print(f"  {f}(-1)*{g}(-1) in {sorted(prods)}")


if __name__ == "__main__":
    main()
