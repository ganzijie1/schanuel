import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.Ring

/-!
  The finite algebraic conclusion of KGC(d): a degree-at-most-d polynomial
  cannot vanish on d+1 distinct Tate translates c + k*tau when tau is
  nonzero.
-/

namespace SchanuelRoute

theorem kummer_branch_propagation_forces_zero
    {K : Type*} [Field K] [CharZero K]
    (p : Polynomial K) (c tau : K) (d : Nat)
    (htau : tau = 0 -> False)
    (hdeg : p.natDegree <= d)
    (hzero : (k : Fin (d + 1)) ->
      p.eval (c + (k.val : K) * tau) = 0) :
    p = 0 := by
  let f : Fin (d + 1) -> K := fun k => c + (k.val : K) * tau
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
  · intro k
    exact hzero k
  · simpa using Nat.lt_succ_iff.mpr hdeg

end SchanuelRoute
