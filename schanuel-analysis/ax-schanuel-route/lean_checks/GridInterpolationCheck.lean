import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.Card

namespace SchanuelRoute

theorem vanish_on_nat_grid
    {K : Type*} [Field K] [CharZero K]
    (p : Polynomial K) (d : Nat)
    (hdeg : p.natDegree < d)
    (hvanish : ∀ i : Fin d, p.eval (i : K) = 0) :
    p = 0 := by
  let f : Fin d → K := fun i => (i : K)
  have hf : Function.Injective f := by
    intro i j hij
    apply Fin.ext
    change (i : K) = (j : K) at hij
    exact_mod_cast hij
  apply Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero p hf
  · intro i
    exact hvanish i
  · simpa using hdeg

end SchanuelRoute
