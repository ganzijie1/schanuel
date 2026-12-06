import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.Card

/-!
Formalized algebraic core of Note 1706.

This file does not formalize the Casoratian determinant expansion or the
Hermite border interpolation.  It verifies the final root-count step:
a nonzero polynomial of degree at most N cannot vanish at more than N
pairwise distinct points.
-/

namespace SchanuelRoute

theorem nonzero_polynomial_cannot_vanish_on_too_many_distinct_points
    {K : Type*} [Field K]
    (p : Polynomial K) (N M : Nat)
    (hp : p ≠ 0)
    (hdeg : p.natDegree ≤ N)
    (x : Fin M → K)
    (hx : Function.Injective x)
    (hzero : ∀ k, p.eval (x k) = 0)
    (hmore : N < M) :
    False := by
  have hdegM : p.natDegree < Fintype.card (Fin M) := by
    simpa using lt_of_le_of_lt hdeg hmore
  have hpzero : p = 0 := by
    exact Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero
      p hx hzero hdegM
  exact hp hpzero

theorem casoratian_root_count_contradiction
    {K : Type*} [Field K]
    (W : Polynomial K) (N r S : Nat)
    (hW : W ≠ 0)
    (hdeg : W.natDegree ≤ N)
    (grid : Fin (r * (r - S + 1)) → K)
    (hgrid : Function.Injective grid)
    (hvanish : ∀ k, W.eval (grid k) = 0)
    (hcount : N < r * (r - S + 1)) :
    False :=
  nonzero_polynomial_cannot_vanish_on_too_many_distinct_points
    W N (r * (r - S + 1)) hW hdeg grid hgrid hvanish hcount

end SchanuelRoute
