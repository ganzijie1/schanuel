import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring

/-!
The determinant identity for the universal two-slope bordered presentation
in Note 826. Exactness of the filtered module is proved in the note by
cancellation in a domain; this Lean check guards the universal matrix ledger.
-/

theorem two_slope_pushout_determinant
    {R : Type*} [CommRing R] (pa pb mu : R) :
    pa * (pb * mu) - 1 * 0 = (pa * pb) * mu := by
  ring

