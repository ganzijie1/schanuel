import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring

/-! The two-endpoint factor used in Note 1226. -/

namespace PrimitiveWedgeNewtonFactor

theorem quadratic_endpoint_factor
    {R : Type*} [CommRing R] (z : R) :
    (1 + z) ^ 2 - 1 = z * (z + 2) := by
  ring

theorem iterated_endpoint_factor
    {R : Type*} [CommRing R] (z : R) (q : Nat) :
    ((1 + z) ^ 2 - 1) ^ q = z ^ q * (z + 2) ^ q := by
  rw [quadratic_endpoint_factor, mul_pow]

theorem shifted_newton_factor
    {R : Type*} [CommRing R] (z : R) (q : Nat) :
    (1 + z) ^ (2 * q) *
        (1 - (1 + z) ^ 2) ^ q =
      (-1) ^ q * z ^ q * (z + 2) ^ q * (1 + z) ^ (2 * q) := by
  rw [show 1 - (1 + z) ^ 2 = -(z * (z + 2)) by ring]
  rw [neg_pow, mul_pow]
  ring

end PrimitiveWedgeNewtonFactor
