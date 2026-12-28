import A3.Statement
import A3.Farhi
import Mathlib.NumberTheory.Chebyshev
import Mathlib.Algebra.GCDMonoid.FinsetLemmas

/-!
# A3: valuations of both sides

* `lhs_factorization`: `v_p(lhs) = max_{k ≤ n} Σ_{t<c} v_p C(n+t, k)` (valuation of an lcm is the maximum).
* `rhs_eq`: the rational right side equals the natural number `rhsNat n c = ∏_{t=1}^{c} L(n+t)/(n+t)`
  (the divisions are exact because `n+t ∣ L(n+t)`).
* `rhsNat_factorization`: `v_p(rhsNat) = Σ_{t<c} (⌊log_p(n+t+1)⌋ − v_p(n+t+1))`, using
  `v_p(L(x)) = ⌊log_p x⌋` (Mathlib's `Nat.factorization_lcmUpto`).
-/

namespace A3

lemma factorization_L {p : ℕ} (hp : p.Prime) (x : ℕ) : (L x).factorization p = Nat.log p x :=
  Nat.factorization_lcmUpto x hp

lemma L_pos (x : ℕ) : 0 < L x := Nat.lcmUpto_pos x

lemma dvd_L {x : ℕ} (hx : 1 ≤ x) : x ∣ L x :=
  Finset.dvd_lcm (s := Finset.Icc 1 x) (f := id) (Finset.mem_Icc.mpr ⟨hx, le_rfl⟩)

/-- The right side as a natural number. -/
def rhsNat (n c : ℕ) : ℕ := ∏ t ∈ Finset.Icc 1 c, L (n + t) / (n + t)

lemma rhs_eq (n c : ℕ) : rhs n c = (rhsNat n c : ℚ) := by
  unfold rhs rhsNat
  rw [Nat.cast_prod]
  refine Finset.prod_congr rfl fun t ht => ?_
  have ht1 : 1 ≤ t := (Finset.mem_Icc.mp ht).1
  rw [Nat.cast_div (dvd_L (by omega)) (Nat.cast_ne_zero.mpr (by omega))]

lemma rhsNat_ne_zero (n c : ℕ) : rhsNat n c ≠ 0 := by
  unfold rhsNat
  refine Finset.prod_ne_zero_iff.mpr fun t ht => ?_
  have ht1 : 1 ≤ t := (Finset.mem_Icc.mp ht).1
  exact (Nat.div_pos (Nat.le_of_dvd (L_pos _) (dvd_L (by omega))) (by omega)).ne'

lemma prod_ne_zero {n c k : ℕ} (hk : k ∈ Finset.range (n + 1)) :
    ∏ t ∈ Finset.range c, (n + t).choose k ≠ 0 := by
  have hk' : k ≤ n := Nat.lt_succ_iff.mp (Finset.mem_range.mp hk)
  exact Finset.prod_ne_zero_iff.mpr fun t _ => (Nat.choose_pos (by omega)).ne'

lemma lhs_ne_zero (n c : ℕ) : lhs n c ≠ 0 := by
  intro h
  unfold lhs at h
  rw [Finset.lcm_eq_zero_iff] at h
  obtain ⟨k, hk, hk0⟩ := h
  exact prod_ne_zero hk hk0

lemma lhs_factorization (n c p : ℕ) :
    (lhs n c).factorization p
      = (Finset.range (n + 1)).sup fun k => ∑ t ∈ Finset.range c, ((n + t).choose k).factorization p := by
  unfold lhs
  rw [Finset.factorization_lcm (fun k hk => prod_ne_zero hk)]
  refine Finset.sup_congr rfl fun k hk => ?_
  have hk' : k ≤ n := Nat.lt_succ_iff.mp (Finset.mem_range.mp hk)
  rw [Nat.factorization_prod (fun t _ => (Nat.choose_pos (by omega)).ne'), Finsupp.finsetSum_apply]

lemma sum_Icc_eq_sum_range (f : ℕ → ℕ) (c : ℕ) :
    ∑ t ∈ Finset.Icc 1 c, f t = ∑ t ∈ Finset.range c, f (t + 1) := by
  induction c with
  | zero => simp
  | succ c ih => rw [Finset.sum_Icc_succ_top (by omega), ih, Finset.sum_range_succ]

lemma rhsNat_factorization {p : ℕ} (hp : p.Prime) (n c : ℕ) :
    (rhsNat n c).factorization p = ∑ t ∈ Finset.range c, rowBound p (n + t) := by
  unfold rhsNat
  rw [Nat.factorization_prod (fun t ht => ?_), Finsupp.finsetSum_apply, sum_Icc_eq_sum_range]
  · refine Finset.sum_congr rfl fun t _ => ?_
    rw [Nat.factorization_div (dvd_L (by omega)), Finsupp.tsub_apply, factorization_L hp, rowBound]
    rfl
  · have ht1 : 1 ≤ t := (Finset.mem_Icc.mp ht).1
    exact (Nat.div_pos (Nat.le_of_dvd (L_pos _) (dvd_L (by omega))) (by omega)).ne'

end A3

#print axioms A3.rhs_eq
#print axioms A3.lhs_factorization
#print axioms A3.rhsNat_factorization
