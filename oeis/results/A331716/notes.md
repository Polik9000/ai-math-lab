**Metoda 1 (`prog1.py`):** matice jako množina různých neprázdných řádků, Burnside pro permutace sloupců, různost sloupců inverzním plethysmem.
**Metoda 2 (`run2.sh`, `prog2.c`):** `genbg` z balíku nauty (B. McKay) vygeneruje neizomorfní bipartitní grafy (sloupce stupně 3, řádky s různým sousedstvím, nejvýš 2n řádků); filtr nechá jen ty s různými sloupci.
**Rozsah:** metoda 2 do n = 10, za ověřené se berou jen tyto členy. Metoda 1 má v `out1.txt` i n = 11.
