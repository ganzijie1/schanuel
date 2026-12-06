import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Tactic.Ring

/-!
  Exact polynomial checks for the asymmetric augmentation-ideal resolution.
  This checks the displayed syzygy and minor identities only.
-/

open MvPolynomial

abbrev R := MvPolynomial (Fin 2) ℚ
noncomputable def U : R := MvPolynomial.X 0
noncomputable def V : R := MvPolynomial.X 1

theorem asym_hilbert_burch_syzygy (L : ℕ) (hL : 2 ≤ L) :
    (-V) * (U ^ (L - 1) * V ^ L) + (U ^ (L - 1)) * V ^ (L + 1) = 0 ∧
      U * (U ^ (L - 1) * V ^ L) + V ^ L * (-U ^ L) = 0 := by
  have hpow : L - 1 + 1 = L := Nat.sub_add_cancel (by omega)
  constructor
  · rw [pow_succ]
    ring
  · calc
      U * (U ^ (L - 1) * V ^ L) + V ^ L * (-U ^ L)
          = U ^ L * V ^ L - V ^ L * U ^ L := by
              rw [← mul_assoc U (U ^ (L - 1)) (V ^ L)]
              rw [← pow_succ' U (L - 1), hpow]
              ring
      _ = 0 := by ring

theorem asym_hilbert_burch_maximal_minors (L : ℕ) (hL : 2 ≤ L) :
    U * (U ^ (L - 1)) = U ^ L ∧
      (-V) * V ^ L = -V ^ (L + 1) ∧
      (U ^ (L - 1)) * V ^ L = U ^ (L - 1) * V ^ L := by
  have hpow : L - 1 + 1 = L := Nat.sub_add_cancel (by omega)
  constructor
  · rw [← pow_succ' U (L - 1), hpow]
  constructor
  · rw [pow_succ]
    ring
  · rfl
