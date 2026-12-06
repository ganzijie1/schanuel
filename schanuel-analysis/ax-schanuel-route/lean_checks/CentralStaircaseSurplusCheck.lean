import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Lean audit for the four residue-class source-surplus bounds in Note 1027.

This checks only the polynomial arithmetic showing that the omitted upper
set has at most one `(2L+1)^2` node block in cardinality.  It does not
formalize, or claim, nonvanishing of the central interpolation minor.
-/

namespace SchanuelRoute

theorem surplus_mod_zero (m : Nat) :
    11 * m^2 + 2 * m <= (8 * m + 1)^2 := by
  nlinarith [Nat.zero_le m]

theorem surplus_mod_one (m : Nat) :
    59 * m^2 + 48 * m + 9 <= (8 * m + 3)^2 := by
  nlinarith [Nat.zero_le m]

theorem surplus_mod_two (m : Nat) :
    43 * m^2 + 54 * m + 17 <= (8 * m + 5)^2 := by
  nlinarith [Nat.zero_le m]

theorem surplus_mod_three (m : Nat) :
    27 * m^2 + 50 * m + 23 <= (8 * m + 7)^2 := by
  nlinarith [Nat.zero_le m]

end SchanuelRoute
