import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
This file checks only the elementary final implication used in Note 769.
The connected-cumulant estimate itself remains a mathematical target.
-/

theorem leading_term_dominates_connected_tail
    (T C₀ s tail : ℝ)
    (hT : 0 < T)
    (hs : 0 < s)
    (hsmall : 4 * C₀ * s ≤ 1)
    (htail : |tail| ≤ 2 * C₀ * T * s ^ 2) :
    0 < T * s + tail := by
  have hTs : 0 < T * s := mul_pos hT hs
  have hscale : 0 ≤ T * s / 2 := le_of_lt (half_pos hTs)
  have hmul := mul_le_mul_of_nonneg_left hsmall hscale
  have hbudget : 2 * C₀ * T * s ^ 2 ≤ T * s / 2 := by
    calc
      2 * C₀ * T * s ^ 2 = (T * s / 2) * (4 * C₀ * s) := by ring
      _ ≤ (T * s / 2) * 1 := hmul
      _ = T * s / 2 := by ring
  have hlower : -(2 * C₀ * T * s ^ 2) ≤ tail := (abs_le.mp htail).1
  linarith
