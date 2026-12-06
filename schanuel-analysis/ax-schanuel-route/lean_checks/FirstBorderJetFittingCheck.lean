import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

/-!
The determinant identity behind Note 1349.  If a square polynomial matrix
has a common first-order parameter factor, its determinant has the expected
parameter power exactly.  The rank/minor selection step is ordinary finite
linear algebra and is deliberately kept separate.
-/

open Matrix

theorem firstBorderJet_det_factor
    {n : Type*} [Fintype n] [DecidableEq n]
    {R : Type*} [CommRing R]
    (lambda : R) (A B : Matrix n n R) :
    det (lambda • (A + lambda • B)) = lambda ^ Fintype.card n * det (A + lambda • B) := by
  simpa using Matrix.det_smul (A + lambda • B) lambda

theorem firstBorderJet_det_nonzero_at_zero
    {n : Type*} [Fintype n] [DecidableEq n]
    {R : Type*} [CommRing R]
    (A B : Matrix n n R)
    (hA : A.det ≠ 0) :
    (A + (0 : R) • B).det ≠ 0 := by
  simpa using hA
