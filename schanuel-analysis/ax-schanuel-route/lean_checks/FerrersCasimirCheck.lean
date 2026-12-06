import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
  Small, exact checks for the Ferrers/Casimir discussion.
  This file deliberately checks only algebraic identities which are already
  stated in the notes; it does not formalize the open filtered descent.
-/

theorem raw_collision_relation (t : ℚ) (h : 2 + t ≠ 0) :
    -(1 : ℚ) + 2 * ((1 + t) / (2 + t))
      - ((1 + t)^2 / (2 + t)^2) + 1 / (2 + t)^2 = 0 := by
  field_simp [h]
  ring

theorem casimir_difference (k0 i r : ℚ) :
    (k0 + i) * (k0 + i + 1) - (k0 + r) * (k0 + r + 1)
      = (i - r) * (2 * k0 + i + r + 1) := by
  ring

theorem casimir_difference_pos {k0 i r : ℚ}
    (hk : 0 ≤ k0) (hri : r < i) (hr : 0 ≤ r) :
    0 < (k0 + i) * (k0 + i + 1) - (k0 + r) * (k0 + r + 1) := by
  rw [casimir_difference]
  have h₁ : 0 < i - r := sub_pos.mpr hri
  have h₂ : 0 < 2 * k0 + i + r + 1 := by
    linarith
  exact mul_pos h₁ h₂

example :
    -(1 : ℚ) + 2 * ((1 + 0) / (2 + 0))
      - ((1 + 0)^2 / (2 + 0)^2) + 1 / (2 + 0)^2 = 0 := by
  norm_num
