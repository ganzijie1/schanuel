import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Tactic.Module

/-!
Arithmetic core of the pure-log relation-rank argument.

The analytic input `exp (sum m_i a_i) = 1 -> sum m_i a_i = k * tau`
and the Chow-orbit argument are deliberately not claimed here.  This file
checks only the elimination step: two relations through the same period
force their coefficient vectors to be proportional when the `a_i` are
linearly independent over `Q`.
-/

open scoped BigOperators

theorem pureLog_relation_elimination
    {n : Nat} {M : Type*} [AddCommGroup M] [Module Rat M]
    (a : Fin n -> M) (tau : M)
    (m q : Fin n -> Rat) (k l : Rat)
    (independent : forall c : Fin n -> Rat,
      (Finset.univ.sum fun i => c i • a i) = 0 -> forall i, c i = 0)
    (hm : (Finset.univ.sum fun i => m i • a i) = k • tau)
    (hq : (Finset.univ.sum fun i => q i • a i) = l • tau) :
    forall i, l * m i = k * q i := by
  have distribute (r : Rat) (c : Fin n -> Rat) (s : Finset (Fin n)) :
      r • (s.sum fun i => c i • a i) =
        s.sum fun i => (r * c i) • a i := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert x s hx ih => simp [hx, ih, smul_add, mul_smul]
  have hz :
      (Finset.univ.sum fun i => (l * m i - k * q i) • a i) = 0 := by
    calc
      (Finset.univ.sum fun i => (l * m i - k * q i) • a i) =
          (Finset.univ.sum fun i => (l * m i) • a i) -
            (Finset.univ.sum fun i => (k * q i) • a i) := by
              rw [← Finset.sum_sub_distrib]
              apply Finset.sum_congr rfl
              intro i hi
              exact sub_smul (l * m i) (k * q i) (a i)
      _ = l • (Finset.univ.sum fun i => m i • a i) -
            k • (Finset.univ.sum fun i => q i • a i) := by
              rw [distribute l m Finset.univ, distribute k q Finset.univ]
      _ = l • (k • tau) - k • (l • tau) := by rw [hm, hq]
      _ = 0 := by module
  have hcoeff := independent (fun i => l * m i - k * q i) hz
  intro i
  exact sub_eq_zero.mp (hcoeff i)

theorem pureLog_nonzero_period_relation_has_nonzero_index
    {n : Nat} {M : Type*} [AddCommGroup M] [Module Rat M]
    (a : Fin n -> M) (tau : M) (m : Fin n -> Rat) (k : Rat)
    (independent : forall c : Fin n -> Rat,
      (Finset.univ.sum fun i => c i • a i) = 0 -> forall i, c i = 0)
    (hm : (Finset.univ.sum fun i => m i • a i) = k • tau)
    (hm_nonzero : exists i, m i ≠ 0) :
    k ≠ 0 := by
  intro hk
  have hsum : (Finset.univ.sum fun i => m i • a i) = 0 := by
    rw [hm, hk]
    simp
  obtain ⟨i, hi⟩ := hm_nonzero
  exact hi (independent m hsum i)
