import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Closed iteration ledger from the base page to arbitrary Hermite height. -/

def firstSat (s q : ℤ) : ℤ := 2 * s + 1 + q * q + 3 * q

def guardDist (s q : ℤ) : ℤ := s * (s + 1) - q * (q + 3)

theorem base_guard_dist (q : ℤ) : guardDist (q + 1) q = 2 := by
  simp [guardDist]
  ring

theorem one_peeling_step (s q : ℤ) :
    guardDist s q = 2 * s + guardDist (s - 1) q := by
  simp [guardDist]
  ring

theorem saturated_origin_shift (s q : ℤ) :
    firstSat s q = firstSat (q + 1) q + 2 * (s - q - 1) := by
  simp [firstSat]
  ring

theorem final_board_left_edge (s q : ℤ) :
    firstSat s q - 4 * q =
      q * q - q + 2 * s + 1 := by
  simp [firstSat]
  ring

theorem final_board_rank (q : ℤ) :
    2 * (2 * q + 1) * (2 * q) = 4 * q * (2 * q + 1) := by
  ring
