import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Closed rank ledger of the base low-trace Ferrers board. -/

def baseHeight (q : ℤ) : ℤ := 2 * q + 1

theorem guard_zero_rank (q : ℤ) :
    2 * baseHeight q * (baseHeight q + 1) =
      4 * (2 * q + 1) * (q + 1) := by
  simp [baseHeight]
  ring

theorem guard_one_rank (q : ℤ) :
    2 * baseHeight q * baseHeight q =
      2 * (2 * q + 1) * (2 * q + 1) := by
  simp [baseHeight]

theorem guard_two_is_rgl (q : ℤ) :
    2 * baseHeight q * (baseHeight q - 1) =
      4 * q * (2 * q + 1) := by
  simp [baseHeight]
  ring

example : 2 * (3 : ℤ) * (3 + 1) - 1 = 23 := by norm_num
example : 2 * (3 : ℤ) * 3 = 18 := by norm_num
example : 2 * (3 : ℤ) * (3 - 1) = 12 := by norm_num

