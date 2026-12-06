import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Count ledger for the expanded rational terminal space. -/

namespace ExpandedTerminalProfileLedgerCheck

theorem expanded_increment_sum (s : ℤ) :
    2 * s + 2 * s + 1 + 1 + 4 * (s - 2) + 1 + 2 + 0 + 1 =
      8 * s - 2 := by
  ring

theorem expanded_width (s : ℤ) :
    4 + 3 * (s - 2) + 4 = 3 * s + 2 := by
  ring

theorem expanded_dimension (s : ℤ) :
    (8 * s - 4) + 2 = 8 * s - 2 := by
  ring

end ExpandedTerminalProfileLedgerCheck
