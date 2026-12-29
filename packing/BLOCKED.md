# BLOCKED (pakování)
- Příkaz `/overnight` není v této relaci nainstalovaný; zadání běželo jako běžný úkol.
- „Equal copies“ kategorie Erich už nepřijímá (viz `NEXT.md`). Rozhodnuto: neřešit je.
- Web neuvádí souřadnice rekordů s různě velkými kusy, jen obrázky a 3–5 desetinných míst. Vyřešeno: konfigurace jsou
  rekonstruované z obrázků (`scripts/img2seed.py`, `records/reconstructed/`) a doladěné. Checker přijal všech 240 (n = 3–50)
  a navíc 249 publikovaných certifikátů z Packing Areny (`records/checker_selftest.txt`).
- U 57 z 240 rekonstrukcí vychází hodnota jinak než číslo na webu, většinou o 1e-6 až 3e-5 níž (hlavně záznamy J. Viquerata z 6–10/2026).
  Možné vysvětlení je tolerance překryvu v jeho programu, ověřené to není. Rekord se proto počítá jen nad hodnotou z webu.
