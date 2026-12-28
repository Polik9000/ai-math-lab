import A3.Farhi

/-!
# A3, „Dosažení“: the common maximizer `k*`

Fix a prime `p`, let `E = ⌊log_p(n+1)⌋` and `k* = n − ((n+1) mod p^E)`.  For `n ≥ 2c − 5`
(stated as `2c ≤ n + 5`) and every `t < c`, `k*` reaches the Farhi bound of row `n + t`.
Sub-steps, as in the candidate file:
* `kstar_le`, `kstar_dvd`: `0 ≤ k* ≤ n` and `k* ≡ −1 (mod p^E)`;
* `no_level_E2`: level `j ≥ E+2` does not occur (`p^(E+2) > n + c`);
* `key_ineq`: `p^E (p − 1) ≥ c − 1` (written as `c + p^E ≤ p·p^E + 1`);
* `kstar_ge`: every level `j ≤ log_p(n+t+1)` with `p^j ∤ n+t+1` is a carry for `k*`.
-/

namespace A3

/-- `k* = n − ((n+1) mod p^E)`, `E = ⌊log_p(n+1)⌋`. -/
def kstar (p n : ℕ) : ℕ := n - (n + 1) % p ^ Nat.log p (n + 1)

lemma kstar_le (p n : ℕ) : kstar p n ≤ n := Nat.sub_le _ _

lemma kstar_dvd {p n : ℕ} (hp : p.Prime) : p ^ Nat.log p (n + 1) ∣ kstar p n + 1 := by
  have hQ := Nat.pow_log_le_self p (Nat.add_one_ne_zero n)
  have hQpos : 0 < p ^ Nat.log p (n + 1) := pow_pos hp.pos _
  have hr := Nat.mod_lt (n + 1) hQpos
  have h : kstar p n + 1 = (n + 1) - (n + 1) % p ^ Nat.log p (n + 1) := by
    unfold kstar
    omega
  rw [h]
  exact Nat.dvd_sub_mod (n + 1)

/-- `P = p^(E+1) > n + 1`. -/
lemma lt_pow_succ {p n : ℕ} (hp : p.Prime) : n + 1 < p * p ^ Nat.log p (n + 1) := by
  have := Nat.lt_pow_succ_log_self hp.one_lt (n + 1)
  rwa [pow_succ, mul_comm] at this

/-- Level `j ≥ E + 2` does not occur: `p^(E+2) > n + c` when `2c ≤ n + 5`. -/
lemma no_level_E2 {p n c : ℕ} (hp : p.Prime) (hc : 2 * c ≤ n + 5) :
    n + c < p ^ (Nat.log p (n + 1) + 2) := by
  have hP := lt_pow_succ (n := n) hp
  have h1 : p ^ (Nat.log p (n + 1) + 2) = p * (p * p ^ Nat.log p (n + 1)) := by ring
  have h2 : 2 * (p * p ^ Nat.log p (n + 1)) ≤ p * (p * p ^ Nat.log p (n + 1)) :=
    Nat.mul_le_mul_right _ hp.two_le
  rw [h1]
  generalize p * (p * p ^ Nat.log p (n + 1)) = Y at *
  generalize p * p ^ Nat.log p (n + 1) = X at *
  omega

/-- Key inequality `p^E (p − 1) ≥ c − 1`, from `P ≥ n + 2 ≥ 2c − 3`. -/
lemma key_ineq {p n c : ℕ} (hp : p.Prime) (hc : 2 * c ≤ n + 5) :
    c + p ^ Nat.log p (n + 1) ≤ p * p ^ Nat.log p (n + 1) + 1 := by
  have hP := lt_pow_succ (n := n) hp
  have h2 : 2 * p ^ Nat.log p (n + 1) ≤ p * p ^ Nat.log p (n + 1) :=
    Nat.mul_le_mul_right _ hp.two_le
  generalize p * p ^ Nat.log p (n + 1) = X at *
  omega

/-- **Dosažení.** For `n ≥ 2c − 5` and `t < c`, `k*` reaches the Farhi bound in row `n + t`. -/
theorem kstar_ge {p n c t : ℕ} (hp : p.Prime) (hc : 2 * c ≤ n + 5) (ht : t < c) :
    rowBound p (n + t) ≤ ((n + t).choose (kstar p n)).factorization p := by
  have hQpos : 0 < p ^ Nat.log p (n + 1) := pow_pos hp.pos _
  have hQle : p ^ Nat.log p (n + 1) ≤ n + 1 := Nat.pow_log_le_self p (Nat.add_one_ne_zero n)
  have hP := lt_pow_succ (n := n) hp
  have hPQ : 2 * p ^ Nat.log p (n + 1) ≤ p * p ^ Nat.log p (n + 1) :=
    Nat.mul_le_mul_right _ hp.two_le
  have hkey := key_ineq hp hc
  have hlev := no_level_E2 hp hc
  have hdvd := kstar_dvd (n := n) hp
  have hr := Nat.mod_lt (n + 1) hQpos
  have hks : kstar p n ≤ n + t := (kstar_le p n).trans (Nat.le_add_right n t)
  rw [kummer hp hks (log_lt_log_succ_add_one p (n + t)), rowBound,
    ← card_not_dvd hp (Nat.add_one_ne_zero _)]
  apply Finset.card_le_card
  intro j hj
  simp only [Finset.mem_filter, Finset.mem_Ico] at hj ⊢
  obtain ⟨⟨hj1, hj2⟩, hnd⟩ := hj
  refine ⟨⟨hj1, hj2⟩, ?_⟩
  have hqj : 0 < p ^ j := pow_pos hp.pos j
  have hpj : p ^ j ≤ n + t + 1 := Nat.pow_le_of_le_log (Nat.add_one_ne_zero _) (by omega)
  by_cases hjE : j ≤ Nat.log p (n + 1)
  · -- levels `j ≤ E`: `k* mod p^j = p^j − 1`, and `(n+t) mod p^j ≠ p^j − 1`
    have h1 : p ^ j ∣ kstar p n + 1 := (pow_dvd_pow p hjE).trans hdvd
    have h2 := (mod_eq_pred_iff hqj).mpr h1
    have h3 : (n + t) % p ^ j ≠ p ^ j - 1 := fun h => hnd ((mod_eq_pred_iff hqj).mp h)
    have h4 := Nat.mod_lt (n + t) hqj
    omega
  · -- levels `j > E`: only `j = E + 1` occurs
    push Not at hjE
    have hj' : j = Nat.log p (n + 1) + 1 := by
      by_contra hne
      have h5 : p ^ (Nat.log p (n + 1) + 2) ≤ p ^ j := Nat.pow_le_pow_right hp.pos (by omega)
      omega
    subst hj'
    have hPeq : p ^ (Nat.log p (n + 1) + 1) = p * p ^ Nat.log p (n + 1) := by
      rw [pow_succ, mul_comm]
    rw [hPeq] at hpj hnd ⊢
    have hne : p * p ^ Nat.log p (n + 1) ≠ n + t + 1 := fun h => hnd (h ▸ dvd_rfl)
    have hksn := kstar_le p n
    have hksdef : kstar p n = n - (n + 1) % p ^ Nat.log p (n + 1) := rfl
    generalize hX : p * p ^ Nat.log p (n + 1) = X at hpj hnd hne hP hPQ hkey ⊢
    have hmod1 : (n + t) % X = n + t - X := by
      rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    have hmod2 : kstar p n % X = kstar p n := Nat.mod_eq_of_lt (by omega)
    rw [hmod1, hmod2, hksdef]
    omega

end A3

#print axioms A3.kstar_dvd
#print axioms A3.no_level_E2
#print axioms A3.key_ineq
#print axioms A3.kstar_ge
