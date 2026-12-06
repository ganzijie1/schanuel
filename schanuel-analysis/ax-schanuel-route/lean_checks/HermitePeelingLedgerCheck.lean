import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic identities in the ambient Hermite-peeling interface. -/

def wall (s : ℤ) : ℤ := s * s + 3 * s + 1

def firstSaturated (s q : ℤ) : ℤ := 2 * s + 1 + q * q + 3 * q

def guardDistance (s q : ℤ) : ℤ := s * (s + 1) - q * (q + 3)

def chartSize (s : ℤ) : ℤ := 2 * (s + 1) * (s + 1) - 2

theorem wall_step (s : ℤ) :
    wall s - wall (s - 1) = 2 * s + 2 := by
  simp [wall]
  ring

theorem saturated_step (s q : ℤ) :
    firstSaturated s q - firstSaturated (s - 1) q = 2 := by
  simp [firstSaturated]
  ring

theorem guard_step (s q : ℤ) :
    guardDistance s q - guardDistance (s - 1) q = 2 * s := by
  simp [guardDistance]
  ring

theorem chart_complement_size (s : ℤ) :
    chartSize s - chartSize (s - 1) = 4 * s + 2 := by
  simp [chartSize]
  ring

theorem window_alignment (s q g : ℤ) :
    firstSaturated s q + 2 * s + g =
      firstSaturated (s - 1) q + g + (wall s - wall (s - 1)) := by
  simp [firstSaturated, wall]
  ring
