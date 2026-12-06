import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Tactic.Ring

/-!
Lean core certificate for the purely algebraic part of Notes 1115--1116.

This file deliberately does not formalize exponential power series,
Stirling coefficients, the old-row quotient, or JNB. `A` and `F` are
abstract elements of a commutative ring.
-/

namespace ORCCoreCheck

/-- If `Q = 1 - F*A` and its radial specialization is `Q0 = 1 - F`,
then the corrected coordinate is `Q - Q0 = -F*(A-1)`. -/
theorem qhat_identity {R : Type*} [CommRing R] (F A : R) :
    let Q : R := 1 - F * A
    let Q0 : R := 1 - F
    Q - Q0 = -F * (A - 1) := by
  dsimp
  ring

/-- The same identity with `Q` and `Q0` supplied by hypotheses. -/
theorem qhat_identity_of_eq {R : Type*} [CommRing R]
    (F A Q Q0 : R) (hQ : Q = 1 - F * A) (hQ0 : Q0 = 1 - F) :
    Q - Q0 = -F * (A - 1) := by
  rw [hQ, hQ0]
  ring

/-- A square upper-triangular matrix with constant diagonal `d` has
determinant `d^H`. This is the all-size determinant step used for the
odd-residual transition matrix once triangularity and its diagonal have
been established separately. -/
theorem det_upperTriangular_constant_diagonal
    {R : Type*} [CommRing R] (H : Nat)
    (M : Matrix (Fin H) (Fin H) R) (d : R)
    (hupper : M.IsUpperTriangular)
    (hdiag : (i : Fin H) -> M i i = d) :
    M.det = d ^ H := by
  rw [Matrix.det_of_isUpperTriangular hupper]
  simp [hdiag]

/-- Generic ORC transition determinant, with the constant diagonal named `c`. -/
theorem odd_transition_det
    {R : Type*} [CommRing R] (H : Nat)
    (M : Matrix (Fin H) (Fin H) R) (c : R)
    (hupper : M.IsUpperTriangular)
    (hdiag : (i : Fin H) -> M i i = c) :
    M.det = c ^ H :=
  det_upperTriangular_constant_diagonal H M c hupper hdiag

/-- Direct field-valued form matching the ORC diagonal `r / 2`. -/
theorem odd_transition_det_half
    {K : Type*} [Field K] (H : Nat)
    (M : Matrix (Fin H) (Fin H) K) (r : K)
    (hupper : M.IsUpperTriangular)
    (hdiag : (i : Fin H) -> M i i = r / 2) :
    M.det = (r / 2) ^ H :=
  det_upperTriangular_constant_diagonal H M (r / 2) hupper hdiag

end ORCCoreCheck
