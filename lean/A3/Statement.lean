import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.GCDMonoid.Nat
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Basic

/-!
# A3: statement (fixed; do not change without a reason recorded in `REPORT.md`)

Source: `candidates/A3-lcm-consecutive-rows.md`, section „Znění“:

> L(x) = lcm(1, …, x). **Tvrzení.** Pro všechna c ≥ 1 a n ≥ max(0, 2c−5):
> lcm_{0≤k≤n} ∏_{t=0}^{c−1} C(n+t, k) = ∏_{t=1}^{c} L(n+t)/(n+t).
>
> **Mez je ostrá:** pro c = 2^r + 2 a n = 2c−6 = 2^{r+1}−2 identita selhává.

Translation choices (each is literal):
* `L x = lcm(1, …, x)` is `(Finset.Icc 1 x).lcm id` (so `L 0 = 1`); this is Mathlib's `Nat.lcmUpto`.
* `lcm_{0≤k≤n}` is `Finset.lcm` over `Finset.range (n + 1)`; `∏_{t=0}^{c−1}` is over `Finset.range c`.
* The right side is a product of the fractions `L(n+t)/(n+t)`, `t = 1..c`, taken in `ℚ`, so no
  natural-number division is hidden in the statement.
* `n ≥ max(0, 2c−5)` is stated over `ℤ` exactly as written; `c, n` range over `ℕ` (the candidate's
  `c ≥ 1`, `n ≥ 0` integers).
-/

namespace A3

/-- `L x = lcm(1, …, x)`, with `L 0 = 1`. -/
def L (x : ℕ) : ℕ := (Finset.Icc 1 x).lcm id

/-- Left side: `lcm_{0 ≤ k ≤ n} ∏_{t=0}^{c-1} C(n+t, k)`. -/
def lhs (n c : ℕ) : ℕ := (Finset.range (n + 1)).lcm fun k => ∏ t ∈ Finset.range c, (n + t).choose k

/-- Right side, as a rational number: `∏_{t=1}^{c} L(n+t)/(n+t)`. -/
def rhs (n c : ℕ) : ℚ := ∏ t ∈ Finset.Icc 1 c, (L (n + t) : ℚ) / ((n + t : ℕ) : ℚ)

/-- **A3.** For all `c ≥ 1` and `n ≥ max(0, 2c−5)` the identity holds. -/
def Statement : Prop :=
  ∀ c n : ℕ, 1 ≤ c → max 0 (2 * (c : ℤ) - 5) ≤ (n : ℤ) → (lhs n c : ℚ) = rhs n c

/-- **Sharpness.** For `c = 2^r + 2` and `n = 2c − 6` the identity fails. -/
def SharpStatement : Prop :=
  ∀ r : ℕ, (lhs (2 * (2 ^ r + 2) - 6) (2 ^ r + 2) : ℚ) ≠ rhs (2 * (2 ^ r + 2) - 6) (2 ^ r + 2)

end A3
