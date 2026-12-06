import Lean.Elab.Tactic.Omega
import Mathlib.Algebra.Group.Basic
import Mathlib.Data.Int.Basic

/-!
Mechanical checks for the dimension arithmetic in Note 1865.

This file deliberately does not claim to formalize the analytic Zariski-density
argument or Ax--Schanuel itself.
-/

theorem mixedCylinder_expected_dimension (n : ℤ) :
    (n + 1) + n - 2 * n = 1 := by
  omega

theorem defectOne_relative_expected_dimension (n : ℤ) :
    (n - 1) + 1 - (n + 1) = -1 := by
  omega

theorem threeLayer_window_count (D S : ℕ) (hD : 3 ≤ D) (hS : S ≤ D - 3) :
    3 * D + S ≤ 4 * D - 3 := by
  omega

theorem rootOfUnity_character_gives_kernel
    {G : Type*} [CommGroup G] (x : G) (ell N : ℕ)
    (h : (x ^ ell) ^ N = 1) :
    x ^ (N * ell) = 1 := by
  simpa [pow_mul, Nat.mul_comm] using h
