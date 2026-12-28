# BLOCKED

- (info, ne blok) OEIS vrací 403 pro Python urllib s výchozím User-Agentem; s generickým `curl/8.5.0` funguje (`scripts/oeis_lookup.py`).
- (info) arXiv API občas vrací 429 při rychlých dotazech; `scripts/arxiv_lookup.py` čeká 3 s mezi dotazy.
- (info, 2. běh) Lean 4 + Mathlib **jde** nainstalovat: elan ve scratchpadu, `git clone --depth 1` mathlib4 (commit d3bea86e,
  toolchain v4.38.0-rc2) a `lake exe cache get` (9 228 souborů, ~1 min). Formalizace D1 prošla. Scratchpad je dočasný,
  při novém kontejneru se musí instalace zopakovat (postup v `lean/README.md`).
- (2. běh) Nedostupné plné texty: Komeda, Semigroup Forum 57 (1998) – paywall Springer; Buchweitz, disertace Hannover 1976;
  Rosales–García-Sánchez 2009 (kniha). Rocha, diplomová práce UFC 2015: stažení přerušeno proxy (`repositorio.ufc.br`).
