import Mathlib.RingTheory.Ideal.Operations

/-!
Formal algebraic core of Note 1377.

Once a cofactor lift restricts to the square of the leaf maximal ideal,
its `r`-th power belongs to the `2r`-th ideal power.  The same statement is
independent of changing the lift by another element of the square.
-/

namespace SchanuelRoute

variable {R : Type*} [CommRing R]

theorem cofactorPower_mem_doubleIdealPower
    (m : Ideal R) (g : R) (r : ℕ) (hg : g ∈ m ^ 2) :
    g ^ r ∈ m ^ (2 * r) := by
  have h : g ^ r ∈ (m ^ 2) ^ r := Ideal.pow_mem_pow hg r
  simpa [pow_mul] using h

theorem changedCofactorLift_mem_doubleIdealPower
    (m : Ideal R) (g h : R) (r : ℕ)
    (hg : g ∈ m ^ 2) (hh : h ∈ m ^ 2) :
    (g + h) ^ r ∈ m ^ (2 * r) := by
  exact cofactorPower_mem_doubleIdealPower m (g + h) r ((m ^ 2).add_mem hg hh)

end SchanuelRoute
