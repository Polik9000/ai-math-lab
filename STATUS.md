# STATUS

## 3. běh – formalizace A3 v Lean 4 + Mathlib – HOTOVO
- Hlavní věta prošla: **ano** (`A3.statement`). Ostrost pro všechna r: **ano** (`A3.sharp`), přesný deficit v₂ = 1 (`A3.sharp_deficit`).
- Metrika: **47/47** lemmat a vět bez `sorry`; `Todo.lean` prázdný; jen standardní axiomy (`results/a3_lean_axioms.txt`).
- Znění (`lean/A3/Statement.lean`) proti kandidátovi: věcná nesrovnalost žádná, jen název souboru v zadání (`REPORT.md`).
- Verdikt v `candidates/A3-lcm-consecutive-rows.md`: **formalizováno**. Novost A3 dál neověřena.

## Revize (2. běh) – pokus vyvrátit kandidáty D1, A3, A2, A1, B2 – HOTOVO
- D1 (vč. D2): **ZNÁMÉ** (Oliveira 1991, Věty 1.1/1.3 a 1.7). Lean formalizace hotová (`lean/D1Gaps.lean`).
- A3: **PŘEŽIL** (4 kontroly). A2: **PŘEŽIL** (4 kontroly). A1: **PŘEŽIL** (4 kontroly).
- B2: **PŘEŽIL** (4 kontroly), pravděpodobně folklór; MRS 2002 a Carpi–de Luca 2001 nedostupné.
- Metrika revize: kandidátů s konečným verdiktem **5/5**. Vyvráceno 0, díra v důkazu 0.
- Žádný důkaz kromě D1 (Lean) není ověřený (stav po 2. běhu; ve 3. běhu přibyl A3 v Leanu). Kroky pro člověka: `NEXT.md`, část „Revize“.

### Metrika 1. běhu (před revizí)
Metrika (kandidáti, kteří prošli všemi kontrolami: rozsah, netriviální, novost ověřena/označena): **5**

| Oblast | Stav | Kandidáti |
|---|---|---|
| A. LCM/GCD řádků kombinatorických trojúhelníků | hotovo | A1, A2, A3 |
| B. Statistiky na binárních slovech | hotovo | B2 |
| C. Malé grafy a stromy (nauty) | hotovo, bez kandidáta | – (C1 vyvrácen, C2 známé) |
| D. Numerické pologrupy | hotovo | D1 |
| E. Rozklady čísel (partitions) | hotovo, bez kandidáta | – |
| F. Posloupnosti se silnou dělitelností (u-analogie oblasti A) | hotovo, bez nového kandidáta | – (zobecnění A1, A3 připsána k nim) |
| G. Součtové a rozdílové množiny A ⊆ [0, n] | hotovo, bez kandidáta | – (G1 vyvrácen) |

Stagnace: oblastí bez nového kandidáta po sobě: **3** (E, F, G). **Konec běhu podle pravidla stagnace.**

## Oblast A (hotovo)
- Prohledáno ~55 trojúhelníků (lcm i gcd řádku) fitem p-adických valuací (`scripts/a_lcm_rows.py`, `results/a_search.txt`).
- Zahozeno jako triviální nebo známé: lcm_k C(n,k) (Farhi), lcm_k kC(n,k) = L(n) (Nair), lcm C(2n,k) a lcm C(2n+1,2k) (specializace Farhiho), lcm k²C(n,k) a gcd-tvary typu gcd_k kC(n,k) = n (jedna řádka algebry).
- Zbylé nálezy se slily do tří rodin: A1 (multinomické), A2 (MacMahonovy krabice, obsahuje Narayanova čísla), A3 (součin po sobě jdoucích řádků).
- Všechny tři mají sepsaný důkaz (AI, neověřený). Lean: TODO, nic z toho není krátké.

## Oblast B (hotovo)
- C program `scripts/b_wordstats.c`: 34 statistik na všech binárních slovech, n ≤ 20 uloženo, n = 21..24 souhrnně. Proti referenci v Pythonu: 0 nesouladů.
- Hledány rovnosti rozdělení (i zjemněné podle počtu jedniček, s posunem, „zrcadlené“ n+c−t, na podtřídách), symetrická sdružená rozdělení, bodové meze konstantní v n a extrémy.
- Jediná rovnost rozdělení: INV ~ MAJ (MacMahon, známé; slouží jako kontrola správnosti).
- **Kandidát B2:** MAW = BS + 2, zobecněno na σ písmen.
- Zahozeno:
  - B1 „každé slovo délky n má přesně n privilegovaných faktorů“ – známé (Peltomäki, arXiv:1306.6768: každá pozice přidá právě jeden nový privilegovaný faktor).
  - B3 „max MAW = n, 6 maximalizátorů“ – známé (mez Mignosi–Restivo–Sciortino 2002; maximalizátory z Ficiho Prop. 9, arXiv:2412.21145, přes B2).
  - B4 „max počet neohraničených faktorů = ⌊n²/4⌋+2, maximalizátory = konjugáty 0^⌊n/2⌋1^⌈n/2⌉, počet lcm(n,2)“ – ověřeno do n = 24, ale **triviální**: neohraničený faktor délky ≥ 2 začíná a končí různými písmeny, první výskyty dávají prosté zobrazení do dvojic (i<j) s w_i≠w_j, kterých je #0·#1.
  - max LY = ⌊n²/4⌋+2 – známé (Glen–Simpson–Smyth, arXiv:1701.00928). max PL – v OEIS A090701 (Ravsky).
  - BORD + LUB ≤ n, PER + BORD ≤ n, LPF + PL ≤ n+1, PL + LPS ≤ n+1, LRF + SAW ≤ n, LRF + PL ≤ n, BORD + PL ≤ n – triviální nebo slabé (těsné jen na 0^n), mají důkaz na jeden či dva řádky.
  - ONES + PL ≤ n+1 (tj. PL ≤ min(#0,#1)+1) – nezkoumáno do hloubky; pravděpodobně snadné. Zapsáno do NEXT.md.

## Oblast C (hotovo, bez kandidáta)
- Stromy n ≤ 14 (28 invariantů, `scripts/c_trees.py`), souvislé grafy n ≤ 8 (`scripts/c_graphs.py`), C checker `scripts/c_domcount.c`, polynomy 9 rodin množin `scripts/c_polys.c` + `scripts/c_poly_search.py`.
- Dvojice X ≤ Y na stromech (`results/c_trees_pairs.txt`): vše buď triviální (i(T) ≤ dom(T): doplněk nezávislé množiny je vrcholové pokrytí, tedy dominující; mis ≤ mindom; γ ≤ α; König), nebo známé.
- **C1 vyvrácen:** mindom ≤ tdom s rovností jen pro korony H∘K1. Platí na všech 11 716 571 souvislých grafech n = 10 a na stromech n ≤ 14, ale stromy n = 15 (2×) a n = 17 (5×) jsou protipříklady. Viz `candidates/C1-mindom-vs-tdom.md`, `results/c1_counterexamples.txt`.
- **C2 známé:** D(G,−1) = (−1)^{α(G)} pro chordální G. Plyne z Taylanovy věty (dominance complex chordálního grafu ≃ S^{τ−1}, citováno jako Věta 4.5 v arXiv:2312.02639); pro lesy Marietti–Testa arXiv:math/0703351. Viz `candidates/C2-domination-polynomial-at-minus-one.md`.
- Dále známé: TDOM(F,−1) ∈ {0,1} (Hu a kol., arXiv:1607.00400, Věta 7); IND(T,−1) ∈ {−1,0,1}; CDOM(T,−1) = 0 je triviální.

## Oblast D (hotovo)
- `scripts/d_semigroups.c`: 23 statistik všech pologrup rodu ≤ 23 (průchod stromem), proti nezávislé referenci `scripts/d_reference.py` (výčet podmnožin) pro g ≤ 12: 0 nesouladů. Počty n_g souhlasí s OEIS A007323 do g = 31.
- `scripts/d_search.py` (rody 6..18): rovnosti rozdělení, symetrická sdružená rozdělení, meze nezávislé na g (`results/d_search.txt`).
- **Kandidát D1:** mezery, které nejsou součtem dvou mezer, jsou pro m ≥ 3 přesně {1} nebo {1, F} (symetrická S); zjemnění (b) pro dvě různé mezery s výjimkami S_m a ⟨4,5⟩. Ověřeno na všech 23 663 126 pologrupách rodu ≤ 31. Důkaz sepsán; opírá se o známá lemmata Bras-Amorós–Bulygin (arXiv:0810.1619), proto je netrivialita hraniční.
- Zahozeno jako triviální: L = SS + 1 (každý nenulový prvek S pod F je součtem dvou mezer: jinak by s−1, …, s−m+1 ∈ S a vodič by byl ≤ s); M + G2 ≤ g + 1 (rovnost přesně pro F < 2m, počítáno Fibonacciho čísly, známé); min |2G| = 2g − 1 (|A+A| ≥ 2|A| − 1); |2G| ≤ 3g − 3 do g = 15 a 2 výjimky v g = 16 (Buchweitz, známé); ostatní meze v (3) jsou jednořádkové.

## Oblast E (hotovo, bez kandidáta)
- `scripts/e_partitions.c`: 41 statistik pro každý rozklad a jeho konjugát (n ≤ 40), proti referenci `scripts/e_reference.py` pro n ≤ 14: 0 nesouladů.
- `scripts/e_search.py` (n = 4..24): rovnosti rozdělení X ~ Y + c, symetrická sdružená rozdělení, rovnosti součtů (`results/e_search.txt`). `scripts/e_euler.py`: refinace Eulerovy věty (distinct vs. odd, n = 6..30, `results/e_euler.txt`).
- Nalezeno jen známé nebo jednořádkové:
  - K ~ L, OD ~ ALT, SM ~ ML, SG ~ G1, G2 ~ NR: konjugace.
  - DE ~ G2 ~ NR (různé sudé velikosti ~ opakované velikosti): jednořádková identita generujících funkcí Π(1+(x−1)q^{2j})/Π(1−q^j).
  - EV ~ LR (počet sudých částí ~ největší opakovaná část): známé (problém Andrewse a Deutsche, Smoot–Yang, arXiv:2312.09973; nalezeno web search, článek neotevřen); trojúhelník je OEIS A116482.
  - Σ D = Σ ONES (Stanley), Σ SG = Σ DO, Σ DE = Σ P2 = Σ NR = Σ G2: jednořádkové generující funkce.
  - RUNS(distinct) ~ D(odd) (Sylvester), ALT(distinct) ~ K(odd) (známá refinace Eulerovy věty), ostatní triviální (konstantní statistiky).

## Oblast F (hotovo, bez nového kandidáta)
- Analogie oblasti A pro posloupnosti se silnou dělitelností (Fibonacci, Pell, q-čísla, Lucasovy posloupnosti).
- Farhiho identita pro ně je známá (Bousla–Farhi, arXiv:1907.06700).
- A1 a A3 platí i v této obecnosti (přímý test a test na úrovni valuací pro 168 řetězců dělitelů, 0 selhání; `results/f_chain_test.txt`). Je to zobecnění vlastních kandidátů, proto je připsáno k A1 a A3 a nepočítá se jako nový kandidát.

## Oblast G (hotovo, bez kandidáta)
- `scripts/g_sumsets.c`: 19 aditivních statistik (|A+A|, |A−A|, |3A|, jednoznačné součty, bloky, …) pro všechny {0,n} ⊆ A ⊆ [0,n], n ≤ 22 (4 194 303 množin); reference `scripts/g_reference.py`, n ≤ 12: 0 nesouladů.
- `scripts/g_search.py` (afinní meze, `results/g_search.txt`): téměř vše klasické (Freiman, Cauchy–Davenport v Z, |A+A| ≤ 2n+1) nebo součet dvou triviálních mezí (např. RA + LO ≤ 2n + 3 − K, rovnosti Fibonacciho čísla). Minimum 4 jednoznačných součtů je triviální (0, a_1, n + a_{k−2}, 2n).
- `scripts/g_equidist.py`: žádné netriviální rovnosti rozdělení (`results/g_equidist.txt` prázdný).
- G1 (|A−A| + |A| − 1 ≤ |3A|): platí pro n ≤ 22, ale hill climbing našel explicitní protipříklad s rozpětím 34; zamítnuto (viz kandidát).

## Prostředí
- nauty 2.9.3 a Lean 4.37.1 nainstalovány do scratchpadu (mimo repozitář).
- OEIS, arXiv API, Formal Conjectures (git) i web search jsou dostupné.
