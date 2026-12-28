# Lean

`D1Gaps.lean` – formalizace D1(a) (`D1.D1a`) a těžkého směru D1(b) (`D1.D1b_exceptional`, `D1.D1b_exceptional_converse`).
Kontrola: Lean `v4.38.0-rc2`, Mathlib commit `d3bea86ece979a8fe0aa59f535a44c34b8ddef21` (s `lake exe cache get`), v adresáři Mathlibu:

```bash
lake env lean /cesta/k/ai-math-lab/lean/D1Gaps.lean
```

Výstup (`results/d1_lean_check.txt`) má jen řádky `#print axioms` se standardními axiomy `propext, Classical.choice, Quot.sound`, žádný `sorryAx`.
Co formalizace pokrývá a co ne: viz `candidates/D1-gaps-as-sums-of-two-gaps.md`, sekce Lean.
