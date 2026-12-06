import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Data.Fintype.Fin

open scoped BigOperators

/-!
Formal first-jet ledger for equation (7) of Note 784.  The arrays `g` and
`dg` are the selected values and first jets of `log y - x`; `C` and `dC`
are the cofactor values and first jets.  This checks only the algebraic
Leibniz cancellation.  It does not formalize logarithm branches or analytic
orders of vanishing.
-/

theorem cofactor_weighted_first_jet
    {R : Type*} [CommRing R] {n : Nat}
    (C g dC dg : Fin n -> R)
    (g_at_selected : forall i, g i = 0)
    (cofactor_relation : (∑ i, C i * dg i) = 0) :
    (∑ i, (dC i * g i + C i * dg i)) = 0 := by
  simpa [g_at_selected] using cofactor_relation
