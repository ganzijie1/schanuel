import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Determinant algebra for the universal rank-two high-tail block. -/

namespace TerminalHighTailDeterminantCheck

theorem determinant_formula (s : ℚ) (hs : s ≠ 0)
    (h3s : 3 * s - 1 ≠ 0) :
    (4 / 3 - 2 / (3 * s * (3 * s - 1))) * 0 -
      (-1 / (3 * s - 1)) * (-1 / (3 * s)) =
        -1 / (3 * s * (3 * s - 1)) := by
  field_simp
  ring

end TerminalHighTailDeterminantCheck
