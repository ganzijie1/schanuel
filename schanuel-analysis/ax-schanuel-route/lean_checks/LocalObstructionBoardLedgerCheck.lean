import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic ledger for the all-height local obstruction board. -/

namespace LocalObstructionBoardLedgerCheck

def groups2 (s q : ℤ) : ℤ := s * (s + 1) - q * (q - 1)
def height (q : ℤ) : ℤ := 2 * q + 1

theorem plateau_gap (s q : ℤ) :
    groups2 s q - 2 * height q = (s - q - 1) * (s + q + 2) := by
  simp [groups2, height]
  ring

theorem full_board_count (s q : ℤ) :
    2 * height q * (groups2 s q - height q + 1) =
      2 * (2 * q + 1) * (s * (s + 1) - q * (q + 1)) := by
  simp [groups2, height]
  ring

theorem factor_by_height (s q v : ℤ) (hv : v = s - q) :
    s * (s + 1) - q * (q + 1) = v * (s + q + 1) := by
  rw [hv]
  ring

theorem base_board_count (q : ℤ) :
    2 * (2 * q + 1) *
        ((q + 1) * (q + 2) - q * (q + 1)) =
      4 * (q + 1) * (2 * q + 1) := by
  ring

end LocalObstructionBoardLedgerCheck
