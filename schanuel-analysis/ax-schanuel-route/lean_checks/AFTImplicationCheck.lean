import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
  The finite logical core of the arithmetic-fixed-torsor interface.

  This file deliberately treats the analytic Ax--Schanuel gap and the
  arithmetic functional as hypotheses.  It checks only the implication that
  the two completed certificates are incompatible with a minimal defect.
-/

namespace SchanuelRoute

theorem aft_closure_contradiction
    (w d : Nat)
    (h_ajr : d ≤ w)
    (h_ax_gap : w < d) : False := by
  omega

/- A constant terminal logarithm is excluded once the Lindemann implication
   is supplied as an explicit arithmetic hypothesis. -/
theorem constant_terminal_excluded
    {α : Type} [Zero α] (c : α) (P : Prop)
    (h_lindemann : c ≠ 0 → P)
    (h_exp_alg : ¬P) : c = 0 := by
  by_contra h_ne
  exact h_exp_alg (h_lindemann h_ne)

end SchanuelRoute
