import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

example (x y : ℚ) : (x + y) ^ 2 = x ^ 2 + 2 * x * y + y ^ 2 := by
  ring

example : (6 : ℚ) / 3 = 2 := by
  norm_num
