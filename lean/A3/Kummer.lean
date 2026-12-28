import Mathlib.Data.Nat.Choose.Factorization
import Mathlib.Tactic.Ring

/-!
# A3, Lemma 1 (Kummer) in the form used in the candidate

`v_p C(N, k) = #{j ≥ 1 : k mod p^j > N mod p^j}` for `k ≤ N` (`kummer`), derived from Mathlib's
`Nat.factorization_choose` (carries `p^j ≤ k mod p^j + (N-k) mod p^j`).  Also two small facts about
remainders used throughout: `mod_eq_pred_iff` (`k mod q = q-1 ↔ q ∣ k+1`) and the count
`#{1 ≤ j ≤ log_p M : p^j ∤ M} = log_p M − v_p(M)` (`card_not_dvd`).
-/

namespace A3

lemma mod_eq_pred_iff {k q : ℕ} (hq : 0 < q) : k % q = q - 1 ↔ q ∣ k + 1 := by
  have h1 := Nat.div_add_mod k q
  have h2 := Nat.mod_lt k hq
  constructor
  · intro h
    refine ⟨k / q + 1, ?_⟩
    rw [Nat.mul_add, Nat.mul_one]
    generalize q * (k / q) = X at *
    omega
  · intro hd
    by_contra hne
    have h3 : k % q + 1 < q := by omega
    have h4 : k + 1 = (k % q + 1) + q * (k / q) := by
      generalize q * (k / q) = X at *
      omega
    have h5 : (k + 1) % q = k % q + 1 := by
      rw [h4, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h3]
    have h6 : (k + 1) % q = 0 := Nat.mod_eq_zero_of_dvd hd
    omega

/-- A carry at level `q` in `k + (N - k)` happens iff `N mod q < k mod q`. -/
lemma carry_iff {q N k : ℕ} (hq : 0 < q) (hk : k ≤ N) :
    q ≤ k % q + (N - k) % q ↔ N % q < k % q := by
  have h1 := Nat.mod_lt k hq
  have h2 := Nat.mod_lt (N - k) hq
  have h3 : (k % q + (N - k) % q) % q = N % q := by
    rw [← Nat.add_mod, Nat.add_sub_of_le hk]
  by_cases h : k % q + (N - k) % q < q
  · rw [Nat.mod_eq_of_lt h] at h3
    omega
  · push Not at h
    have h4 : (k % q + (N - k) % q) % q = k % q + (N - k) % q - q := by
      rw [Nat.mod_eq_sub_mod h, Nat.mod_eq_of_lt (by omega)]
    omega

/-- **Lemma 1 (Kummer).** For `k ≤ N` and any `B > log_p N`:
`v_p C(N, k) = #{j ∈ [1, B) : N mod p^j < k mod p^j}`. -/
theorem kummer {p N k B : ℕ} (hp : p.Prime) (hk : k ≤ N) (hB : Nat.log p N < B) :
    (N.choose k).factorization p = ((Finset.Ico 1 B).filter fun j => N % p ^ j < k % p ^ j).card := by
  rw [Nat.factorization_choose hp hk hB]
  congr 1
  exact Finset.filter_congr fun j _ => carry_iff (pow_pos hp.pos j) hk

/-- `#{1 ≤ j ≤ log_p M : p^j ∤ M} = log_p M − v_p(M)` for `M ≠ 0`. -/
theorem card_not_dvd {p M : ℕ} (hp : p.Prime) (hM : M ≠ 0) :
    ((Finset.Ico 1 (Nat.log p M + 1)).filter fun j => ¬ p ^ j ∣ M).card
      = Nat.log p M - M.factorization p := by
  have hv : M.factorization p ≤ Nat.log p M :=
    Nat.le_log_of_pow_le hp.one_lt (Nat.le_of_dvd (Nat.pos_of_ne_zero hM) (Nat.ordProj_dvd M p))
  have hsplit := Finset.card_filter_add_card_filter_not (s := Finset.Ico 1 (Nat.log p M + 1))
    (p := fun j => p ^ j ∣ M)
  have hdvd : ((Finset.Ico 1 (Nat.log p M + 1)).filter fun j => p ^ j ∣ M)
      = Finset.Ico 1 (M.factorization p + 1) := by
    ext j
    simp only [Finset.mem_filter, Finset.mem_Ico, hp.pow_dvd_iff_le_factorization hM]
    omega
  rw [hdvd, Nat.card_Ico, Nat.card_Ico] at hsplit
  omega

end A3

#print axioms A3.mod_eq_pred_iff
#print axioms A3.carry_iff
#print axioms A3.kummer
#print axioms A3.card_not_dvd
