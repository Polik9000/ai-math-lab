# REPORT

Nic z níže uvedeného není ověřený důkaz, dokud to nepotvrdí Lean nebo člověk. „Novost: nenalezeno“ znamená jen, že uvedená hledání nic nenašla.

| Kandidát | Znění (zkráceně) | Rozsah ověření | Novost | Stav důkazu |
|---|---|---|---|---|
| [A1](candidates/A1-lcm-multinomial.md) | lcm multinomických koef. n s ≤ m částmi = ∏_{j<m} L(⌊(n+m−1)/j⌋)/∏_{j<m}(n+j) | n ≤ 300, m ≤ 12, všechna p: 211 904 trojic (objev: n ≤ 27, m ≤ 6) | nenalezeno (OEIS 0 zásahů, arXiv, FC, web) | důkaz sepsán (AI), Lean TODO |
| [A2](candidates/A2-lcm-box-partitions.md) | lcm_a PP(a,n−a,c) = H(c)²∏_{j=c}^{2c−1}L(n+j)/∏_{i,i'≤c}(n+i+i'−1) pro n ≥ c−2 | c ≤ 14, n ≤ 220 a c ≤ 24, n ≤ 110: 3 949 dvojic (objev: c ≤ 4, n ≤ 40) | nenalezeno (OEIS 0 zásahů, arXiv, FC, web) | důkaz sepsán (AI), kroky strojově zkontrolovány, Lean TODO |
| [A3](candidates/A3-lcm-consecutive-rows.md) | lcm_{k≤n} ∏_{t<c} C(n+t,k) = ∏_{t=1}^{c} L(n+t)/(n+t) pro n ≥ 2c−5 (ostré) | c ≤ 20, n ≤ 600: 11 696 dvojic (objev: c ≤ 3, n ≤ 30) | nenalezeno (OEIS 0 zásahů, arXiv, FC, web) | důkaz sepsán (AI), Lean TODO |
| [B2](candidates/B2-maw-bispecial-identity.md) | #MAW(w) = σ + Σ_{u bispec.}(|L(u)|−1)(|R(u)|−1); binárně MAW = BS + 2 | binární: všech 33 554 430 slov délky ≤ 24 (objev: n ≤ 14); σ = 3, 4, 5: 70 897 slov | nenalezeno (Fici 2412.21145 a Inenaga a kol. 2402.18090 přečteny; arXiv, OEIS, FC); MRS 2002 a Carpi–de Luca 2001 nečteny | důkaz sepsán (AI), Lean TODO |
| [D1](candidates/D1-gaps-as-sums-of-two-gaps.md) | m ≥ 3: mezery, které nejsou součtem dvou mezer, jsou {1} ∪ {F, je-li S symetrická}; (b) m ≥ 4, dvě různé mezery: {1,2} ∪ {F, je-li S ireducibilní}, výjimky S_m, ⟨4,5⟩ | všech 23 663 126 pologrup rodu ≤ 31 (objev: g ≤ 18, 33 255) | nenalezeno (arXiv API, web, Eliahou a kol. 2011.09187, Bhardwaj–Cisto–Deshpande 2611.20086, García-Sánchez minikurz, FC); pomocná lemmata známá (Bras-Amorós–Bulygin 0810.1619); Komeda 1998, Oliveira 1991 nečteny | důkaz sepsán (AI), Lean TODO |

## Zamítnuté (nepočítají se do metriky)

| Kandidát | Znění (zkráceně) | Rozsah ověření | Důvod zamítnutí |
|---|---|---|---|
| [C1](candidates/C1-mindom-vs-tdom.md) | mindom(G) ≤ tdom(G) pro souvislé G, n ≥ 3; rovnost jen pro korony | souvislé grafy n = 4..10 (11 989 760), stromy n ≤ 17 | protipříklady: stromy n = 15 (2) a n = 17 (5) |
| [C2](candidates/C2-domination-polynomial-at-minus-one.md) | D(G,−1) = (−1)^{α(G)} pro chordální G | stromy n ≤ 16 (32 506), chordální souvislé grafy n ≤ 8 (1 966) | známé: důsledek věty Taylan (2016) přes arXiv:2312.02639, Věta 4.5; lesy: Marietti–Testa |
| B1, B3, B4 a další z oblasti B | viz STATUS.md | – | známé nebo triviální |
