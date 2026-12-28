# Pravidla pro práci v tomto repozitáři

**Cíl:** Najít netriviální domněnky z dat a ty nejlepší zkusit dokázat. Nic neplatí,
dokud to neprojde kontrolami níže.

## Postup
1. Vyber oblasti, kde se rychle spočítá hodně dat o jednoduše zadaných objektech. Výběr a zdůvodnění zapiš do `NEXT.md`.
2. Spočítej data, skripty ulož do `scripts/`. Hledej vztahy, které platí na všem spočítaném.
3. Každý nález zapiš do `candidates/<id>.md`: přesné znění, na čem se ověřil, jak velký rozsah.

## Kontroly (každý kandidát musí projít všemi)
- **Rozsah:** ověř na hodně větším rozsahu, než na kterém byl objeven. Zapiš, kolik případů.
- **Triviálnost:** plyne-li z definice nebo z jedné řádky algebry, zahoď ho.
- **Novost:** prohledej OEIS, arXiv a Formal Conjectures. Není-li web dostupný, zapiš to do `BLOCKED.md` a označ „novost neověřena“. Nikdy netvrď, že je kandidát nový; piš jen, co bylo prohledáno a co se (ne)našlo.
- **Důkaz:** max. 5 pokusů. Co se dokáže, zapiš s kroky. Lean jen pokud je výsledek krátký, jinak TODO.

## Pravidla
- Nic nepublikuj a nikomu nepiš.
- Neinventuj citace. Cituj jen to, co bylo v dané práci skutečně otevřeno nebo nalezeno, s odkazem.
- Blokovaná rozhodnutí patří do `BLOCKED.md`, neptej se.
- Nic není ověřený důkaz, dokud to nepotvrdí Lean nebo člověk.

## Metrika a konec
- Metrika: počet kandidátů, kteří prošli všemi kontrolami (rozsah, netriviální, novost ověřena nebo označena).
- Konec: 15 kandidátů, nebo stagnace (3 oblasti bez nového kandidáta).

## Výstup
`candidates/`, `STATUS.md` a `REPORT.md` s tabulkou: kandidát, rozsah ověření, novost, stav důkazu.
Commit a push po každé oblasti.
