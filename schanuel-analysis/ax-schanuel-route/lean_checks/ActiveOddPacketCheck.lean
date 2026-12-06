import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Range
import Mathlib.Tactic.Ring

/-!
Lean certificate for the universal arithmetic in Note 1134.

The mathematical input from the Hermite/Ferrers filtration is that packet
`q+1` has `2*q+1` columns and that every paired leading block has the
displayed two-by-two form.  Lean verifies the square cumulative count and
the determinant `-1` over an arbitrary commutative ring.
-/

namespace ActiveOddPacketCheck

open scoped BigOperators

theorem odd_packet_sum (h : Nat) :
    (Finset.range h).sum (fun q => 2 * q + 1) = h * h := by
  induction h with
  | zero => simp
  | succ h ih =>
      rw [Finset.sum_range_succ, ih]
      ring

variable {A : Type*} [CommRing A]

theorem paired_leading_det (n r : A) :
    (r - n) * 1 - (r - n + 1) * 1 = -1 := by
  ring

end ActiveOddPacketCheck
