import Mathlib.Algebra.Polynomial.Bivariate
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.Ring

/-!
  The finite algebraic core of the independent-monodromy argument for
  log(1+z) and log(1+2z).  A bivariate polynomial with bounded coordinate
  degrees cannot vanish on a sufficiently large affine Tate grid when the
  translation period is nonzero.
-/

namespace SchanuelRoute

private theorem vanish_on_affine_grid_local
    {K : Type*} [Field K] [CharZero K]
    (p : Polynomial K) (c tau : K) (d : Nat)
    (htau : tau = 0 -> False)
    (hdeg : p.natDegree < d)
    (hvanish : (i : Fin d) ->
      p.eval (c + (i.val : K) * tau) = 0) :
    p = 0 := by
  let f : Fin d -> K := fun i => c + (i.val : K) * tau
  have hf : Function.Injective f := by
    intro i j hij
    have hmul : ((i.val : K) - (j.val : K)) * tau = 0 := by
      calc
        ((i.val : K) - (j.val : K)) * tau =
            (c + (i.val : K) * tau) - (c + (j.val : K) * tau) := by ring
        _ = 0 := sub_eq_zero.mpr hij
    have hcast : (i.val : K) = (j.val : K) := by
      exact sub_eq_zero.mp ((mul_eq_zero.mp hmul).resolve_right htau)
    apply Fin.ext
    exact_mod_cast hcast
  apply Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero p hf
  · intro i
    exact hvanish i
  · simpa using hdeg

theorem vanish_on_bivariate_affine_tate_grid
    {K : Type*} [Field K] [CharZero K]
    (p : Polynomial (Polynomial K))
    (c1 c2 tau : K) (dx dy : Nat)
    (htau : tau = 0 -> False)
    (hx : (n : Nat) -> (p.coeff n).natDegree < dx)
    (hy : p.natDegree < dy)
    (hvanish : (i : Fin dx) -> (j : Fin dy) ->
      Polynomial.evalEval
        (c1 + (i.val : K) * tau)
        (c2 + (j.val : K) * tau) p = 0) :
    p = 0 := by
  have outer_zero : (i : Fin dx) ->
      p.map (Polynomial.evalRingHom
        (c1 + (i.val : K) * tau)) = 0 := by
    intro i
    apply vanish_on_affine_grid_local
      (p := p.map (Polynomial.evalRingHom
        (c1 + (i.val : K) * tau))) c2 tau dy htau
    · exact lt_of_le_of_lt Polynomial.natDegree_map_le hy
    · intro j
      rw [Polynomial.map_evalRingHom_eval]
      exact hvanish i j
  apply Polynomial.ext
  intro n
  have hcoeff : p.coeff n = 0 := by
    apply vanish_on_affine_grid_local
      (p := p.coeff n) c1 tau dx htau
    · exact hx n
    · intro i
      have hzero := congrArg (fun q => q.coeff n) (outer_zero i)
      simpa [Polynomial.coeff_map] using hzero
  simp [hcoeff]

end SchanuelRoute
