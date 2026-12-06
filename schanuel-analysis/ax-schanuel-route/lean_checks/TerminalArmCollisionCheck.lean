import Mathlib.Data.Matrix.Basic
import Mathlib.Tactic.Ring

/-! The two-state terminal collision operator from Note 1259. -/

namespace TerminalArmCollisionCheck

theorem regular_collision_determinant :
    (2 : ℤ) * 2 - 0 * 3 = 4 := by
  ring

theorem quadratic_shift_truncation (x y : ℤ) :
    (2 * x, 3 * x + 2 * y) =
      (2 * x + 0 * y, 3 * x + 2 * y) := by
  simp

theorem suspension_square (d : ℤ) : (2 * d) * 2 = 4 * d := by
  ring

end TerminalArmCollisionCheck
