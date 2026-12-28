# BLOCKED

- (info, ne blok) OEIS vrací 403 pro Python urllib s výchozím User-Agentem; s generickým `curl/8.5.0` funguje (`scripts/oeis_lookup.py`).
- (info) arXiv API občas vrací 429 při rychlých dotazech; `scripts/arxiv_lookup.py` čeká 3 s mezi dotazy.
- (info, 2. běh) Lean 4 + Mathlib **jde** nainstalovat: elan ve scratchpadu, `git clone --depth 1` mathlib4 (commit d3bea86e,
  toolchain v4.38.0-rc2) a `lake exe cache get` (9 228 souborů, ~1 min). Formalizace D1 prošla. Scratchpad je dočasný,
  při novém kontejneru se musí instalace zopakovat (postup v `lean/README.md`).
- (2. běh) Nedostupné plné texty: Komeda, Semigroup Forum 57 (1998) – paywall Springer; Buchweitz, disertace Hannover 1976;
  Rosales–García-Sánchez 2009 (kniha). Rocha, diplomová práce UFC 2015: stažení přerušeno proxy (`repositorio.ufc.br`).
- (3. běh) Lean 4 + Mathlib šel znovu použít (stejný toolchain a cache), nic neblokovalo. A3 je formalizováno (`lean/A3/`),
  bez zablokovaných lemmat.
- (2. běh) Lean pro A1, A2, A3, B2 nezkoušen. Mathlib běží (viz D1), takže nejde o technickou blokádu, ale o rozhodnutí
  kvůli rozsahu. A1 a A3 potřebují v_p lcm přes Finset, Kummera/Legendre (`padicValNat_choose`, `Nat.factorization_lcm`)
  a explicitní konstrukci maximalizátoru: odhadem stovky řádků. A2 potřebuje MacMahonův vzorec, který v Mathlibu není.
  B2 potřebuje teorii faktorů konečného slova a bijekce z kroku 1. Prioritou bylo dát verdikt všem pěti kandidátům.
- (2. běh) Nedostupné plné texty k B2: Mignosi–Restivo–Sciortino, TCS 273 (2002), a Carpi–de Luca, TCS 259 (2001):
  ScienceDirect i CORE vrací HTTP 403. Béal–Mignosi–Restivo 1996: HAL záznam bez souboru. Google Scholar: HTTP 403.
