# ai-math-lab

AI-assisted hledání a ověřování matematických domněnek: z vypočtených dat se hledají
vztahy, které platí na všem spočítaném, a ty nejlepší se zkouší dokázat.

> **Upozornění:** Nic v tomto repozitáři není ověřený důkaz, dokud to nepotvrdí Lean
> nebo člověk. „Dokázáno“ zde znamená „AI sepsala důkaz s kroky“. „Novost: nenalezeno“
> znamená jen to, že uvedené hledání nic nenašlo, ne že je výsledek nový.

## Struktura

- `REPORT.md` – souhrnná tabulka kandidátů (rozsah ověření, novost, stav důkazu)
- `candidates/` – jeden soubor na kandidáta: přesné znění, ověření, důkaz
- `scripts/` – skripty, které data spočítaly a znění ověřují
- `results/` – výstupy skriptů
- `STATUS.md` – průběh a metrika, `NEXT.md` – výběr oblastí a další kroky, `BLOCKED.md` – co nešlo rozhodnout nebo ověřit
