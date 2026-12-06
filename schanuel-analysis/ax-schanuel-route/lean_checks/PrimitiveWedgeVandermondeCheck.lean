import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Tactic.Ring

/-! The convolution identities isolated in Note 1230. -/

open Finset Finset.Nat

namespace PrimitiveWedgeVandermonde

theorem regular_convolution (R P : Nat) :
    (R + P).choose P =
      ∑ ij ∈ antidiagonal P, P.choose ij.1 * R.choose ij.2 := by
  rw [Nat.add_comm R P]
  exact Nat.add_choose_eq P R P

theorem terminal_summand (R P : Nat) :
    P.choose P * R.choose 0 = 1 := by
  simp

theorem exceptional_head (R q : Nat) :
    (R + 1).choose (q + 1) + q * R.choose q =
      R.choose (q + 1) + (q + 1) * R.choose q := by
  rw [Nat.choose_succ_succ']
  ring

end PrimitiveWedgeVandermonde
