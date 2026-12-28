#!/usr/bin/env bash
# Compile the A3 formalization module by module against a Mathlib checkout.
# Usage:  lean/A3/check.sh /path/to/mathlib4
# Tested with Lean v4.38.0-rc2 and Mathlib d3bea86ece979a8fe0aa59f535a44c34b8ddef21 (after `lake exe cache get`).
# Modules to compile can be given after the Mathlib path (default: all, in dependency order).
set -euo pipefail
MATHLIB=$(cd "$1" && pwd); shift
ROOT=$(cd "$(dirname "$0")/.." && pwd)          # the `lean/` directory; module `A3.X` is `lean/A3/X.lean`
OUT=$ROOT/.build; mkdir -p "$OUT/A3"
MODS=${*:-Statement StatementCheck Kummer Farhi KStar Valuation Main Sharp SharpInstances Todo Axioms}
cd "$MATHLIB"
for m in $MODS; do
  echo "== A3.$m"
  lake env sh -c "LEAN_PATH=\$LEAN_PATH:$OUT lean --root=$ROOT -o $OUT/A3/$m.olean $ROOT/A3/$m.lean"
done
