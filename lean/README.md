# Lean

`D1Gaps.lean` – formalizace D1(a) (`D1.D1a`) a těžkého směru D1(b) (`D1.D1b_exceptional`, `D1.D1b_exceptional_converse`).
Kontrola: Lean `v4.38.0-rc2`, Mathlib commit `d3bea86ece979a8fe0aa59f535a44c34b8ddef21` (s `lake exe cache get`), v adresáři Mathlibu:

```bash
lake env lean /cesta/k/ai-math-lab/lean/D1Gaps.lean
```

Výstup (`results/d1_lean_check.txt`) má jen řádky `#print axioms` se standardními axiomy `propext, Classical.choice, Quot.sound`, žádný `sorryAx`.
Co formalizace pokrývá a co ne: viz `candidates/D1-gaps-as-sums-of-two-gaps.md`, sekce Lean.

## A3 (`lean/A3/`, 3. běh)

Formalizace kandidáta A3 (`candidates/A3-lcm-consecutive-rows.md`): hlavní věta `A3.statement : A3.Statement`, ostrost
pro všechna r `A3.sharp : A3.SharpStatement` a přesný deficit `A3.sharp_deficit`. Bez `sorry`, bez vlastních axiomů,
bez `native_decide`.

| Soubor | Obsah |
|---|---|
| `Statement.lean` | definice `L`, `lhs`, `rhs` a výroky `Statement`, `SharpStatement` (doslovné znění; neměnit bez záznamu v `REPORT.md`) |
| `StatementCheck.lean` | kontrola definic přes `decide`: členy pro c = 2, selhání c = 3, n = 0 |
| `Kummer.lean` | Lemma 1 (Kummer ve tvaru „N mod p^j < k mod p^j“) z `Nat.factorization_choose`, počítání úrovní |
| `Farhi.lean` | Lemma 2 (Farhi po prvočíslech): horní mez a její dosažení |
| `KStar.lean` | konstrukce k*, nerovnosti z oddílu „Dosažení“ |
| `Valuation.lean` | v_p obou stran: lcm → maximum, L(x) → ⌊log_p x⌋, pravá strana je celé číslo |
| `Main.lean` | hlavní věta |
| `Sharp.lean` | ostrost pro všechna r a přesný deficit v₂ |
| `SharpInstances.lean` | r = 0..7 přímým výpočtem (`decide +kernel`, ~20 s) a jako důsledek `sharp` |
| `Todo.lean` | prázdný (nic nezbývá) |
| `Axioms.lean` | `#print axioms` pro všech 47 lemmat a vět |

Kontrola (moduly se kompilují v pořadí závislostí do `lean/.build/`, který je v `.gitignore`):

```bash
lean/A3/check.sh /cesta/k/mathlib4
```

Očekávaný výstup: jen řádky `'A3.…' depends on axioms: [propext, Classical.choice, Quot.sound]` (u `kstar_le` jen
`[propext]`), žádná chyba ani varování. Uložený výstup: `results/a3_lean_axioms.txt`.
