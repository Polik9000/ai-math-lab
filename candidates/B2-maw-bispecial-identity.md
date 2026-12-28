# B2: Počet minimálních absentních slov = σ + Σ přes bispeciální faktory

**Stav:** prošel kontrolami (rozsah, netriviální, novost označena). Důkaz sepsán (AI, pokus 1), **neověřen Leanem ani člověkem**.

## Znění

Buď w neprázdné slovo nad abecedou Σ s σ písmeny (ne všechna se musí v w vyskytovat). F je množina faktorů w včetně prázdného slova. Pro u ∈ F je L(u) = {a ∈ Σ : au ∈ F} a R(u) = {b ∈ Σ : ub ∈ F}. Faktor u je bispeciální, pokud |L(u)| ≥ 2 a |R(u)| ≥ 2. MAW(w) je počet minimálních absentních slov (slov mimo F, jejichž všechny vlastní faktory leží v F).

**Tvrzení.** MAW(w) = σ + Σ_{u ∈ F bispeciální} (|L(u)| − 1)(|R(u)| − 1).

**Binární případ (původní nález):** MAW(w) = BS(w) + 2, kde BS(w) je počet bispeciálních faktorů (včetně prázdného slova, pokud w obsahuje obě písmena).

Důsledek: známé meze „MAW ≤ n“ (Mignosi–Restivo–Sciortino 2002) a „nejvýše n−2 bispeciálních faktorů“ (Carpi–de Luca 2001, de Luca 1999, Raffinot 2001, citováno podle Fici [arXiv:2412.21145](https://arxiv.org/abs/2412.21145)) jsou pro binární slova ekvivalentní. Ficiho charakterizace slov s n−2 bispeciálními faktory (jeho Prop. 9, sepsaná jako „sketch“) tak dává i všechna binární slova s n minimálními absentními slovy. Data to potvrzují: maximalizátorů MAW je 6 pro n ≥ 7 a 8 pro n = 6.

## Objev

`scripts/b_wordstats.c` + `scripts/b_search.py`: mezi 34 statistikami na všech binárních slovech délky 1..14 byl MAW − BS jediný rozdíl dvou statistik, který je konstantní (= 2) pro všechna slova (`results/b_search.txt`).

## Ověření rozsahu

- Binární, C program (`scripts/b_wordstats.c`): **všechna slova délky 1..24, celkem 33 554 430 slov, 0 selhání** (n ≤ 20: `scripts/b_search2.py` nad surovými daty, `results/b_search2.txt`; n = 21..24: souhrnný režim, `results/b_summary_21..24.txt`). Objeveno na n ≤ 14 (32 766 slov).
- C program je pro MAW, RS a další statistiky porovnán s nezávislou implementací hrubou silou v Pythonu (`scripts/b_reference.py`, n ∈ {1, 2, 5, 8, 11}: 0 nesouladů).
- Obecná abeceda, nezávislý Python (`scripts/b2_general.py`): σ = 2 (n ≤ 14), σ = 3 (n ≤ 9), σ = 4 (n ≤ 7), σ = 5 (n ≤ 6): **103 663 slov, 0 selhání** (`results/b2_general_s*.txt`).

## Triviálnost

Neplyne z definice ani z jedné řádky algebry. Potřebuje teleskopickou sumu druhých diferencí faktorové složitosti (Cassaigneova technika pro nekonečná slova) a rozbor okrajových členů, které vznikají jen u konečných slov. Důkaz je ale krátký (viz níže), takže může jít o folklór.

## Novost (označeno: v prohledaných zdrojích nenalezeno; netvrdím, že je nové)

- Fici, „The Shortest Interesting Binary Words“ ([arXiv:2412.21145](https://arxiv.org/abs/2412.21145), přečteno celé HTML): uvádí obě meze a charakterizaci maximalizátorů bispeciálních faktorů, ale **žádnou identitu mezi počty** MAW a bispeciálních faktorů.
- Inenaga a kol., „Computing MAWs and Extended Bispecial Factors with CDAWG Space“ ([arXiv:2402.18090](https://arxiv.org/abs/2402.18090), přečteno celé HTML): množinová identita MRW ∖ EBF = MAW (Lemma 6) a asymptotika |MAW| = O(σ·e_min), **přesný počet ne**.
- arXiv API: `abs:"minimal absent words" AND abs:bispecial` (1 zásah, výše), `abs:"minimal forbidden" AND abs:"special factors"` (0), `abs:"minimal absent words" AND abs:"number of"` (6 zásahů; abstrakty 2105.08496, 1909.02804, 1806.02718 přečteny, nic takového neuvádějí) (`results/novelty/B_arxiv.txt`).
- OEIS: slovní hledání „minimal absent words“: jen A400892 (nesouvisí). Formal Conjectures: žádný soubor o absentních slovech ani bispeciálních faktorech.
- Neprohledáno (nedostupné jako plný text): Mignosi–Restivo–Sciortino 2002 a Carpi–de Luca 2001. Tam by se identita mohla vyskytovat.

## Důkaz (pokus 1, úplný; AI, neověřeno)

Piš f_k = počet faktorů délky k (f_0 = 1, f_k = 0 pro k > n) a E(u) = {(a,b) : aub ∈ F}.

1. Každý faktor délky k+1 se jednoznačně zapíše jako au (u ∈ F, protože přípony faktorů jsou faktory). Proto Σ_{|u|=k} |L(u)| = f_{k+1}, stejně Σ_{|u|=k} |R(u)| = f_{k+1} a Σ_{|u|=k} |E(u)| = f_{k+2}.
2. Teleskopicky: Σ_{u∈F} (|E(u)| − |L(u)| − |R(u)| + 1) = Σ_{k≥0} (f_{k+2} − 2f_{k+1} + f_k) = −(f_1 − f_0) = 1 − f_1.
3. Minimální absentní slova jsou (i) chybějící písmena, kterých je σ − f_1, a (ii) slova aub (u ∈ F, i prázdné) s au, ub ∈ F a aub ∉ F. Každý vlastní faktor slova aub je totiž faktorem au nebo ub. Pro dané u je jich |L(u)|·|R(u)| − |E(u)|, protože E(u) ⊆ L(u) × R(u).
4. Tedy MAW = σ − f_1 + Σ_u (|L||R| − |E|) = σ − f_1 + Σ_u (|L|−1)(|R|−1) + Σ_u (|L|+|R|−1−|E|) = σ − 1 + Σ_u (|L(u)|−1)(|R(u)|−1), kde poslední rovnost používá krok 2.
5. Okrajové členy: je-li L(u) = ∅, vyskytuje se u jen na pozici 0, tedy právě jednou, a proto |R(u)| ≤ 1. Přitom |R(u)| = 0, právě když u = w. Symetricky pro R(u) = ∅. Faktory s |L| ≤ 1 nebo |R| ≤ 1 tedy přispívají 0, kromě u = w, které přispívá (−1)(−1) = 1. Odtud MAW = σ + Σ_{u bispeciální} (|L|−1)(|R|−1). ∎

Pro σ = 2 je |L| = |R| = 2 u každého bispeciálního faktoru, takže vychází MAW = 2 + BS.

## Lean

TODO. Důkaz je krátký, ale formalizace potřebuje konečné množiny faktorů, bijekce v kroku 1 a teleskopickou sumu. Odhaduji to na stovky řádků; nezkoušel jsem to.
