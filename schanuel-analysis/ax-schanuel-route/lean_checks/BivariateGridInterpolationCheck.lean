import Mathlib.Algebra.Polynomial.Bivariate
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Fintype.Card

namespace SchanuelRoute

private theorem vanish_on_nat_grid_local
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

theorem vanish_on_bivariate_nat_grid
    {K : Type*} [Field K] [CharZero K]
    (p : Polynomial (Polynomial K)) (dx dy : Nat)
    (hx : ∀ n, (p.coeff n).natDegree < dx)
    (hy : p.natDegree < dy)
    (hvanish : ∀ i : Fin dx, ∀ j : Fin dy,
      Polynomial.evalEval (i : K) (j : K) p = 0) :
    p = 0 := by
  have outer_zero : ∀ i : Fin dx,
      p.map (Polynomial.evalRingHom (i : K)) = 0 := by
    intro i
    apply vanish_on_nat_grid_local
      (p := p.map (Polynomial.evalRingHom (i : K))) dy
    · exact lt_of_le_of_lt Polynomial.natDegree_map_le hy
    · intro j
      simpa [Polynomial.evalEval, Polynomial.eval_map] using hvanish i j
  apply Polynomial.ext
  intro n
  have hcoeff : p.coeff n = 0 := by
    apply vanish_on_nat_grid_local (p := p.coeff n) dx
    · exact hx n
    · intro i
      have hzero := congrArg (fun q => q.coeff n) (outer_zero i)
      simpa [Polynomial.coeff_map] using hzero
  simp [hcoeff]

end SchanuelRoute
