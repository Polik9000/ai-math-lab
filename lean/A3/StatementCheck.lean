import A3.Statement

/-!
# Sanity check of the definitions in `A3.Statement` (kernel evaluation with `decide`, no `native_decide`)

The candidate file lists the terms for `c = 2`, `n = 0..9`: 1, 2, 6, 36, 120, 600, 6300, 29400, 70560, 635040,
and the smallest failure below the bound: `c = 3`, `n = 0` (`r = 0` in the sharpness claim): `lhs = 1`, `rhs = 2`.
-/

namespace A3

example : (List.range 10).map (fun n => lhs n 2) = [1, 2, 6, 36, 120, 600, 6300, 29400, 70560, 635040] := by
  decide

example : lhs 0 3 = 1 := by decide
example : rhs 0 3 = 2 := by decide +kernel
example : rhs 5 2 = 600 := by decide +kernel

end A3
