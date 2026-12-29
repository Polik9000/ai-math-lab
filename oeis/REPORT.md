# REPORT – rozšíření posloupností OEIS s `keyword:more`

<!-- TABULKA -->
### Vybraných 15 kandidátů: 9 s novými ověřenými členy

| A-číslo | Název | Členů dřív → teď | Nové členy | Ověření (metoda 1 × metoda 2) | Je b-file potřeba? | Cesta |
|---|---|---|---|---|---|---|
| [A278554](https://oeis.org/A278554) | Number of distinct blocks of length n (a.k.a. subword complexity) of the characteristic sequ… | 11 → 95 | a(11)-a(94) | inkluze-exkluze × DP; data do 10^10 | ano | `results/A278554/` |
| [A179389](https://oeis.org/A179389) | The number of sorted length n integer sequences with mean zero and sample standard deviation… | 10 → 22 | a(12)-a(23) | batohové DP × Newtonova rekurence | ne, vše je v DATA | `results/A179389/` |
| [A045610](https://oeis.org/A045610) | Number of different energy states of n positive and n negative charges on a string. | 15 → 18 | a(15)-a(17) | DFS + řazení (C) × autokorelace + heš (Rust) | ne, vše je v DATA | `results/A045610/` |
| [A235454](https://oeis.org/A235454) | Number of non-equivalent (mod D_4) ways to arrange 3 points on an n X n square grid so that … | 13 → 44 | a(15)-a(45) | Burnside × výčet trojic | ano | `results/A235454/` |
| [A235455](https://oeis.org/A235455) | Number of non-equivalent (mod D_4) ways to arrange 4 points on an n X n square grid so that … | 13 → 27 | a(15)-a(28) | Burnside + přímky × výčet čtveřic | ne, vše je v DATA | `results/A235455/` |
| [A256120](https://oeis.org/A256120) | Number of tautologies in propositional calculus of length n. | 15 → 28 | a(16)-a(28) | DP přes tabulky × intervalové DP | ne, vše je v DATA | `results/A256120/` |
| [A277275](https://oeis.org/A277275) | Number of contradictions in propositional calculus of length n. | 11 → 28 | a(12)-a(28) | DP přes tabulky × intervalové DP | ne, vše je v DATA | `results/A277275/` |
| [A325697](https://oeis.org/A325697) | Number of rooted trees with n vertices with no proper terminal subtree appearing at only one… | 15 → 25 | a(16)-a(25) | rozklad na typy × všechny stromy | ne, vše je v DATA | `results/A325697/` |
| [A326949](https://oeis.org/A326949) | Number of unlabeled T_0 sets of subsets of {1..n}. | 6 → 9 | a(6)-a(8) | plethysmus × Möbiova inverze | ne, vše je v DATA | `results/A326949/` |

### Vedlejší výsledky stejných programů (1)

| A-číslo | Název | Členů dřív → teď | Nové členy | Ověření (metoda 1 × metoda 2) | Je b-file potřeba? | Cesta |
|---|---|---|---|---|---|---|
| [A277276](https://oeis.org/A277276) | Number of tautologies and contradictions in propositional calculus of length n. | 11 → 28 | a(12)-a(28) | DP přes tabulky × intervalové DP | ne, vše je v DATA | `results/A277276/` |
<!-- /TABULKA -->
