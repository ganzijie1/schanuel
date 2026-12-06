import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring

/-!
The coefficient-level elimination identity behind Note 786.  The analytic
Padé determinant and the localization/unit assertion are separate inputs;
this file checks the universal algebraic cancellation of the `y` terms.
-/

theorem pade_residual_bezout
    {R : Type*} [CommRing R]
    (y pn qn pm qm w : R)
    (adjacent_determinant : pn * qm - qn * pm = w) :
    qm * (y * qn - pn) - qn * (y * qm - pm) = -w := by
  calc
    qm * (y * qn - pn) - qn * (y * qm - pm)
        = -(pn * qm - qn * pm) := by ring
    _ = -w := by rw [adjacent_determinant]

