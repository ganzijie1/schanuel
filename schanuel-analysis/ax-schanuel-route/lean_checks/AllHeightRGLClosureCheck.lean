import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic ledger for all-height RGL after positive peeling. -/

namespace AllHeightRGLClosureCheck

def guardDist (s q : ℤ) : ℤ := s * (s + 1) - q * (q + 3)

theorem guard_step (s q : ℤ) :
    guardDist s q = 2 * s + guardDist (s - 1) q := by
  simp [guardDist]
  ring

theorem base_guard (q : ℤ) : guardDist (q + 1) q = 2 := by
  simp [guardDist]
  ring

theorem rgl_cell_count (q : ℤ) :
    2 * (2 * q) * (2 * q + 1) = 4 * q * (2 * q + 1) := by
  ring

end AllHeightRGLClosureCheck
