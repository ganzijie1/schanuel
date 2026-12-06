import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Dimension subtraction closing the base g=2 RGL ledger. -/

namespace BaseRGLClosureLedgerCheck

theorem terminal_dimension_conversion (q : ℤ) :
    8 * (q + 1) - 4 = 4 * (2 * q + 1) := by
  ring

theorem low_trace_subtraction (s : ℤ) :
    4 * s * (2 * s - 1) - (8 * s - 4) =
      4 * (s - 1) * (2 * s - 1) := by
  ring

theorem base_rgl_conversion (q : ℤ) :
    4 * ((q + 1) - 1) * (2 * (q + 1) - 1) =
      4 * q * (2 * q + 1) := by
  ring

end BaseRGLClosureLedgerCheck
