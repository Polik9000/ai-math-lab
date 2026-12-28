import A3.Sharp

/-!
# A3: sharpness for `r = 0..7`, two independent ways

`(c, n) = (2^r + 2, 2^{r+1} − 2)`: (3, 0), (4, 2), (6, 6), (10, 14), (18, 30), (34, 62), (66, 126), (130, 254).

* `direct_r*`: evaluated in the kernel (`decide +kernel`; no `native_decide`), not using the proof in `A3.Sharp`.
* `viaProof_r*`: instances of the general theorem `A3.sharp`.

Kernel evaluation takes about 20 s in total here (r = 7 alone about 14 s).
-/

namespace A3

set_option maxRecDepth 100000

theorem direct_r0 : (lhs 0 3 : ℚ) ≠ rhs 0 3 := by decide +kernel
theorem viaProof_r0 : (lhs 0 3 : ℚ) ≠ rhs 0 3 := sharp 0

theorem direct_r1 : (lhs 2 4 : ℚ) ≠ rhs 2 4 := by decide +kernel
theorem viaProof_r1 : (lhs 2 4 : ℚ) ≠ rhs 2 4 := sharp 1

theorem direct_r2 : (lhs 6 6 : ℚ) ≠ rhs 6 6 := by decide +kernel
theorem viaProof_r2 : (lhs 6 6 : ℚ) ≠ rhs 6 6 := sharp 2

theorem direct_r3 : (lhs 14 10 : ℚ) ≠ rhs 14 10 := by decide +kernel
theorem viaProof_r3 : (lhs 14 10 : ℚ) ≠ rhs 14 10 := sharp 3

theorem direct_r4 : (lhs 30 18 : ℚ) ≠ rhs 30 18 := by decide +kernel
theorem viaProof_r4 : (lhs 30 18 : ℚ) ≠ rhs 30 18 := sharp 4

theorem direct_r5 : (lhs 62 34 : ℚ) ≠ rhs 62 34 := by decide +kernel
theorem viaProof_r5 : (lhs 62 34 : ℚ) ≠ rhs 62 34 := sharp 5

theorem direct_r6 : (lhs 126 66 : ℚ) ≠ rhs 126 66 := by decide +kernel
theorem viaProof_r6 : (lhs 126 66 : ℚ) ≠ rhs 126 66 := sharp 6

theorem direct_r7 : (lhs 254 130 : ℚ) ≠ rhs 254 130 := by decide +kernel
theorem viaProof_r7 : (lhs 254 130 : ℚ) ≠ rhs 254 130 := sharp 7

end A3

#print axioms A3.direct_r0
#print axioms A3.direct_r1
#print axioms A3.direct_r2
#print axioms A3.direct_r3
#print axioms A3.direct_r4
#print axioms A3.direct_r5
#print axioms A3.direct_r6
#print axioms A3.direct_r7
#print axioms A3.viaProof_r7
