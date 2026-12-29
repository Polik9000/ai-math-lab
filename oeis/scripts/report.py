#!/usr/bin/env python3
"""Sestavi tabulku z results/*/edit.md do REPORT.md (mezi znacky TABULKA)."""
import re, glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MAIN = "A278554 A179389 A045610 A235454 A235455 A256120 A277275 A363933 A325697 A331716 A326949 A287220 A323790 A092639 A113707".split()
VER = {"A278554": "inkluze-exkluze × DP; data do 10^10", "A179389": "batohové DP × Newtonova rekurence", "A045610": "DFS + řazení (C) × autokorelace + heš (Rust)",
 "A235454": "Burnside × výčet trojic", "A235455": "Burnside + přímky × výčet čtveřic", "A256120": "DP přes tabulky × intervalové DP", "A363933": "po stupních × po mocninách x",
 "A325697": "rozklad na typy × všechny stromy", "A331716": "Burnside × genbg (nauty)", "A326949": "plethysmus × Möbiova inverze", "A287220": "přenos stavů × výčet permutací",
 "A323790": "Burnside × generování + nauty", "A092639": "vlastní síto × primesieve", "A113707": "rozklad × součet dělitelů"}
for a in ("A277275", "A277276"): VER[a] = VER["A256120"]
for a in ("A287221", "A287222"): VER[a] = VER["A287220"]
for i in (788, 789, 791, 792, 793, 794): VER[f"A323{i}"] = VER["A323790"]
rows = {}
for f in glob.glob("results/*/edit.md"):
    t = open(f).read(); a = f.split("/")[1]
    old, r1 = re.search(r"Dosud členů: (\d+) \((.*?)\)", t).groups(); new, r2 = re.search(r"Nově ověřených: (\d+) \((.*)\)", t).groups()
    name = re.search(r"\*\*(.*?)\*\*", t).group(1)
    bf = "ano" if "Nahrát" in t else "ne, vše je v DATA"
    rows[a] = (name, int(old), int(new), r2, bf)
def line(a):
    n, o, w, r, b = rows[a]; n = n if len(n) < 95 else n[:92] + "…"
    return f"| [{a}](https://oeis.org/{a}) | {n.replace('|', '/')} | {o} → {o+w} | {r} | {VER[a]} | {b} | `results/{a}/` |"
H = "| A-číslo | Název | Členů dřív → teď | Nové členy | Ověření (metoda 1 × metoda 2) | Je b-file potřeba? | Cesta |\n|---|---|---|---|---|---|---|\n"
m = [a for a in MAIN if a in rows]; e = sorted(set(rows) - set(MAIN))
out = f"### Vybraných 15 kandidátů: {len(m)} s novými ověřenými členy\n\n" + H + "\n".join(map(line, m)) + \
      (f"\n\n### Vedlejší výsledky stejných programů ({len(e)})\n\n" + H + "\n".join(map(line, e)) if e else "") + "\n"
s = open("REPORT.md").read()
s = re.sub(r"(<!-- TABULKA -->\n).*(<!-- /TABULKA -->)", lambda q: q[1] + out + q[2], s, flags=re.S)
open("REPORT.md", "w").write(s); print(len(m), len(e))
