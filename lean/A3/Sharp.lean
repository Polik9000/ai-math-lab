import A3.Main

/-!
# A3: the bound `n ≥ 2c − 5` is sharp

For `c = 2^r + 2` and `n = 2c − 6 = 2^{r+1} − 2` the identity fails (`A3.sharp : A3.SharpStatement`),
for every `r`.  Write `M = 2^r`, so `n + 2 = 2M` and `c = M + 2`.  At `p = 2`, every `k ≤ n` misses the
sum of the Farhi row bounds in at least one row:
* `k ≠ M − 1` (forces `r ≥ 1`): row `t = 0`, `N = 2M − 2`.  The bound is `r`, but level `j = r` is not a
  carry, so `v₂ C(N, k) ≤ r − 1` (`sharp_row0`).
* `k = M − 1`: row `t = c − 1 = M + 1`, `N = 3M − 1`.  The bound is `≥ 1`, but there is no carry at all,
  so `v₂ C(N, M − 1) = 0` (`sharp_rowlast`).
Hence `v₂(lhs) < v₂(rhs)` (`sharp_factorization`).
-/

namespace A3

/-- Row `t = 0`, `k ≠ 2^r − 1`. -/
lemma sharp_row0 {r n k : ℕ} (hn : n + 2 = 2 * 2 ^ r) (hk : k ≤ n) (hkM : k ≠ 2 ^ r - 1) :
    (n.choose k).factorization 2 < rowBound 2 n := by
  have hM1 : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  rcases Nat.eq_zero_or_pos r with rfl | hr
  · rw [pow_zero] at hn hkM
    omega
  have hM2 : 1 < 2 ^ r := Nat.one_lt_two_pow (by omega)
  -- the bound is at least `r`
  have hlog : r ≤ Nat.log 2 (n + 1) := Nat.le_log_of_pow_le one_lt_two (by omega)
  have hodd : (n + 1).factorization 2 = 0 := Nat.factorization_eq_zero_of_not_dvd (by omega)
  have hbound : r ≤ rowBound 2 n := by
    rw [rowBound, hodd]
    omega
  -- the carries lie in `[1, r)`
  have hpow : 2 ^ (r + 1) = 2 * 2 ^ r := by rw [pow_succ, mul_comm]
  have hB : Nat.log 2 n < r + 1 := Nat.log_lt_of_lt_pow (by omega) (by omega)
  rw [kummer Nat.prime_two hk hB]
  have hsub : ((Finset.Ico 1 (r + 1)).filter fun j => n % 2 ^ j < k % 2 ^ j) ⊆ Finset.Ico 1 r := by
    intro j hj
    simp only [Finset.mem_filter, Finset.mem_Ico] at hj ⊢
    refine ⟨hj.1.1, ?_⟩
    by_contra hjr
    obtain rfl : j = r := by omega
    have h := hj.2
    have hnmod : n % 2 ^ j = n - 2 ^ j := by
      rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    rw [hnmod] at h
    rcases Nat.lt_or_ge k (2 ^ j) with hk2 | hk2
    · rw [Nat.mod_eq_of_lt hk2] at h
      omega
    · rw [Nat.mod_eq_sub_mod hk2, Nat.mod_eq_of_lt (by omega)] at h
      omega
  have := Finset.card_le_card hsub
  rw [Nat.card_Ico] at this
  omega

/-- Row `t = c − 1`, `N = 3·2^r − 1`, `k = 2^r − 1`: no carries. -/
lemma sharp_rowlast {r N : ℕ} (hN : N + 1 = 3 * 2 ^ r) :
    (N.choose (2 ^ r - 1)).factorization 2 < rowBound 2 N := by
  have hM1 : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  have hpow : 2 ^ (r + 1) = 2 * 2 ^ r := by rw [pow_succ, mul_comm]
  have hpow2 : 2 ^ (r + 2) = 4 * 2 ^ r := by rw [pow_add]; ring
  -- the bound is at least `1`
  have hlog : r + 1 ≤ Nat.log 2 (N + 1) := Nat.le_log_of_pow_le one_lt_two (by omega)
  have hv : (N + 1).factorization 2 ≤ r := by
    by_contra hcon
    have hd : 2 ^ (r + 1) ∣ N + 1 :=
      (Nat.prime_two.pow_dvd_iff_le_factorization (by omega)).mpr (by omega)
    rw [hpow, hN] at hd
    have h2 : 2 * 2 ^ r ∣ 3 * 2 ^ r - 2 * 2 ^ r := Nat.dvd_sub hd dvd_rfl
    have h3 : 3 * 2 ^ r - 2 * 2 ^ r = 2 ^ r := by omega
    rw [h3] at h2
    have := Nat.le_of_dvd (by omega) h2
    omega
  have hbound : 1 ≤ rowBound 2 N := by
    rw [rowBound]
    omega
  -- no carries
  have hB : Nat.log 2 N < r + 2 := Nat.log_lt_of_lt_pow (by omega) (by omega)
  rw [kummer Nat.prime_two (by omega) hB]
  suffices h : ((Finset.Ico 1 (r + 2)).filter fun j => N % 2 ^ j < (2 ^ r - 1) % 2 ^ j) = ∅ by
    rw [h, Finset.card_empty]
    omega
  refine Finset.filter_eq_empty_iff.mpr fun j hj hlt => ?_
  simp only [Finset.mem_Ico] at hj
  have hq : 0 < 2 ^ j := pow_pos two_pos j
  rcases Nat.lt_or_ge r j with hjr | hjr
  · -- `j = r + 1`
    obtain rfl : j = r + 1 := by omega
    rw [hpow] at hlt
    rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega),
      Nat.mod_eq_of_lt (by omega)] at hlt
    omega
  · -- `j ≤ r`: `2^j ∣ N + 1`, so `N mod 2^j = 2^j − 1`
    have hd : 2 ^ j ∣ N + 1 := by
      rw [hN]
      exact (pow_dvd_pow 2 hjr).trans (Dvd.intro_left 3 rfl)
    have h1 := (mod_eq_pred_iff hq).mpr hd
    have h2 := Nat.mod_lt (2 ^ r - 1) hq
    omega

/-- At `p = 2`, the left side has strictly smaller valuation than the right side. -/
theorem sharp_factorization (r : ℕ) :
    (lhs (2 * (2 ^ r + 2) - 6) (2 ^ r + 2)).factorization 2
      < (rhsNat (2 * (2 ^ r + 2) - 6) (2 ^ r + 2)).factorization 2 := by
  have hM1 : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  generalize hn : 2 * (2 ^ r + 2) - 6 = n
  have hn2 : n + 2 = 2 * 2 ^ r := by omega
  rw [lhs_factorization, rhsNat_factorization Nat.prime_two]
  have key : ∀ k ∈ Finset.range (n + 1),
      ∑ t ∈ Finset.range (2 ^ r + 2), ((n + t).choose k).factorization 2
        < ∑ t ∈ Finset.range (2 ^ r + 2), rowBound 2 (n + t) := by
    intro k hk
    have hk' := Finset.mem_range.mp hk
    refine Finset.sum_lt_sum (fun t _ => farhi_le Nat.prime_two (by omega)) ?_
    by_cases hkM : k = 2 ^ r - 1
    · refine ⟨2 ^ r + 1, Finset.mem_range.mpr (by omega), ?_⟩
      rw [hkM]
      exact sharp_rowlast (by omega)
    · refine ⟨0, Finset.mem_range.mpr (by omega), ?_⟩
      rw [Nat.add_zero]
      exact sharp_row0 hn2 (by omega) hkM
  obtain ⟨k, hk, heq⟩ := Finset.exists_mem_eq_sup (Finset.range (n + 1)) ⟨0, Finset.mem_range.mpr (Nat.succ_pos n)⟩
    (fun k => ∑ t ∈ Finset.range (2 ^ r + 2), ((n + t).choose k).factorization 2)
  rw [heq]
  exact key k hk

/-- **Sharpness of A3.** For `c = 2^r + 2` and `n = 2c − 6` the identity fails, for every `r`. -/
theorem sharp : SharpStatement := by
  intro r h
  rw [rhs_eq] at h
  have h' : lhs (2 * (2 ^ r + 2) - 6) (2 ^ r + 2) = rhsNat (2 * (2 ^ r + 2) - 6) (2 ^ r + 2) := by
    exact_mod_cast h
  have := sharp_factorization r
  rw [h'] at this
  exact lt_irrefl _ this

/-- The last row `N = 3·2^r − 1` has Farhi bound at most `1`. -/
lemma rowBound_last_le {r N : ℕ} (hN : N + 1 = 3 * 2 ^ r) : rowBound 2 N ≤ 1 := by
  have hM1 : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  have hpow2 : 2 ^ (r + 2) = 4 * 2 ^ r := by rw [pow_add]; ring
  have hlog : Nat.log 2 (N + 1) < r + 2 := Nat.log_lt_of_lt_pow (by omega) (by omega)
  have hv : r ≤ (N + 1).factorization 2 :=
    (Nat.prime_two.pow_dvd_iff_le_factorization (by omega)).mp (hN ▸ Dvd.intro_left 3 rfl)
  rw [rowBound]
  omega

/-- **Exact deficit** („v₂ levé strany je o 1 menší“): `v₂(lhs) + 1 = v₂(rhs)` for `c = 2^r + 2`,
`n = 2c − 6`.  The lower bound uses `k*` (`kstar_ge` with `c − 1 = 2^r + 1` rows, where `2(c−1) ≤ n + 5`
holds) and `rowBound_last_le` for the last row. -/
theorem sharp_deficit (r : ℕ) :
    (lhs (2 * (2 ^ r + 2) - 6) (2 ^ r + 2)).factorization 2 + 1
      = (rhsNat (2 * (2 ^ r + 2) - 6) (2 ^ r + 2)).factorization 2 := by
  have hlt := sharp_factorization r
  have hM1 : 1 ≤ 2 ^ r := Nat.one_le_two_pow
  generalize hn : 2 * (2 ^ r + 2) - 6 = n at hlt
  have hn2 : n + 2 = 2 * 2 ^ r := by omega
  rw [lhs_factorization, rhsNat_factorization Nat.prime_two] at hlt ⊢
  refine le_antisymm hlt ?_
  have hmem : kstar 2 n ∈ Finset.range (n + 1) :=
    Finset.mem_range.mpr (Nat.lt_succ_of_le (kstar_le 2 n))
  have hle : ∑ t ∈ Finset.range (2 ^ r + 2), ((n + t).choose (kstar 2 n)).factorization 2
      ≤ (Finset.range (n + 1)).sup fun k => ∑ t ∈ Finset.range (2 ^ r + 2), ((n + t).choose k).factorization 2 :=
    Finset.le_sup (f := fun k => ∑ t ∈ Finset.range (2 ^ r + 2), ((n + t).choose k).factorization 2) hmem
  have hs1 : ∑ t ∈ Finset.range (2 ^ r + 2), ((n + t).choose (kstar 2 n)).factorization 2
      = ∑ t ∈ Finset.range (2 ^ r + 1), ((n + t).choose (kstar 2 n)).factorization 2
        + ((n + (2 ^ r + 1)).choose (kstar 2 n)).factorization 2 := Finset.sum_range_succ _ _
  have hs2 : ∑ t ∈ Finset.range (2 ^ r + 2), rowBound 2 (n + t)
      = ∑ t ∈ Finset.range (2 ^ r + 1), rowBound 2 (n + t) + rowBound 2 (n + (2 ^ r + 1)) :=
    Finset.sum_range_succ _ _
  have h1 : ∑ t ∈ Finset.range (2 ^ r + 1), rowBound 2 (n + t)
      ≤ ∑ t ∈ Finset.range (2 ^ r + 1), ((n + t).choose (kstar 2 n)).factorization 2 :=
    Finset.sum_le_sum fun t ht => kstar_ge Nat.prime_two (by omega) (Finset.mem_range.mp ht)
  have h2 : rowBound 2 (n + (2 ^ r + 1)) ≤ 1 := rowBound_last_le (r := r) (by omega)
  omega

end A3

#print axioms A3.rowBound_last_le
#print axioms A3.sharp_deficit
#print axioms A3.sharp_row0
#print axioms A3.sharp_rowlast
#print axioms A3.sharp_factorization
#print axioms A3.sharp
