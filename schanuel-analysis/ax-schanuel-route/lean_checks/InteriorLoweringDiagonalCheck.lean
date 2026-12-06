import Mathlib.Data.Nat.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic nonvanishing of the diagonal in Note 1214.

This does not formalize the Popov/Hermite identification of that diagonal;
it certifies that the proposed closed coefficient can never vanish once the
identification is proved.
-/

namespace InteriorLoweringDiagonal

def magnitude (s ell p : ℕ) : ℕ :=
  (2 * s + 1) * (2 * s + 2).ascFactorial ell *
    Nat.choose (p + ell + 1) (ell + 1)

def coefficient (s ell p : ℕ) : ℤ :=
  (-1 : ℤ) ^ ell * magnitude s ell p

theorem choose_factor_pos (ell p : ℕ) :
    0 < Nat.choose (p + ell + 1) (ell + 1) := by
  apply Nat.choose_pos
  omega

theorem magnitude_pos (s ell p : ℕ) : 0 < magnitude s ell p := by
  unfold magnitude
  have h₁ : 0 < 2 * s + 1 := by omega
  have h₂ : 0 < (2 * s + 2).ascFactorial ell := by
    convert Nat.ascFactorial_pos (2 * s + 1) ell using 1
  have h₃ := choose_factor_pos ell p
  exact Nat.mul_pos (Nat.mul_pos h₁ h₂) h₃

theorem coefficient_ne_zero (s ell p : ℕ) :
    coefficient s ell p ≠ 0 := by
  unfold coefficient
  have hm : (magnitude s ell p : ℤ) ≠ 0 := by
    exact Int.ofNat_ne_zero.2 (Nat.ne_of_gt (magnitude_pos s ell p))
  exact mul_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)) hm

def leibnizMagnitude (s j m : ℕ) : ℕ :=
  Nat.choose m j * (2 * s + 1).ascFactorial j

theorem rising_shift (s ell : ℕ) :
    (2 * s + 1) * (2 * s + 2).ascFactorial ell =
      (2 * s + 1).ascFactorial (ell + 1) := by
  rw [show 2 * s + 2 = (2 * s + 1).succ by omega]
  rw [Nat.succ_ascFactorial]
  rfl

theorem magnitude_eq_leibniz (s ell p : ℕ) :
    magnitude s ell p = leibnizMagnitude s (ell + 1) (p + ell + 1) := by
  unfold magnitude leibnizMagnitude
  rw [rising_shift]
  ac_rfl

end InteriorLoweringDiagonal
