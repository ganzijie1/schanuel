import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! The final upper/lower arm endpoint block has determinant -1. -/

namespace ExpandedTerminalEndpointCheck

theorem endpoint_determinant (s : ℤ) :
    (3 * s) * 1 - (3 * s + 1) * 1 = -1 := by
  ring

theorem endpoint_slope (s : ℤ) :
    (-s^2 + s + 1) + (s^2 + 3 * s + 1) - 1 = 4 * s + 1 := by
  ring

end ExpandedTerminalEndpointCheck
