#!/usr/bin/env python3
"""Filtr keyword:more z dumpu oeis/oeisdata.
Pouziti: python3 -I filter_more.py <cesta k oeisdata/seq> <vystup.jsonl>
Vyradi: revize mladsi nez CUTOFF, dead/fini/full, komentare o tom, ze dalsi cleny asi neexistuji."""
import sys, re, json, glob, collections, datetime as D
from multiprocessing import Pool
CUTOFF = D.date(2024, 12, 29)
MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
END = re.compile(r"no (more|further|other|additional) (terms|term|solutions|members|such)|probably (finite|complete|the last|no )|"
                 r"(conjectured|likely|believed|appears|seems|presumably)[^.]{0,40}(finite|complete|last term|no more|no further|no other)|"
                 r"sequence is (finite|complete)|no others|(finite|complete|full) sequence|there are no ", re.I)

def one(path):
    f = collections.defaultdict(list)
    rev = None
    for line in open(path, encoding="utf8", errors="replace"):
        if not line.startswith("%"): continue
        tag, rest = line[1], line[3:].rstrip("\n").split(" ", 1)
        body = rest[1] if len(rest) > 1 else ""
        f[tag].append(body)
        if tag == "I":
            m = re.search(r"([A-Z][a-z]{2}) (\d\d) (\d{4})", body)
            if m: rev = D.date(int(m[3]), MON[m[1]], int(m[2]))
    kw = ",".join(f["K"]).split(",")
    if "more" not in kw: return None
    why = None
    text = " ".join(f["C"] + f["N"] + f["E"])
    if rev and rev > CUTOFF: why = "recent"
    elif {"dead", "fini", "full"} & set(kw): why = "dead/fini/full"
    elif END.search(text): why = "asi konec"
    data = "".join(f["S"] + f["T"] + f["U"]).strip(",").split(",")
    return dict(a=path[-11:-4], why=why, rev=str(rev), kw=kw, n=len(data), data=",".join(data), name=" ".join(f["N"]),
                off=f["O"], com=f["C"], ex=f["e"], ext=f["E"], prog=f["o"], maple=f["p"], mma=f["t"], form=f["F"],
                link=f["H"], xref=f["Y"], author=f["A"])

if __name__ == "__main__":
    files = sorted(glob.glob(sys.argv[1] + "/A*/A*.seq"))
    with Pool(4) as p, open(sys.argv[2], "w") as out:
        c = collections.Counter()
        for r in p.imap(one, files, chunksize=500):
            if r is None: continue
            c["more"] += 1; c[r["why"] or "zustava"] += 1
            if not r["why"]: out.write(json.dumps(r) + "\n")
    print(len(files), dict(c))
