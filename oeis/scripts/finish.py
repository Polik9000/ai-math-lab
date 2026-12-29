#!/usr/bin/env python3
"""finish.py Axxxxxx: porovna out1.txt a out2.txt (radky 'n a(n)') s daty OEIS i mezi sebou.
Clen je novy a overeny jen tehdy, kdyz ho daji oba programy stejne a indexy jsou bez mezer.
Zapise bNNNNNN.txt a edit.md (mechanicky navrh; fakta z notes.md). Pri neshode skonci chybou a nic nezapise."""
import sys, re, os
SEQ = os.environ.get("OEISDATA", "/home/user/oeis/oeisdata") + "/seq"
a = sys.argv[1]
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", a)
def rd(f):
    d = {}
    for l in open(os.path.join(here, f)):
        if l.startswith("#") or not l.strip(): continue
        n, v = l.split(); assert int(n) not in d; d[int(n)] = int(v)
    return d
data, off, name, kw, haslink = "", None, "", "", False
for l in open(f"{SEQ}/{a[:4]}/{a}.seq", encoding="utf8"):
    if l[1] in "STU": data += l[11:].strip()
    if l[1] == "O": off = int(l[11:].split(",")[0])
    if l[1] == "N": name = l[11:].strip()
    if l[1] == "K": kw = l[11:].strip()
    if l[1] == "H" and "b" + a[1:] + ".txt" in l: haslink = True
old = [int(x) for x in data.strip(",").split(",")]
o1, o2 = rd("out1.txt"), rd("out2.txt")
bad = [(off + i, v, o1.get(off + i), o2.get(off + i)) for i, v in enumerate(old) if not (o1.get(off + i) == v == o2.get(off + i))]
if bad: sys.exit(f"{a}: NESOUHLASI s OEIS (n, OEIS, prog1, prog2): {bad}")
dis = [(n, o1[n], o2[n]) for n in sorted(set(o1) & set(o2)) if o1[n] != o2[n]]
if dis: sys.exit(f"{a}: programy se lisi: {dis}")
n = off + len(old); new = []
while n in o1 and n in o2: new.append(o1[n]); n += 1
if not new: sys.exit(f"{a}: zadny novy overeny clen")
allt = old + new; last = off + len(allt) - 1; first = off + len(old)
with open(os.path.join(here, f"b{a[1:]}.txt"), "w", newline="\n") as f:
    for i, v in enumerate(allt): f.write(f"{off+i} {v}\n")
line, k = "", 0
for v in allt:
    s = (", " if line else "") + str(v)
    if len(line + s) > 260 and k >= len(old): break
    line += s; k += 1
dl = off + k - 1
notes = open(os.path.join(here, "notes.md")).read().strip()
rng = lambda x, y: f"a({x})" if x == y else f"a({x})-a({y})"
full = k < len(allt)
with open(os.path.join(here, "edit.md"), "w") as f:
    f.write(f"""# {a} – návrh úpravy (NEODESLÁNO)

**{name}**  
https://oeis.org/{a}

- Dosud členů: {len(old)} ({rng(off, first-1)}). Nově ověřených: {len(new)} ({rng(first, last)}).
- Reprodukce: oba programy dávají všech {len(old)} členů z OEIS. Shoda programů u všech nových členů.

## DATA
```
{line}
```

## Extensions
```
{rng(first, dl)} from _TVOJE JMÉNO_, DATUM
```
""" + (f"""
## LINKS (b-file přidává členy nad rámec DATA)
```
TVOJE JMÉNO, <a href="/{a}/b{a[1:]}.txt">Table of n, a(n) for n = {off}..{last}</a>
```
Nahrát `b{a[1:]}.txt`.
""" if full else "\n## b-file\nVšechny členy se vejdou do DATA, server si b-file vytvoří sám. Soubor je tu jen pro úplnost.\n") + f"""
## Keywords
`{kw}` – """ + ("`more` lze odebrat (DATA jsou zaplněná)." if full else "`more` ponechat, dokud DATA nejsou zaplněná.") + f"""

## Fakta pro tvoji kontrolu (není to text komentáře pro OEIS)
{notes}
""")
print(f"{a}: OK, {len(old)} -> {len(allt)} clenu, novych {len(new)} ({rng(first,last)}), DATA po a({dl})")
