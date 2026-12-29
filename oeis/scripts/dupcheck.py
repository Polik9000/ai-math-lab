#!/usr/bin/env python3
"""dupcheck.py <stripped.gz> Axxxxxx...: hleda souvisly usek (2 posledni stare + az 2 nove cleny) kdekoli v OEIS, tj. zda posloupnost uz neni jinde delsi."""
import sys, gzip, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results")
want = {}
for a in sys.argv[2:]:
    b = [int(l.split()[1]) for l in open(f"{root}/{a}/b{a[1:]}.txt")]
    n = next(int(l.split("Dosud členů: ")[1].split()[0]) for l in open(f"{root}/{a}/edit.md") if "Dosud členů" in l)
    want[a] = "," + ",".join(map(str, b[n-2:n+2])) + ","
for l in gzip.open(sys.argv[1], "rt"):
    if l[0] == "#": continue
    for a, w in want.items():
        if w in l: print("NALEZENO", a, w, "->", l[:160].strip())
print("hotovo", want)
