import A3.Kummer

/-!
# A3, Lemma 2 (Farhi, per prime)

With `e = ⌊log_p(N+1)⌋`: `max_k v_p C(N, k) = e − v_p(N+1)`.
`farhi_le` is the upper bound for every `k ≤ N`, `farhi_attained` shows `k = p^e − 1` attains it.
-/

namespace A3

/-- The per-row bound `e − v_p(N+1)` with `e = ⌊log_p(N+1)⌋` (`= v_p(L(N+1)/(N+1))`). -/
def rowBound (p N : ℕ) : ℕ := Nat.log p (N + 1) - (N + 1).factorization p

lemma log_lt_log_succ_add_one (p N : ℕ) : Nat.log p N < Nat.log p (N + 1) + 1 := by
  have := Nat.log_mono_right (b := p) (Nat.le_add_right N 1)
  omega

/-- **Lemma 2, upper bound.** `v_p C(N, k) ≤ ⌊log_p(N+1)⌋ − v_p(N+1)` for every `k ≤ N`. -/
theorem farhi_le {p N k : ℕ} (hp : p.Prime) (hk : k ≤ N) :
    (N.choose k).factorization p ≤ rowBound p N := by
  rw [kummer hp hk (log_lt_log_succ_add_one p N), rowBound, ← card_not_dvd hp (Nat.add_one_ne_zero N)]
  apply Finset.card_le_card
  intro j hj
  simp only [Finset.mem_filter, Finset.mem_Ico] at hj ⊢
  refine ⟨hj.1, fun hdvd => ?_⟩
  have hq : 0 < p ^ j := pow_pos hp.pos j
  have h1 := (mod_eq_pred_iff hq).mpr hdvd
  have h2 := Nat.mod_lt k hq
  omega

/-- **Lemma 2, attained.** `k = p^e − 1` reaches the bound. -/
theorem farhi_attained {p N : ℕ} (hp : p.Prime) :
    (N.choose (p ^ Nat.log p (N + 1) - 1)).factorization p = rowBound p N := by
  have hpe := Nat.pow_log_le_self p (Nat.add_one_ne_zero N)
  have hk : p ^ Nat.log p (N + 1) - 1 ≤ N := by omega
  apply le_antisymm (farhi_le hp hk)
  rw [kummer hp hk (log_lt_log_succ_add_one p N), rowBound, ← card_not_dvd hp (Nat.add_one_ne_zero N)]
  apply Finset.card_le_card
  intro j hj
  simp only [Finset.mem_filter, Finset.mem_Ico] at hj ⊢
  refine ⟨hj.1, ?_⟩
  have hq : 0 < p ^ j := pow_pos hp.pos j
  have hdiv : p ^ j ∣ (p ^ Nat.log p (N + 1) - 1) + 1 := by
    rw [Nat.sub_add_cancel (Nat.one_le_pow _ _ hp.pos)]
    exact pow_dvd_pow p (by omega)
  have h1 := (mod_eq_pred_iff hq).mpr hdiv
  have h2 : N % p ^ j ≠ p ^ j - 1 := fun h => hj.2 ((mod_eq_pred_iff hq).mp h)
  have h3 := Nat.mod_lt N hq
  omega

end A3

#print axioms A3.farhi_le
#print axioms A3.farhi_attained
