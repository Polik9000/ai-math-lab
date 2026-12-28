# REPORT

Nic z níže uvedeného není ověřený důkaz, dokud to nepotvrdí Lean nebo člověk. „Novost: nenalezeno“ znamená jen, že uvedená hledání nic nenašla.

| Kandidát | Znění (zkráceně) | Rozsah ověření | Novost | Stav důkazu |
|---|---|---|---|---|
| [A1](candidates/A1-lcm-multinomial.md) | lcm multinomických koef. n s ≤ m částmi = ∏_{j<m} L(⌊(n+m−1)/j⌋)/∏_{j<m}(n+j) | n ≤ 300, m ≤ 12, všechna p: 211 904 trojic (objev: n ≤ 27, m ≤ 6) | nenalezeno (OEIS 0 zásahů, arXiv, FC, web) | důkaz sepsán (AI), Lean TODO |
| [A2](candidates/A2-lcm-box-partitions.md) | lcm_a PP(a,n−a,c) = H(c)²∏_{j=c}^{2c−1}L(n+j)/∏_{i,i'≤c}(n+i+i'−1) pro n ≥ c−2 | c ≤ 14, n ≤ 220 a c ≤ 24, n ≤ 110: 3 949 dvojic (objev: c ≤ 4, n ≤ 40) | nenalezeno (OEIS 0 zásahů, arXiv, FC, web) | důkaz sepsán (AI), kroky strojově zkontrolovány, Lean TODO |
| [A3](candidates/A3-lcm-consecutive-rows.md) | lcm_{k≤n} ∏_{t<c} C(n+t,k) = ∏_{t=1}^{c} L(n+t)/(n+t) pro n ≥ 2c−5 (ostré) | c ≤ 20, n ≤ 600: 11 696 dvojic (objev: c ≤ 3, n ≤ 30) | nenalezeno (OEIS 0 zásahů, arXiv, FC, web) | důkaz sepsán (AI), Lean TODO |
| [B2](candidates/B2-maw-bispecial-identity.md) | #MAW(w) = σ + Σ_{u bispec.}(|L(u)|−1)(|R(u)|−1); binárně MAW = BS + 2 | binární: všech 33 554 430 slov délky ≤ 24 (objev: n ≤ 14); σ = 3, 4, 5: 70 897 slov | nenalezeno (Fici 2412.21145 a Inenaga a kol. 2402.18090 přečteny; arXiv, OEIS, FC); MRS 2002 a Carpi–de Luca 2001 nečteny | důkaz sepsán (AI), Lean TODO |
