import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Range

/-!
Lean certificate for the logical induction in the endpoint-log argument.

`Rel m lambda` abstracts membership in the normalized boundary relation
space `K_m`.  The endpoint logarithm gives the triangular pairing

  sum_{h <= m} b h * lambda h = 0.

If higher-level relations restrict to every lower level and every diagonal
weight is nonzero, then all endpoint coordinates vanish.  Notice that the
nesting hypothesis is explicit: this file does not assert or hide the still
open all-order matrix inclusion needed to instantiate it.
-/

namespace EndpointLogInductionCheck

open scoped BigOperators

variable {F : Type*} [Field F]

theorem endpoint_coordinate_zero
    (b : Nat -> F)
    (Rel : Nat -> (Nat -> F) -> Prop)
    (hb : forall m, b m ≠ 0)
    (nest : forall {m h lambda}, h < m -> Rel m lambda -> Rel h lambda)
    (pairing : forall {m lambda}, Rel m lambda ->
      (Finset.range (m + 1)).sum (fun h => b h * lambda h) = 0) :
    forall m lambda, Rel m lambda -> lambda m = 0 := by
  intro m
  induction m using Nat.strong_induction_on with
  | ind m ih =>
      intro lambda hrel
      have hsum := pairing hrel
      rw [Finset.sum_range_succ] at hsum
      have hprefix :
          (Finset.range m).sum (fun h => b h * lambda h) = 0 := by
        apply Finset.sum_eq_zero
        intro h hh
        have hlt : h < m := Finset.mem_range.mp hh
        have hz : lambda h = 0 := ih h hlt lambda (nest hlt hrel)
        simp [hz]
      rw [hprefix, zero_add] at hsum
      exact (mul_eq_zero.mp hsum).resolve_left (hb m)

end EndpointLogInductionCheck
