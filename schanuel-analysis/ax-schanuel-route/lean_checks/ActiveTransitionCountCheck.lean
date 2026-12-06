import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Range
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Lean certificate for the universal packet arithmetic in Note 1135.

The mathematical input is the proved packet decomposition: a square prefix
of size `s^2`, followed by packets of sizes `2s`, `3s`, and
`2(s-1),...,2`.  This file verifies that they exhaust `R-2` and that the
exponent obtained from their atomic `-1` determinants simplifies to `s^2`.
-/

namespace ActiveTransitionCountCheck

open scoped BigOperators

theorem packets_exhaust_active_chart (s : Nat) :
    s * s + 2 * s + 3 * s + 2 * (Finset.range s).sum (fun j => j) + 2 =
      2 * (s + 1) * (s + 1) := by
  induction s with
  | zero => simp
  | succ s ih =>
      rw [Finset.sum_range_succ]
      nlinarith

theorem final_sign_exponent (s : Nat) :
    (Finset.range s).sum (fun j => j) + s +
      (Finset.range s).sum (fun j => j) = s * s := by
  induction s with
  | zero => simp
  | succ s ih =>
      rw [Finset.sum_range_succ]
      nlinarith

end ActiveTransitionCountCheck
