import A3.KStar
import A3.Valuation

/-!
# A3: main theorem

`A3.statement : A3.Statement`. For every prime `p`, `v_p` of both sides agrees:
* `≤`: every row is bounded by Farhi's lemma (`farhi_le`), so each `k` gives at most the right side;
* `≥`: the common maximizer `k*` (`kstar_ge`) reaches the bound in every row `n + t`, `t < c`.
For non-primes both valuations are `0`.  Then `Nat.eq_of_factorization_eq` finishes.
-/

namespace A3

/-- Equality of the natural-number forms, under `2c ≤ n + 5` (that is, `n ≥ 2c − 5`). -/
theorem lhs_eq_rhsNat {n c : ℕ} (hc : 2 * c ≤ n + 5) : lhs n c = rhsNat n c := by
  refine Nat.eq_of_factorization_eq (lhs_ne_zero n c) (rhsNat_ne_zero n c) fun p => ?_
  by_cases hp : p.Prime
  · rw [lhs_factorization, rhsNat_factorization hp]
    apply le_antisymm
    · refine Finset.sup_le fun k hk => Finset.sum_le_sum fun t _ => farhi_le hp ?_
      have := Finset.mem_range.mp hk
      omega
    · have hmem : kstar p n ∈ Finset.range (n + 1) :=
        Finset.mem_range.mpr (Nat.lt_succ_of_le (kstar_le p n))
      refine le_trans (Finset.sum_le_sum fun t ht => kstar_ge hp hc (Finset.mem_range.mp ht)) ?_
      exact Finset.le_sup (f := fun k => ∑ t ∈ Finset.range c, ((n + t).choose k).factorization p) hmem
  · rw [Nat.factorization_eq_zero_of_not_prime _ hp, Nat.factorization_eq_zero_of_not_prime _ hp]

/-- **A3 (main theorem).** For all `c ≥ 1` and `n ≥ max(0, 2c − 5)`:
`lcm_{0≤k≤n} ∏_{t=0}^{c−1} C(n+t, k) = ∏_{t=1}^{c} L(n+t)/(n+t)`. -/
theorem statement : Statement := by
  intro c n _ hn
  have hc : 2 * c ≤ n + 5 := by
    have := (le_max_right (0 : ℤ) (2 * (c : ℤ) - 5)).trans hn
    omega
  rw [rhs_eq, lhs_eq_rhsNat hc]

end A3

#print axioms A3.lhs_eq_rhsNat
#print axioms A3.statement
