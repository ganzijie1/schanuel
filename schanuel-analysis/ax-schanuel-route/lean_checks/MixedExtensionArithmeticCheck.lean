import Mathlib.Tactic.Ring

/-! Arithmetic certificate for the proposed diagonal/mixed split. -/

namespace MixedExtensionArithmeticCheck

theorem defect_split (s : ℤ) :
    s * (s + 1) * (3 * s^2 + 8 * s + 7) =
      s * (s + 1) * (5 * s + 7) + 3 * s^2 * (s + 1)^2 := by
  ring

end MixedExtensionArithmeticCheck
