# A1: LCM multinomických koeficientů s nejvýše m částmi

## VERDIKT (revize, 2. běh): **PŘEŽIL** – 4 nezávislé kontroly prošly; novost neověřena, Lean ne
Pokus tvrzení vyvrátit nebo najít díru v důkazu nebyl úspěšný. To z něj **nedělá ověřený výsledek**: důkaz je stále jen
AI-důkaz bez Leanu a bez lidské kontroly.

| # | Kontrola | Čím | Výsledek |
|---|---|---|---|
| 1 | Literatura | `results/novelty/A_revision_literature.md` (Farhi, Hong, Guo, Bousla–Farhi, Farhi 1002.1383, MSE; OEIS, arXiv, Stack Exchange API) | multinomickou verzi jsem nenašel; Google Scholar nedostupný (403) |
| 2 | Ruční audit důkazu řádek po řádku | tabulka níže | žádná díra |
| 3 | Kroky důkazu na konkrétních hodnotách | `scripts/a1_proof_audit.py 200 16`, `results/a1_proof_audit.txt` | K1 (81 127), K3 na všech rozloženích pro n ≤ 12, m ≤ 4 (33 249), K4 (81 127 konstrukcí, 193 311 úrovní): 0 selhání |
| 4 | Protipříklady, nová implementace levé strany: maximální počet přenosů při sčítání m čísel v soustavě o základu p, DP s přenosem jako stavem | `scripts/a1_attack.py`, `results/a1_attack.txt`: náhodně n ≤ 59 727, m ≤ 199 (200 dvojic, všechna p ≤ n+m); n+m u mocnin p ∈ {2,3,5,7,13}, m ∈ {2, 3, p−1, p, p+1, p², 2p+1, 50} (1 002); hill climbing na nejmenší rezervu kroku 4 (30) | 0 selhání |
| 5 | Křížové kontroly levé strany | `a1_attack.py brute`: přímo velkými čísly přes všechna rozložení, m ≤ 5, n ≤ 40 (153 dvojic); `a1_attack.py knap`: DP přenosů proti max-plus batohu nad ciferným součtem (9 391 trojic n ≤ 120, m ≤ 8) | 0 selhání / 0 nesouladů |
| – | Lean | nezkoušeno; viz `BLOCKED.md` | neověřeno |

### Audit důkazu
| Krok | Hodnocení | Poznámka |
|---|---|---|
| 1: v_p(pravá strana) = Σ β_i | OK | záměna sčítání j ↔ i; #{j ≤ m−1 : p^i | n+j} = ⌊N/q⌋ − ⌊n/q⌋ |
| 2: Legendre | OK | |
| 3: horní mez | OK | ⌊(x−1)/q⌋ = ⌈x/q⌉ − 1 pro x ≥ 1; Σ⌈x_t/q⌉ ≥ max(m, ⌈S/q⌉); ⌈(N+1)/q⌉ = ⌊N/q⌋ + 1 |
| 4: existence e, Q ≥ m, Q ≤ mp − [r>0] | OK | z ⌈S/P⌉ > m a ⌈S/(pP)⌉ ≤ m |
| 4: volba y_t | OK | rozsah součtů [m−1+[r=0], mp−[r>0]] obsahuje Q; mezihodnoty dosažitelné po jedné |
| 4: rovnost na úrovních i ≤ e a i > e | OK | pro i ≤ e: q | P; pro i > e: x_t ≤ pP ≤ q |
| 5: závěr přes valuace | OK | n = 0 zvlášť; prvočísla p > N mají obě valuace 0 |

**Co zůstává neověřeno:** formální důkaz a novost. Pro m = 2 jde o Farhiho identitu. Multinomická verze je tak přímočaré
zobecnění (stejná technika po prvočíslech), že je spíš pravděpodobné, že je známá. Hledání ji ale nenašla.

---
## Původní záznam (1. běh, ponechán beze změn)

**Stav:** prošel kontrolami (rozsah, netriviální, novost označena). Důkaz sepsán (AI), **neověřen Leanem ani člověkem**.

## Znění

Značení: L(x) = lcm(1, 2, …, x), L(0) = 1. Pro n ≥ 0 a m ≥ 1 buď

M(n, m) = lcm { n! / (k₁! k₂! ⋯ k_m!) : k_i ≥ 0 celá, k₁ + ⋯ + k_m = n }.

**Tvrzení.** Pro všechna n ≥ 0, m ≥ 1:

M(n, m) = ∏_{j=1}^{m−1} L(⌊(n+m−1)/j⌋) / ∏_{j=1}^{m−1} (n+j).

Ekvivalentně (přes n! = ∏_{j≥1} L(⌊n/j⌋), což plyne z Legendreova vzorce):
M(n, m) = n! / ∏_{j=m}^{n+m−1} L(⌊(n+m−1)/j⌋).

Pro m = 2 je to Farhiho identita lcm_k C(n,k) = L(n+1)/(n+1) ([arXiv:0906.2295](https://arxiv.org/abs/0906.2295)). Pro m ≥ n dostaneme M = n!.

Prvních pár členů pro m = 3: 1, 2, 6, 12, 60, 180, 420, 1680, 15120, 12600, 138600 (n = 1..11).

## Objev

`scripts/a_lcm_rows.py` a `scripts/a_families.py`: fit p-adických valuací pro n ≤ 27 a m ≤ 6 (lineární soustava pro exponenty ansatzu ∏ L(⌊(n+j)/d⌋)^e · ∏ (n+j)^f). Explicitně se vzorec porovnal pro n ≤ 30 a m ≤ 6.

## Ověření rozsahu

`scripts/a_verify.py A1 300 12`: pro každé prvočíslo p ≤ n+m se spočítá max_k v_p(multinomický koeficient) přesně, dynamickým programováním nad ciferným součtem v soustavě o základu p (Legendre: v_p = (Σ s_p(k_i) − s_p(n))/(p−1)). Výsledek se porovná s v_p pravé strany.
- Rozsah: 0 ≤ n ≤ 300, 2 ≤ m ≤ 12, všechna prvočísla p ≤ n+m.
- **211 904 trojic (n, m, p), 0 selhání.** (`results/a1_verify.txt`)
- Konstrukce maximalizátoru z důkazu (krok 4) strojově ověřena na 43 720 trojicích (n ≤ 160, m ≤ 13), 0 selhání (`scripts/a_proof_checks.py`, `results/a_proof_checks.txt`).

## Triviálnost

Neplyne z definice ani z jedné řádky algebry: horní mez je Legendre po úrovních, ale rovnost vyžaduje, aby jediné rozložení dosáhlo maxima na všech úrovních p^i najednou (krok 4). Jde o zobecnění Farhiho identity, ne o její přímý důsledek.

## Novost (označeno: v prohledaných zdrojích nenalezeno; netvrdím, že je nové)

- OEIS, hledání podle členů `1,2,6,12,60,180,420,1680,15120,12600,138600` (m=3) a `1,2,6,24,60,360,1260,10080,15120,151200` (m=4): **0 zásahů**. Slovní hledání „least common multiple multinomial“: jen nesouvisející posloupnosti (A219365, A219434, A000670, A000045). (`results/novelty/A_oeis.txt`)
- arXiv API, `abs:"least common multiple" AND abs:multinomial`: 0 zásahů. (`results/novelty/A_arxiv.txt`)
- Formal Conjectures (klon z 2026-12-28, commit 017f9f7): žádný soubor nekombinuje lcm a multinomické/binomické koeficienty v tomto smyslu.
- Web (2 dotazy): nalezeny jen identity pro jeden řádek binomických koeficientů (Farhi; Hong [arXiv:0907.3401](https://arxiv.org/abs/0907.3401); q-analogie Guo [arXiv:0907.2870](https://arxiv.org/abs/0907.2870); Bousla–Farhi [arXiv:1907.06700](https://arxiv.org/abs/1907.06700)). Multinomickou verzi jsem nenašel.
- Pozor: jde o přirozené zobecnění, takže je dost pravděpodobné, že je známé v literatuře, kterou tato hledání nepokryla.

## Důkaz (pokus 1, úplný; AI, neověřeno)

Fixuj prvočíslo p, piš N = n+m−1, S = N+1 = n+m. Pro n = 0 jsou obě strany 1. Dále n ≥ 1.

**Krok 1 (valuace pravé strany).** v_p(L(x)) = #{i ≥ 1 : p^i ≤ x}. Proto
Σ_{j=1}^{m−1} v_p L(⌊N/j⌋) = Σ_{i≥1} #{1 ≤ j ≤ m−1 : j·p^i ≤ N} = Σ_i min(m−1, ⌊N/p^i⌋),
Σ_{j=1}^{m−1} v_p(n+j) = Σ_i #{j ∈ [1, m−1] : p^i | n+j} = Σ_i (⌊N/p^i⌋ − ⌊n/p^i⌋).
Rozdíl: v_p(pravá strana) = Σ_{i≥1} β_i, kde β_i = ⌊n/p^i⌋ − max(0, ⌊N/p^i⌋ − (m−1)).

**Krok 2 (Legendre).** v_p(n!/∏k_t!) = Σ_{i≥1} (⌊n/p^i⌋ − Σ_t ⌊k_t/p^i⌋).

**Krok 3 (horní mez).** Polož x_t = k_t + 1 ≥ 1, Σ x_t = S. Pak ⌊k_t/q⌋ = ⌈x_t/q⌉ − 1 a Σ_t ⌈x_t/q⌉ ≥ max(m, ⌈S/q⌉). Odtud Σ_t ⌊k_t/q⌋ ≥ max(0, ⌈S/q⌉ − m) = max(0, ⌊N/q⌋ + 1 − m). Každý sčítanec v kroku 2 je tedy ≤ β_i, a proto v_p(každý multinomický koeficient) ≤ v_p(pravá strana).

**Krok 4 (dosažení).** Buď e ≥ 0 největší s ⌈S/p^e⌉ > m (existuje, protože ⌈S/1⌉ = n+m > m a ⌈S/p^i⌉ → 1). Polož P = p^e, S = QP + r, 0 ≤ r < P. Z ⌈S/P⌉ > m plyne Q ≥ m (a r > 0, pokud Q = m). Z ⌈S/(pP)⌉ ≤ m plyne S ≤ mpP, tedy Q ≤ mp, a Q ≤ mp − 1, pokud r > 0.
Zvol celá y_1, …, y_m s y_t ∈ [1, p] pro t < m, y_m ∈ [1, p] pro r = 0, y_m ∈ [0, p−1] pro r > 0 a Σ y_t = Q. To jde, protože Q leží v dosažitelném rozsahu součtů [m−1+[r=0], mp−[r>0]].
Polož x_t = y_t·P (t < m), x_m = y_m·P + r. Pak 1 ≤ x_t ≤ pP a Σ x_t = S. Pro úroveň q = p^i:
- i ≤ e: q | P, proto Σ_t ⌈x_t/q⌉ = QP/q + ⌈r/q⌉ = ⌈S/q⌉ = max(m, ⌈S/q⌉), protože ⌈S/q⌉ ≥ ⌈S/P⌉ > m.
- i > e: q ≥ pP ≥ x_t ≥ 1, proto každé ⌈x_t/q⌉ = 1 a součet je m = max(m, ⌈S/q⌉), protože ⌈S/q⌉ ≤ ⌈S/(pP)⌉ ≤ m.
Rovnost tedy nastává na všech úrovních a k_t = x_t − 1 dosahuje v_p(pravá strana).

**Krok 5.** v_p(M(n,m)) je maximum v_p přes všechna rozložení, takže se rovná v_p(pravé strany) pro každé p. Obě strany jsou kladná racionální čísla se stejnými valuacemi, a jsou proto rovny. ∎

## Zobecnění na posloupnosti se silnou dělitelností (oblast F, dodatek)
Pro posloupnost kladných celých čísel u se silnou dělitelností (gcd(u_a, u_b) = u_gcd(a,b), např. Fibonacciho,
Pellova čísla, q-čísla (q^n − 1)/(q − 1), obecné Lucasovy posloupnosti v absolutní hodnotě) nahraď n! → u_1⋯u_n,
binomické/multinomické koeficienty → u-binomické, L(x) → lcm(u_1, …, u_x) a n → u_n.
- Přímý test (`scripts/f_lucas_probe.py`): Fibonacci, q = 2, q = 3, Pell, (P,Q) = (3,1): m = 2, 3, 4, n < 40, 0 selhání.
- Test na úrovni valuací (`scripts/f_chain_test.py`, `results/f_chain_test.txt`): pro prvočíslo p je p^e | u_n ⟺ r_e | n
  pro řetězec r_1 | r_2 | …, takže v_p(u_n) = #{e : r_e | n}. Identita byla ověřena pro 168 řetězců
  (108 tvaru (z,…,z, zp, zp², …) jako u Lucasových posloupností a 60 s náhodnými podíly), n < 36: 0 selhání.
- Farhiho identitu samotnou pro tyto posloupnosti dokázali Bousla a Farhi (arXiv:1907.06700, Věta 2.1; v revizi
  otevřeno a přečteno). Zobecnění tohoto kandidáta se v hledáních nenašlo.
- Důkaz pro obecné řetězce nebyl přezkoumán (TODO): konstrukce v důkazu A1 pracuje s ciframi v soustavě o základu p
  a je potřeba ověřit, že stačí dělitelnost r_j | r_{j+1}.

## Lean

TODO. Důkaz není krátký: potřebuje Legendreův vzorec pro multinomické koeficienty, lcm přes Finset a explicitní konstrukci. Formalizaci jsem nezkoušel.
