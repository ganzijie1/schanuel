import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

section ReciprocalTrajectory

variable {K : Type*} [Field K]

-- The polynomial vector field z d/dz - w d/dw preserves zw.
theorem reciprocalVectorField_preserves_product (z w : K) :
    z * w + z * (-w) = 0 := by
  ring

-- Rational rescaling stays on the same product fibre.
theorem reciprocalScaling_preserves_product
    (z w r : K) (hr : r ≠ 0) :
    (r * z) * (r⁻¹ * w) = z * w := by
  field_simp

-- The velocity of the character A^a B^b is (a z - b w) times the character.
theorem characterVelocity
    (z w u a b : K) :
    (a * z) * u + (b * (-w)) * u = (a * z - b * w) * u := by
  ring

-- The two reciprocal velocities cancel in the logarithmic product.
theorem reciprocalVelocity_cancel (z w : K) :
    z * w - w * z = 0 := by
  ring

-- After imposing zw=q and multiplying the vector field by z, the eliminated
-- coordinate w=q/z has velocity -q, matching z*(-w).
theorem reducedVectorField_matches
    (z w q : K) (hzw : z * w = q) :
    z * (-w) = -q := by
  rw [mul_neg, hzw]

-- The reduced polynomial vector field has components z^2, z^2 A, -q B.
theorem reducedCharacterVelocity
    (z A B q : K) :
    z ^ 2 * A + (-q) * B = z ^ 2 * A - q * B := by
  ring

-- If q=xy, the nonalgebraic tangent coefficient q/x^2 is y/x.
theorem tangentCoefficient_is_logRatio
    (x y q : K) (hx : x ≠ 0) (hq : q = x * y) :
    q / x ^ 2 = y / x := by
  rw [hq]
  field_simp

end ReciprocalTrajectory
