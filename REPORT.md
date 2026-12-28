# REPORT

## Revize kandidátů (2. běh: pokus kandidáty vyvrátit)
Cílem bylo zjistit, kteří kandidáti přežijí, ne je potvrdit. Verdikty: ZNÁMÉ / VYVRÁCENO / DÍRA V DŮKAZU / PŘEŽIL.
„PŘEŽIL“ znamená jen, že se vyvrátit nepodařilo. **Žádný z přeživších důkazů není ověřený** (Lean ani člověk).
Pro každý kandidát se použil kód nezávislý na skriptech 1. běhu: jiná implementace levé strany a samostatná kontrola každého kroku důkazu.

| Kandidát | Verdikt | Co bylo ověřeno (a čím) | Co zůstává neověřeno |
|---|---|---|---|
| [D1](candidates/D1-gaps-as-sums-of-two-gaps.md) (vč. D2 = část (b)) | **ZNÁMÉ** | (a) = Oliveira 1991, Věty (1.1)(ii), (1.3); (b) = Oliveira 1991, Věta (1.7)(i) se stejnými výjimkami (článek přečten ze skenu GDZ). **Lean 4 + Mathlib**: (a) celé, (b) těžký směr a opačný směr pro výjimky, bez `sorry`, jen standardní axiomy. Audit důkazu: žádná díra, 1 nepřesná vedlejší poznámka (m = 3). Každý krok na všech 93 141 pologrupách rodu ≤ 20: 0 selhání. Náhodné a cílené hledání (rod až 79 600): 0 protipříkladů | Lean: případ x = F v (b) ve tvaru přes počítání (F ≥ 2g − 2); Buchweitz 1976 a Komeda 1998 nedostupné |
| [A3](candidates/A3-lcm-consecutive-rows.md) | **PŘEŽIL** (4 kontroly) | audit řádek po řádku (bez díry; těsné jen pro p = 2, n = 2^{E+1}−2, c = 2^E+1, což odpovídá ostrosti); kroky v kódu: n ≤ 400, c ≤ 60, 34 mil. kontrol řádků; nová implementace přes Legendre: okraj c ≤ 300, náhodně n ≤ 20 000, mocniny prvočísel, těsná rodina do n = 131 074, hill climbing; velká čísla c ≤ 8, n ≤ 259. Vše 0 selhání. Literatura: 7 článků a 4 otázky MSE, nic | novost (Google Scholar nedostupný); Lean; dodatek o posloupnostech se silnou dělitelností neauditován |
| [A2](candidates/A2-lcm-box-partitions.md) | **PŘEŽIL** (4 kontroly) | audit (bez díry; jeden krok jen naznačen, doplněno: R_q = 0 pro q ∈ (n+c, n+2c−1]); kroky v kódu: n ≤ 120, c ≤ 20, 5,3 mil. případů; nová implementace (numpy, superfaktoriály): okraj c ≤ 400, náhodně n ≤ 15 000, c ≤ 599, mocniny prvočísel (c až 4 096), hill climbing; velká čísla z MacMahonova součinu c ≤ 5, n ≤ 30. Vše 0 selhání | novost (i pro Narayanova čísla, c = 2); Lean (MacMahonův vzorec v Mathlibu chybí) |
| [A1](candidates/A1-lcm-multinomial.md) | **PŘEŽIL** (4 kontroly) | audit (bez díry); kroky v kódu: n ≤ 200, m ≤ 16 (81 127 konstrukcí); nová levá strana přes DP přenosů, křížově proti hrubé síle (m ≤ 5, n ≤ 40) a max-plus batohu (9 391 trojic); útoky n ≤ 59 727, m ≤ 199, mocniny prvočísel, hill climbing. Vše 0 selhání | novost (přímočaré zobecnění Farhiho identity, spíš známé); Lean |
| [B2](candidates/B2-maw-bispecial-identity.md) | **PŘEŽIL** (4 kontroly), pravděpodobně folklór | audit (bez díry); každý krok na 7 092 slovech; obě strany ze sufixového automatu (počet MAW algoritmem MF-trie z CMR 1998): všechna slova σ = 3 do n = 12, σ = 4 do 9, σ = 5 do 7, σ = 6 do 6 (381 963), náhodná do délky 59 944, strukturovaná do 50 001, hill climbing; automat proti definici na 4 500 slovech. Vše 0 selhání. Přečteny CMR 1998, Ficiho disertace, Fici–Restivo–Rizzo, Fici 2412.21145: identita tam není | **MRS 2002 a Carpi–de Luca 2001 nedostupné (HTTP 403)**, a právě tam by identita nejspíš byla; Lean |

**Metrika revize:** 5/5 kandidátů má konečný verdikt. ZNÁMÉ: 1 (D1). PŘEŽIL: 4 (A3, A2, A1, B2), každý se 4 nezávislými kontrolami
správnosti (ruční audit, kontrola kroků kódem, útok novou implementací, přímý výpočet nebo křížová kontrola). VYVRÁCENO: 0.
DÍRA V DŮKAZU: 0. Literatura u přeživších nic nenašla, ale novost **není** ověřená.

Max. 5 pokusů o vyvrácení na kandidáta: u každého přeživšího proběhlo 5 rodin útoků (okraj meze, náhodné, cílené na mocniny
prvočísel nebo strukturovaná slova, těsné případy důkazu, hill climbing).

## Původní tabulka (1. běh)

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
| [G1](candidates/G1-differences-vs-triple-sums.md) | \|A−A\| + \|A\| − 1 ≤ \|3A\| pro konečné A ⊂ Z | všech 4 194 303 množin s rozpětím ≤ 22: 0 porušení | explicitní protipříklad {0,3,6,9,12,15,17,18,20,24,26,30,32,34} (\|A−A\| = 67, \|3A\| = 79); i \|A−A\| ≤ \|3A\| obecně neplatí (Ruzsa, arXiv:1601.04146) |
| B1, B3, B4 a další z oblasti B | viz STATUS.md | – | známé nebo triviální |
| Oblast E (rozklady) | EV ~ LR, DE ~ G2 ~ NR, rovnosti součtů | n ≤ 24 (refinace Eulera n ≤ 30) | známé (Andrews–Deutsch / Smoot–Yang, arXiv:2312.09973; Stanley) nebo jednořádkové GF |
| Oblast F (u-analogie) | A1, A3 pro posloupnosti se silnou dělitelností | 168 řetězců dělitelů, 6 Lucasových posloupností | zobecnění vlastních kandidátů, připsáno k A1/A3 |

## Konec běhu
Běh skončil podle pravidla stagnace: oblasti E, F a G po sobě nedaly nového kandidáta.
Metrika: **5** kandidátů prošlo kontrolami rozsahu, triviálnosti a novosti (A1, A2, A3, B2, D1).
Žádný důkaz není ověřený (Lean ani člověk); u všech pěti je sepsaný důkaz AI a Lean je TODO (Mathlib není k dispozici).
*(Poznámka 2. běhu: Mathlib se podařilo nainstalovat a D1 je formalizováno, viz revize nahoře.)*
Doporučené další kroky: viz `NEXT.md` (otevřené body) a „nečteno“ ve sloupci Novost.
