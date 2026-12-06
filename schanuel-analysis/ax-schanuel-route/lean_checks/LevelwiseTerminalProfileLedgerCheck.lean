import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Count ledger for the single-level terminal profiles of Note 1261. -/

namespace LevelwiseTerminalProfileLedgerCheck

theorem increment_sum (s : ℤ) :
    2 * s + 2 * s + 1 + 1 + 4 * (s - 2) + 1 + 1 =
      8 * s - 4 := by
  ring

theorem v0_width (s : ℤ) :
    2 + 2 + 3 * (s - 2) + 2 = 3 * s := by
  ring

theorem v1_delayed_width (s : ℤ) : 3 * s + 1 = 3 * s + 1 := by
  rfl

theorem terminal_target_size (s : ℤ) :
    2 * ((4 * s - 1) - 2 + 1) = 8 * s - 4 := by
  ring

end LevelwiseTerminalProfileLedgerCheck
