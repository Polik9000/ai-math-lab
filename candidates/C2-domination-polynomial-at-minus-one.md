# C2: domination polynomial v bodě −1 na chordálních grafech

**Stav: ZAMÍTNUTO – známé (přímý důsledek publikované věty o homotopickém typu dominance complexu).**
Nepočítá se do metriky.

## Znění
Pro graf G nechť D(G,x) = Σ_{S dominující} x^{|S|}. Pak pro každý chordální graf G (speciálně pro každý les)
  D(G,−1) = (−1)^{α(G)},
kde α(G) je nezávislostní číslo.

## Objev a ověření
- `scripts/c_polys.c` počítá polynomy (podle velikosti množiny) pro 9 rodin: IND, MIS, DOM, MDOM, TDOM,
  MTDOM, PERF, EFF, CDOM. `scripts/c_poly_search.py` hledá malé množiny hodnot v bodech −1, −2, 2, 3,
  konstantní zbytky F(1) mod m a vztahy mezi F(−1).
- Na stromech n = 3..16 (32 506 stromů): IND(−1) ∈ {−1,0,1}, DOM(−1) ∈ {±1}, TDOM(−1) ∈ {0,1}, CDOM(−1) = 0
  (`results/c_poly_search_trees.txt`). Na všech souvislých grafech n ≤ 8 žádná taková struktura
  (`results/c_poly_search_graphs.txt`).
- Hypotéza DOM(T,−1) = (−1)^{α(T)}: platí na všech 2 286 stromech n = 3..13 (testováno proti (−1)^n, (−1)^ν,
  (−1)^γ, (−1)^{γ_t}, (−1)^{#listů}: to vše selhává).
- Na souvislých grafech n ≤ 8 (12 111 grafů) platí na všech 1 966 chordálních a všech 261 blokových grafech.
  Selhává na unicyklických (13×), kaktusech (22×), bipartitních (95×), nejmenší protipříklad C4 (`C]`, D = 3, α = 2).

## Důkaz (krátký, AI, neověřený)
Nechť v je simpliciální vrchol (N[v] je klika K). Dominující S musí protnout K.
1. Je-li S ∩ (K∖{v}) ≠ ∅, pak přidání či odebrání v zachová dominanci (v dominuje jen K a celé K je
   dominováno libovolným vrcholem z S ∩ K). Tyto množiny se párují se znaménkem −1 a dají součet 0.
2. Zbývá S ∩ K = {v}; pak S∖{v} je libovolná dominující množina grafu G − K.
Tedy D(G,−1) = −D(G − N[v], −1). Chordální graf má simpliciální vrchol, G − N[v] je chordální a
α(G) = 1 + α(G − N[v]). Indukcí (D(∅,−1) = 1) dostaneme D(G,−1) = (−1)^{α(G)}.

## Novost: známé
- T. Matsushita, S. Wakatsuki, „Dominance complexes, neighborhood complexes and combinatorial Alexander
  duals“, arXiv:2312.02639 (otevřeno, verze HTML). Věta 4.5 (připsaná D. Taylan, Order 33(3), 2016;
  Taylanův článek sám otevřen nebyl): dominance complex chordálního grafu G je homotopicky ekvivalentní
  S^{τ(G)−1}, kde τ je velikost nejmenšího vrcholového pokrytí. Stěny dominance complexu jsou doplňky
  dominujících množin, takže redukovaná Eulerova charakteristika dává D(G,−1) = (−1)^{n−1+τ−1} = (−1)^{α(G)}.
- M. Marietti, D. Testa, arXiv:math/0703351 (otevřeno přes ar5iv): dominance complex lesa kolabuje na hranici
  kros-polytopu dimenze rovné párovacímu číslu. Podle souhrnu (doslovné znění neověřeno) Důsledek 8.4
  udává přímo Σ_{S dom.} (−1)^{|S|} = (−1)^{β_1(F)+|V|} pro les F.
- Lemma 5.11 v arXiv:2312.02639: pro vrchol stupně ≤ 1 je D(G) ≃ Σ D(G − N[v]), tj. stejná rekurze jako v kroku 2.

## Související známé výsledky (proto zahozeny i ostatní nálezy z téhož běhu)
- TDOM(F,−1) ∈ {0,1} pro každý les: J. Hu, E. Shan, S. Wang, C. Wang, B. Wei, „Total domination polynomials
  of graphs“, arXiv:1607.00400, Věta 7 (otevřeno, verze HTML).
- IND(T,−1) ∈ {−1,0,1} pro stromy: známé (citováno v práci Alikhani–Reyhani; tu se otevřít nepodařilo, HTTP 503).
- CDOM(T,−1) = 0 pro stromy: triviální (souvislé dominující množiny stromu = vnitřní vrcholy + libovolná
  podmnožina listů).
