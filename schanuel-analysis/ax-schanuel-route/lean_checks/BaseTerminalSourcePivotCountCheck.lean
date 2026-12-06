import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Counts in the closed source-pivot formula for the base terminal packet. -/

theorem deepest_lower_count (s : ℤ) :
    (s * s + 2 * s) - (s * s - 1) + 1 = 2 * s + 2 := by ring

theorem next_arm_flag_count (s : ℤ) :
    (s * s + 2 * s) - (s * s + 3) + 1 = 2 * s - 2 := by ring

theorem final_spine_rectangle_count (s : ℤ) :
    2 * ((2 * s - 1) - 2 + 1) = 4 * s - 4 := by ring

theorem total_terminal_source_count (s : ℤ) :
    (2 * s + 2) + (2 * s - 2) + (4 * s - 4) = 8 * s - 4 := by ring

theorem agrees_with_terminal_target (q : ℤ) :
    8 * (q + 1) - 4 = 4 * (2 * q + 1) := by ring

