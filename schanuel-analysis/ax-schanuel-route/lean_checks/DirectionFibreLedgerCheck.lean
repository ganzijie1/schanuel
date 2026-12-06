import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
This file checks only the integer dimension identities in Note 771.
The direction--cofactor dichotomy is an algebraic-geometric theorem and is
not claimed to be formalized here.
-/

theorem relative_codimension_identity (n a : ℤ) :
    (n + 1) - (n - a) = a + 1 := by
  ring

theorem additive_projection_fibre_identity (n a sigma : ℤ) :
    (n - 1) - ((a - 1) + sigma) = n - a - sigma := by
  ring

theorem maximal_direction_has_zero_fibre
    (n a : ℕ) (ha : a ≤ n) :
    n - a = 0 ↔ a = n := by
  constructor
  · intro hzero
    have hna : n ≤ a := Nat.sub_eq_zero_iff_le.mp hzero
    exact Nat.le_antisymm ha hna
  · intro h
    subst a
    exact Nat.sub_self n
