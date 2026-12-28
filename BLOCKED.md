# BLOCKED

- (info, ne blok) OEIS vrací 403 pro Python urllib s výchozím User-Agentem; s generickým `curl/8.5.0` funguje (`scripts/oeis_lookup.py`).
- (info) arXiv API občas vrací 429 při rychlých dotazech; `scripts/arxiv_lookup.py` čeká 3 s mezi dotazy.
