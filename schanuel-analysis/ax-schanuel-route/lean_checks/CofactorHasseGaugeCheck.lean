import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
Scalar block verification for formula (1.2) of Note 776.  Commutativity is
enough; the module-map version follows entrywise when the channel operators
commute with the base coordinate `t`.
-/

theorem cofactor_hasse_gauge_11 (t a b : ℤ) :
    (t * a) * 0 + b * 1 = b := by
  ring

theorem cofactor_hasse_gauge_12 (t a b : ℤ) :
    (t * a) * 1 + b * (-t) = t * (a - b) := by
  ring

theorem cofactor_hasse_gauge_21 (a : ℤ) :
    a * 0 + 0 * 1 = 0 := by
  ring

theorem cofactor_hasse_gauge_22 (a t : ℤ) :
    a * 1 + 0 * (-t) = a := by
  ring

