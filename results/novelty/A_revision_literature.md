# Literatura k A1, A2, A3 (revize, 2. běh)

Co bylo skutečně otevřeno a co v tom stojí. „Nedostupné“ znamená, že text nešlo získat. Neznamená to „nenalezeno“.

## Otevřeno (plný text, pdftotext z arXiv PDF)
| Zdroj | Co v něm je | Vztah k A1/A2/A3 |
|---|---|---|
| B. Farhi, arXiv:0906.2295 (Amer. Math. Monthly 116, 2009) | lcm(C(n,0), …, C(n,n)) = L(n+1)/(n+1); důkaz přes Kummerovu větu | speciální případ c = 1 (A3, A2) a m = 2 (A1); o součinech řádků ani multinomických koeficientech nic |
| S. Hong, arXiv:0907.3401 | Nairova a Farhiho identita jsou ekvivalentní | jen jeden řádek |
| V. J. W. Guo, arXiv:0907.2870 (Integers 10, 2010) | Věta 2: q-analogie Farhiho identity pro jeden řádek q-binomických koeficientů | jen jeden řádek |
| B. Farhi, arXiv:1002.1383 (celý text) | „lcm-binomická čísla“ [n k] = lcm(n, …, n−k+1)/lcm(1, …, k) a jejich vlastnosti (Prop. 1, Thm 2, Prop. 5) | jiný objekt; o lcm součinů nic |
| S. A. Bousla, B. Farhi, arXiv:1907.06700 (C. R. Acad. Sci. Paris) | Věta 2.1: lcm u-binomických koeficientů jednoho řádku = lcm(a_1..a_{n+1})/a_{n+1} pro posloupnosti se silnou dělitelností; Cor. 2.3, 2.4 | potvrzuje tvrzení dodatků A1/A3, že Farhiho identitu pro tyto posloupnosti dokázali Bousla a Farhi. Součiny řádků ani multinomické koeficienty tam nejsou |
| F. Huber, arXiv:2609.23024 (abstrakt a úvod) | minimum lcm n prvků z jednoho řádku | nesouvisí |
| S. Voloshyn, arXiv:2612.32680 (abstrakt) | celočíselnost „binomid“ koeficientů z hodnot polynomu | nesouvisí |
| MSE 1461189, 3913447, 3689109, 3694406 (texty otázek přes Stack Exchange API) | lcm prvních k prvků řádku: lcm(C(n,0..k)) = lcm(n−k+1..n+1)/(n+1); vzor v A002944; nerovnosti s lcm | nesouvisí se součiny řádků, multinomickými koeficienty ani rovinnými rozklady |

## Hledání bez zásahu
- OEIS podle členů: A3 c = 2 (`1,2,6,36,120,600,6300,29400,70560,635040`, i část), A3 c = 3 (`6,72,360,7200,63000,…`): 0 zásahů. Slovní dotazy „lcm binomial product“ a „least common multiple product binomial coefficients“ našly jen A056606, A263673, A347563, A092592, A003418 a podobné; žádná nepopisuje lcm součinů řádků.
- arXiv API (`results/novelty/A_arxiv_revision.txt`): `abs:"least common multiple" AND abs:"binomial coefficients"` (2 zásahy, viz tabulka), `abs:"least common multiple" AND abs:"Pascal"` (1, Huber), `abs:"least common multiple" AND abs:multinomial` (0), `abs:lcm AND abs:multinomial` (2, nesouvisí: 1109.2812, 2305.11288), `abs:"least common multiple" AND abs:"binomial coefficients" AND abs:product` (2, tytéž jako výše). Tři dotazy vrátily HTTP 429 a nebyly zopakovány.
- Stack Exchange API, MathOverflow a Math.SE (`results/novelty/A_stackexchange.txt`): dotazy „lcm binomial“, „lcm Pascal“, „least common multiple binomial“, „Farhi identity“, „lcm Narayana“, „lcm plane partitions“, „lcm multinomial“. Relevantní otázky jsou v tabulce, ostatní nesouvisí.
- Web (4 dotazy, obecný vyhledávač): jen Farhi, Hong, Guo, Bousla–Farhi a OEIS A352657 (superfaktoriálový tvar MacMahonova vzorce, bez lcm).

## Nedostupné
- Google Scholar: HTTP 403 pro automatický přístup.
- MathOverflow přes webový vyhledávač: doména je blokovaná; náhradou bylo Stack Exchange API (viz výše).

## Závěr
V otevřených zdrojích není ani jedno ze tří tvrzení (A1: lcm multinomických koeficientů s ≤ m částmi; A2: lcm počtů rovinných
rozkladů v krabici a × (n−a) × c; A3: lcm součinu c po sobě jdoucích řádků). To **neznamená**, že jsou nová: jde o přirozená
zobecnění Farhiho identity s krátkým důkazem po prvočíslech, která mohou být v literatuře, kterou tato hledání nepokryla
(časopisy bez arXiv verze, Integers, Fibonacci Quarterly, JIS).
