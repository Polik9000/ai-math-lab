import Mathlib.Tactic

/-!
# D1(a): which gaps of a numerical semigroup are sums of two gaps

`S : AddSubmonoid ℕ` plays the role of a numerical semigroup (the finiteness of `ℕ \ S` is never needed).
A *gap* is `x ∉ S`.  Main result `D1a`: a gap `x` is **not** a sum of two gaps iff
`x = 1`, or `2 ∈ S` (multiplicity 2), or `x` is the Frobenius number (`∀ y > x, y ∈ S`) and `S` is
symmetric with respect to `x` (`t ∈ S ↔ x - t ∉ S` for `t ≤ x`).

This is (a reformulation of) G. Oliveira, Manuscripta Math. 71 (1991), Theorem (1.1)(ii) / (1.3).
The proof below is elementary and different from the one in `candidates/D1-gaps-as-sums-of-two-gaps.md`:
take the least gap `y = x + d > x`; then the gaps are closed under `t ↦ t + d` below `x + d`,
which contradicts `x + 1, x + 2 ∈ S` (for `d ≥ 3`) or `x - 1 ∈ S` (for `d ≤ 2`).
-/

namespace D1

variable (S : AddSubmonoid ℕ)

lemma all_mem_of_one_mem (h1 : (1 : ℕ) ∈ S) (n : ℕ) : n ∈ S := by
  simpa using S.nsmul_mem h1 n

lemma even_mem_of_two_mem (h2 : (2 : ℕ) ∈ S) (k : ℕ) : 2 * k ∈ S := by
  simpa [smul_eq_mul, mul_comm] using S.nsmul_mem h2 k

/-- Hard direction of D1(a): a gap `x ≥ 2` that is not a sum of two gaps, in a semigroup with `2 ∉ S`,
is the Frobenius number and the semigroup is symmetric with respect to it. -/
theorem frobenius_and_symmetric_of_not_sum (h2 : (2 : ℕ) ∉ S) {x : ℕ} (hx : x ∉ S) (hx2 : 2 ≤ x)
    (hns : ∀ a b, a ∉ S → b ∉ S → a + b ≠ x) :
    (∀ y, x < y → y ∈ S) ∧ ∀ t ≤ x, (t ∈ S ↔ x - t ∉ S) := by
  have h1 : (1 : ℕ) ∉ S := fun h => hx (all_mem_of_one_mem S h x)
  -- Lemma A (pairing): below `x`, the partner of a gap is an element
  have lemA : ∀ t, t ≤ x → t ∉ S → x - t ∈ S := by
    intro t ht htS
    by_contra h
    exact hns t (x - t) htS h (by omega)
  refine ⟨?_, ?_⟩
  · by_contra hcon
    push Not at hcon
    classical
    -- the least gap `y > x`
    have hex : ∃ y, (x < y ∧ y ∉ S) ∧ ∀ z, x < z → z < y → z ∈ S :=
      ⟨Nat.find hcon, Nat.find_spec hcon, fun z hxz hzy => by
        by_contra hz
        exact Nat.find_min hcon hzy ⟨hxz, hz⟩⟩
    obtain ⟨y, ⟨hxy, hyS⟩, hmin⟩ := hex
    obtain ⟨d, rfl⟩ : ∃ d, y = x + d := ⟨y - x, by omega⟩
    -- every `n ∈ [1, x + d]` with `d ∤ n` (or any such `n`, if `d ≤ 2`) is a gap
    have key : ∀ n, 1 ≤ n → n ≤ x + d → (n % d ≠ 0 ∨ d ≤ 2) → n ∉ S := by
      intro n
      induction n using Nat.strong_induction_on with
      | _ n ih =>
        intro hn1 hnle hcond hnS
        by_cases hA : n ≤ 2 ∧ d ≤ 2
        · obtain ⟨hA1, -⟩ := hA
          interval_cases n
          · exact h1 hnS
          · exact h2 hnS
        · by_cases hB : n < d
          · -- `x + (d - n)` lies strictly between `x` and `x + d`, so it is in `S`
            have hmem : x + (d - n) ∈ S := hmin _ (by omega) (by omega)
            apply hyS
            have heq : n + (x + (d - n)) = x + d := by omega
            rw [← heq]
            exact S.add_mem hnS hmem
          · have hn_ge : d + 1 ≤ n := by
              rcases hcond with hc | hc
              · rcases Nat.lt_or_ge n (d + 1) with hlt | hge
                · exfalso
                  have hnd : n = d := by omega
                  rw [hnd, Nat.mod_self] at hc
                  exact hc rfl
                · exact hge
              · push Not at hA
                have := hA
                omega
            have htcond : (n - d) % d ≠ 0 ∨ d ≤ 2 := by
              rcases hcond with hc | hc
              · left
                have hn : n = (n - d) + d := by omega
                rw [hn, Nat.add_mod_right] at hc
                exact hc
              · exact Or.inr hc
            have htS : n - d ∉ S := ih (n - d) (by omega) (by omega) (by omega) htcond
            have hxt : x - (n - d) ∈ S := lemA (n - d) (by omega) htS
            apply hyS
            have heq : (x - (n - d)) + n = x + d := by omega
            rw [← heq]
            exact S.add_mem hxt hnS
    by_cases hd2 : d ≤ 2
    · exact key (x - 1) (by omega) (by omega) (Or.inr hd2) (lemA 1 (by omega) h1)
    · have hm1 : x + 1 ∈ S := hmin _ (by omega) (by omega)
      have hm2 : x + 2 ∈ S := hmin _ (by omega) (by omega)
      by_cases hc : (x + 1) % d = 0
      · have hc2 : (x + 2) % d ≠ 0 := by
          intro h
          have hd1 : d ∣ x + 1 := Nat.dvd_of_mod_eq_zero hc
          have hd2' : d ∣ x + 2 := Nat.dvd_of_mod_eq_zero h
          have hsub := Nat.dvd_sub hd2' hd1
          have h3 : x + 2 - (x + 1) = 1 := by omega
          rw [h3] at hsub
          have : d = 1 := Nat.dvd_one.mp hsub
          omega
        exact key (x + 2) (by omega) (by omega) (Or.inl hc2) hm2
      · exact key (x + 1) (by omega) (by omega) (Or.inl hc) hm1
  · intro t ht
    constructor
    · intro htS hxt
      apply hx
      have h := S.add_mem htS hxt
      rwa [show t + (x - t) = x by omega] at h
    · intro hxt
      by_contra htS
      exact hxt (lemA t ht htS)

/-- **D1(a).** A gap `x` of `S` is not a sum of two gaps iff `x = 1`, or `2 ∈ S`, or `x` is the
Frobenius number of `S` and `S` is symmetric. -/
theorem D1a {x : ℕ} (hx : x ∉ S) :
    (¬ ∃ a b, a ∉ S ∧ b ∉ S ∧ a + b = x) ↔
      (x = 1 ∨ (2 : ℕ) ∈ S ∨ ((∀ y, x < y → y ∈ S) ∧ ∀ t ≤ x, (t ∈ S ↔ x - t ∉ S))) := by
  constructor
  · intro hns
    by_cases hx1 : x = 1
    · exact Or.inl hx1
    by_cases h2 : (2 : ℕ) ∈ S
    · exact Or.inr (Or.inl h2)
    right; right
    have hx0 : x ≠ 0 := fun h => hx (by rw [h]; exact S.zero_mem)
    exact frobenius_and_symmetric_of_not_sum S h2 hx (by omega)
      (fun a b ha hb hab => hns ⟨a, b, ha, hb, hab⟩)
  · rintro (h1 | h2 | ⟨-, hsym⟩) ⟨a, b, ha, hb, hab⟩
    · have ha0 : a ≠ 0 := fun h => ha (by rw [h]; exact S.zero_mem)
      have hb0 : b ≠ 0 := fun h => hb (by rw [h]; exact S.zero_mem)
      omega
    · have hodd : ∀ n, n ∉ S → n % 2 = 1 := by
        intro n hn
        by_contra h
        apply hn
        have hn2 : n = 2 * (n / 2) := by omega
        rw [hn2]
        exact even_mem_of_two_mem S h2 _
      have := hodd a ha
      have := hodd b hb
      have := hodd x hx
      omega
    · have hxa : x - a ∈ S := by
        by_contra h
        exact ha ((hsym a (by omega)).mpr h)
      apply hb
      rwa [show x - a = b by omega] at hxa

/-! ## D1(b): gaps that are not sums of two *distinct* gaps (multiplicity ≥ 4)

Oliveira (1991), Theorem (1.7)(i); first part due to Buchweitz.  Here: if `1, 2, 3 ∉ S`, `x ≥ 3` is a gap that is
not a sum of two distinct gaps and `x` is not the largest gap, then `x = 2h` with `h ≥ 3`, the gaps below `x` are
exactly `1, …, h`, `[h+1, 2h-1] ⊆ S`, `2h + 1 ∉ S`, and every `n ≥ 2h + 2` is in `S`, except possibly `n = 11`
when `h = 3`.  With `m = h + 1` this is `S_m = {0} ∪ [m, 2m-3] ∪ [2m, ∞)` or (for `m = 4`) `⟨4, 5⟩`, and `x = 2m - 2`. -/

lemma mod_ne_of_lt {d a i j : ℕ} (hij : i < j) (hjd : j < i + d) : (a + i) % d ≠ (a + j) % d := by
  intro h
  have hdvd : d ∣ (a + j) - (a + i) :=
    Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq h.symm)
  have heq : (a + j) - (a + i) = j - i := by omega
  rw [heq] at hdvd
  have := Nat.le_of_dvd (by omega) hdvd
  omega

theorem D1b_exceptional (h1 : (1 : ℕ) ∉ S) (h2 : (2 : ℕ) ∉ S) (h3 : (3 : ℕ) ∉ S) {x : ℕ} (hx : x ∉ S)
    (hx3 : 3 ≤ x) (hns : ∀ a b, a ∉ S → b ∉ S → a ≠ b → a + b ≠ x)
    (hgap : ∃ y, x < y ∧ y ∉ S) :
    ∃ h, x = 2 * h ∧ 3 ≤ h ∧ (∀ n, 1 ≤ n → n ≤ h → n ∉ S) ∧
      (∀ n, h + 1 ≤ n → n ≤ 2 * h - 1 → n ∈ S) ∧ 2 * h + 1 ∉ S ∧
      ∀ n, 2 * h + 2 ≤ n → (n ∈ S ∨ (h = 3 ∧ n = 11)) := by
  -- `x` is even: an odd `x` would not be a sum of two gaps at all, hence the largest gap by D1(a)
  have hxeven : x % 2 = 0 := by
    by_contra hodd
    have hns' : ∀ a b, a ∉ S → b ∉ S → a + b ≠ x := by
      intro a b ha hb hab
      exact hns a b ha hb (by omega) hab
    obtain ⟨y, hxy, hyS⟩ := hgap
    exact hyS ((frobenius_and_symmetric_of_not_sum S h2 hx (by omega) hns').1 y hxy)
  obtain ⟨h, rfl⟩ : ∃ h, x = 2 * h := ⟨x / 2, by omega⟩
  have hh : h ∉ S := fun hm => hx (by
    have := S.add_mem hm hm
    rwa [show h + h = 2 * h by ring] at this)
  have lemA : ∀ t, t ≤ 2 * h → t ≠ h → t ∉ S → 2 * h - t ∈ S := by
    intro t ht hth htS
    by_contra hc
    exact hns t (2 * h - t) htS hc (by omega) (by omega)
  have hh3 : 3 ≤ h := by
    by_contra hlt
    have h2' : h = 2 := by omega
    subst h2'
    exact h3 (lemA 1 (by omega) (by omega) h1)
  classical
  have hex : ∃ y, (2 * h < y ∧ y ∉ S) ∧ ∀ z, 2 * h < z → z < y → z ∈ S :=
    ⟨Nat.find hgap, Nat.find_spec hgap, fun z hxz hzy => by
      by_contra hz
      exact Nat.find_min hgap hzy ⟨hxz, hz⟩⟩
  obtain ⟨y, ⟨hxy, hyS⟩, hmin⟩ := hex
  obtain ⟨d, rfl⟩ : ∃ d, y = 2 * h + d := ⟨y - 2 * h, by omega⟩
  -- gaps propagate by `+ d` along residue classes that avoid `h` (and `0`, when `d ≥ 4`)
  have key : ∀ n, 1 ≤ n → n ≤ 2 * h + d → (n % d ≠ h % d ∨ n ≤ h) → (n % d ≠ 0 ∨ d ≤ 3) → n ∉ S := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro hn1 hnle hc1 hc2 hnS
      by_cases hA : n ≤ 3
      · interval_cases n
        · exact h1 hnS
        · exact h2 hnS
        · exact h3 hnS
      by_cases hB : n < d
      · have hmem : 2 * h + (d - n) ∈ S := hmin _ (by omega) (by omega)
        apply hyS
        have heq : n + (2 * h + (d - n)) = 2 * h + d := by omega
        rw [← heq]
        exact S.add_mem hnS hmem
      have hn_ge : d + 1 ≤ n := by
        rcases hc2 with hc | hc
        · rcases Nat.lt_or_ge n (d + 1) with hlt | hge
          · exfalso
            have hnd : n = d := by omega
            rw [hnd, Nat.mod_self] at hc
            exact hc rfl
          · exact hge
        · omega
      have hmod : (n - d) % d = n % d := by
        have hn : n = (n - d) + d := by omega
        conv_rhs => rw [hn]
        rw [Nat.add_mod_right]
      have hth : n - d ≠ h := by
        intro hc
        rcases hc1 with hc1 | hc1
        · rw [← hmod, hc] at hc1
          exact hc1 rfl
        · omega
      have hc1' : (n - d) % d ≠ h % d ∨ n - d ≤ h := by
        rcases hc1 with hc1 | hc1
        · left
          rwa [hmod]
        · right
          omega
      have hc2' : (n - d) % d ≠ 0 ∨ d ≤ 3 := by
        rcases hc2 with hc2 | hc2
        · left
          rwa [hmod]
        · exact Or.inr hc2
      have htS : n - d ∉ S := ih (n - d) (by omega) (by omega) (by omega) hc1' hc2'
      have hxt : 2 * h - (n - d) ∈ S := lemA (n - d) (by omega) hth htS
      apply hyS
      have heq : (2 * h - (n - d)) + n = 2 * h + d := by omega
      rw [← heq]
      exact S.add_mem hxt hnS
  have hd1 : d = 1 := by
    by_cases hd4 : 4 ≤ d
    · exfalso
      have m1 : 2 * h + 1 ∈ S := hmin _ (by omega) (by omega)
      have m2 : 2 * h + 2 ∈ S := hmin _ (by omega) (by omega)
      have m3 : 2 * h + 3 ∈ S := hmin _ (by omega) (by omega)
      have b1 : (2 * h + 1) % d = h % d ∨ (2 * h + 1) % d = 0 := by
        by_contra hc
        push Not at hc
        exact key _ (by omega) (by omega) (Or.inl hc.1) (Or.inl hc.2) m1
      have b2 : (2 * h + 2) % d = h % d ∨ (2 * h + 2) % d = 0 := by
        by_contra hc
        push Not at hc
        exact key _ (by omega) (by omega) (Or.inl hc.1) (Or.inl hc.2) m2
      have b3 : (2 * h + 3) % d = h % d ∨ (2 * h + 3) % d = 0 := by
        by_contra hc
        push Not at hc
        exact key _ (by omega) (by omega) (Or.inl hc.1) (Or.inl hc.2) m3
      have n12 := mod_ne_of_lt (a := 2 * h) (d := d) (i := 1) (j := 2) (by omega) (by omega)
      have n13 := mod_ne_of_lt (a := 2 * h) (d := d) (i := 1) (j := 3) (by omega) (by omega)
      have n23 := mod_ne_of_lt (a := 2 * h) (d := d) (i := 2) (j := 3) (by omega) (by omega)
      generalize (2 * h + 1) % d = r1 at *
      generalize (2 * h + 2) % d = r2 at *
      generalize (2 * h + 3) % d = r3 at *
      generalize h % d = rh at *
      omega
    · have e1 : 2 * h - 1 ∈ S := lemA 1 (by omega) (by omega) h1
      have e2 : 2 * h - 2 ∈ S := lemA 2 (by omega) (by omega) h2
      have r1 : (2 * h - 1) % d = h % d := by
        by_contra hc
        exact key _ (by omega) (by omega) (Or.inl hc) (Or.inr (by omega)) e1
      have r2 : (2 * h - 2) % d = h % d := by
        by_contra hc
        exact key _ (by omega) (by omega) (Or.inl hc) (Or.inr (by omega)) e2
      by_contra hd
      have hne := mod_ne_of_lt (a := 2 * h - 2) (d := d) (i := 0) (j := 1) (by omega) (by omega)
      apply hne
      rw [show 2 * h - 2 + 0 = 2 * h - 2 by omega, show 2 * h - 2 + 1 = 2 * h - 1 by omega, r1, r2]
  subst hd1
  have low : ∀ n, 1 ≤ n → n ≤ h → n ∉ S := fun n hn1 hnh =>
    key n hn1 (by omega) (Or.inr hnh) (Or.inr (by omega))
  have mid : ∀ n, h + 1 ≤ n → n ≤ 2 * h - 1 → n ∈ S := by
    intro n hn1 hn2
    have ht : 2 * h - n ∉ S := low _ (by omega) (by omega)
    have := lemA (2 * h - n) (by omega) (by omega) ht
    rwa [show 2 * h - (2 * h - n) = n by omega] at this
  refine ⟨h, rfl, hh3, low, mid, hyS, ?_⟩
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    by_cases hsmall : n ≤ 4 * h - 2
    · left
      by_cases hle : n ≤ 3 * h
      · have := S.add_mem (mid (n - (h + 1)) (by omega) (by omega)) (mid (h + 1) (by omega) (by omega))
        rwa [show n - (h + 1) + (h + 1) = n by omega] at this
      · have := S.add_mem (mid (2 * h - 1) (by omega) (by omega)) (mid (n - (2 * h - 1)) (by omega) (by omega))
        rwa [show 2 * h - 1 + (n - (2 * h - 1)) = n by omega] at this
    · by_cases hh4 : 4 ≤ h
      · left
        rcases ih (n - (h + 1)) (by omega) (by omega) with hm | ⟨hh', -⟩
        · have := S.add_mem hm (mid (h + 1) (by omega) (by omega))
          rwa [show n - (h + 1) + (h + 1) = n by omega] at this
        · omega
      · have hh3' : h = 3 := by omega
        subst hh3'
        by_cases h11 : n = 11
        · exact Or.inr ⟨rfl, h11⟩
        · left
          rcases ih (n - 4) (by omega) (by omega) with hm | ⟨-, h15⟩
          · have := S.add_mem hm (mid 4 (by omega) (by omega))
            rwa [show n - 4 + 4 = n by omega] at this
          · have h10 := S.add_mem (mid 5 (by omega) (by omega)) (mid 5 (by omega) (by omega))
            have := S.add_mem (mid 5 (by omega) (by omega)) h10
            rwa [show 5 + (5 + 5) = n by omega] at this

/-- Converse for the exceptional shape: if `[h+1, 2h-1] ⊆ S`, then `2h` is not a sum of two distinct gaps. -/
theorem D1b_exceptional_converse {h : ℕ}
    (mid : ∀ n, h + 1 ≤ n → n ≤ 2 * h - 1 → n ∈ S) :
    ¬ ∃ a b, a ∉ S ∧ b ∉ S ∧ a ≠ b ∧ a + b = 2 * h := by
  rintro ⟨a, b, ha, hb, hab, hsum⟩
  have ha0 : a ≠ 0 := fun h0 => ha (by rw [h0]; exact S.zero_mem)
  have hb0 : b ≠ 0 := fun h0 => hb (by rw [h0]; exact S.zero_mem)
  rcases Nat.lt_or_gt_of_ne hab with hlt | hlt
  · exact hb (mid b (by omega) (by omega))
  · exact ha (mid a (by omega) (by omega))

end D1

#print axioms D1.D1a
#print axioms D1.D1b_exceptional
#print axioms D1.D1b_exceptional_converse
