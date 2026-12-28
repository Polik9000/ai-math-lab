# C1: počet minimálních dominujících množin ≤ počet totálně dominujících množin

**Stav: ZAMÍTNUTO – kontrola rozsahu našla protipříklady (stromy s 15 a 17 vrcholy).**
Nepočítá se do metriky. Soubor zůstává jako záznam, aby se stejná domněnka znovu nezkoumala.

## Znění (vyvrácené)
Pro souvislý graf G s n ≥ 3 vrcholy nechť mindom(G) je počet minimálních (vzhledem k inkluzi)
dominujících množin a tdom(G) počet totálně dominujících množin (každý vrchol má souseda v S).
Domněnka zněla: mindom(G) ≤ tdom(G), s rovností právě když G = H∘K1 (korona: ke každému vrcholu
souvislého grafu H s |H| ≥ 2 přivěšen jeden list).

## Objev
`scripts/c_trees.py` a `scripts/c_search.py` (všechny dvojice invariantů X ≤ Y na stromech n ≤ 14,
5 447 stromů): nerovnost mindom ≤ tdom platila všude a rovnost nastala přesně na koronách
(počet rovností pro sudé n = počet stromů na n/2 vrcholech). Pro koronu je mindom = tdom = 2^{n/2}.

## Ověření (C program `scripts/c_domcount.c`, výčet všech 2^n podmnožin)
| Třída | Počet | mindom > tdom | rovnost | rovnost mimo korony |
|---|---|---|---|---|
| souvislé grafy n = 4..8 (geng) | 12 109 | 0 | 9 (všechny korony) | 0 |
| souvislé grafy n = 9 | 261 080 | 0 | 0 | 0 |
| souvislé grafy n = 10 | 11 716 571 | 0 | 21 (všechny korony) | 0 |
| stromy n = 11..14 | 5 246 | 0 | 17 (korony) | 0 |
| **stromy n = 15** | 7 741 | **2** | 0 | 0 |
| stromy n = 16 | 19 320 | 0 | 23 (korony) | 0 |
| **stromy n = 17** | 48 629 | **5** | 0 | 0 |

Kontroly programu: pro n = 3..9 souhlasí součty s Pythonovou implementací (`scripts/c_graphs.py`),
např. n = 8: Σ mindom = 153 938, Σ tdom = 1 463 798. Výsledky: `results/c1_n10_part0..3.txt`,
`results/c1_trees_11_16.txt`, `results/c1_trees_17_part0..2.txt`.

## Protipříklady
Všech 7 je v `results/c1_counterexamples.txt`. Nejmenší (n = 15, graph6):
- `NhOI?D??K??@?@?A??G`: mindom = 173, tdom = 168. Dva „rozbočovače“ se 4 a 2 visícími cestami
  délky 2 (vrchol–vrchol stupně 2–list), spojené přes jeden vrchol.
- `NhOI?E??G?_C?@?G??G`: mindom = 177, tdom = 160. Dva rozbočovače, každý se 3 visícími cestami délky 2.

Visící cesty délky 2 vynucují střední vrchol do každé totálně dominující množiny, takže tdom roste
pomalu, kdežto minimálních dominujících množin je hodně. To odpovídá známému faktu, že maximum
mindom na stromech roste rychleji než 2^{n/2} (asymptotika jen orientačně, zdroj zde nebyl otevřen).

## Závěr
Domněnka neplatí. Rovnost „jen pro korony“ platí na všech prověřených grafech, ale bez nerovnosti
nemá smysl. Možné zúžení (např. minimální stupeň ≥ 2) nebylo zkoumáno.
