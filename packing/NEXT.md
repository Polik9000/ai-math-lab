# Pakování: výběr kategorií

Zdroj: všech 124 stránek z https://erich-friedman.github.io/packing/ staženo 2026-12-29, tabulky v `records/*.csv`
(`scripts/parse_epc.py`; u buněk společných pro víc n je v CSV text `??PARSE` nebo mezera v n, to **není** chybějící řešení na webu).

## Důležité zjištění
- Erich Friedman část „Packing Equal Copies“ (kruhy/čtverce/trojúhelníky… v …) **už neaktualizuje** a posílá zájemce na
  Packing Arenu. Rekord proti jeho tabulce by tam mohl být dávno překonaný a stejně by ho nepřijal.
- Ostatní části (maximální součet stran, 3D, pokrývání…) aktualizuje dál. Proto vybírám z nich.
- MinMax Arena ani Packing Arena součty stran *mnohoúhelníků* nevedou (MinMax jen součty poloměrů kruhů), jediná tabulka je tedy Erichova.

## Vybraných 5 kategorií (n jednotlivě různě velkých pravidelných mnohoúhelníků, max. součet stran)
| kategorie | autorů | nejstarší / poslední rekordy | proč |
|---|---|---|---|
| triRsqu (trojúhelníky ve čtverci) | 4 | 6/2026 – 10/2026 | nejméně autorů, od října beze změny |
| triRpen (trojúhelníky v pětiúhelníku) | 5 | 6/2026 – 12/2026 | málo autorů |
| penRsqu (pětiúhelníky ve čtverci) | 5 | 6/2026 – 12/2026 | málo autorů |
| triRcir (trojúhelníky v kruhu) | 6 | 6/2026 – 11/2026 | stránka od 15. 11. beze změny |
| squRcir (čtverce v kruhu) | 8 | **2011** – 11/2026 | 16 rekordů z roku 2011, část jen na 3 desetinná místa |

Hodnoty jsou všude uvedené uříznuté (3 nebo 5 míst), bez souřadnic. Tabulky jsou úplné pro n = 1–50, mezery v nich nejsou.
Všech pět řeší jeden program (`src/polysum.c`) a jeden checker (`scripts/checker.py`).

## Kritérium rekordu
Uříznutá hodnota „10.37249+“ znamená skutečnou hodnotu v intervalu [10.37249, 10.37250). Rekord počítám, jen když
nová hodnota ≥ uvedená hodnota + 1 jednotka posledního místa + 1e-9, tedy je větší než cokoli, co může být na webu.
