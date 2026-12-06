import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Tactic.Ring

/-!
Algebraic core of the radial transport

  Z = (3*x + x^2)/2,  W = x/(2+x).

The finite-wall and unitriangular matrix statements are audited separately
by `tools/check-radial-z-transport.py`.
-/

namespace RadialZTransportCheck

/-- Eliminating `x` from `Z=(3*x+x^2)/2` and `W=x/(2+x)` gives the
quadratic equation used for the all-order coefficient recurrence. -/
theorem radial_quadratic_identity
    {K : Type*} [Field K] [CharZero K] (x Z W : K)
    (hZ : Z = (3 * x + x ^ 2) / 2)
    (hW : W = x / (2 + x))
    (hden : Ne (2 + x) 0) :
    (1 + Z) * W ^ 2 - (3 + 2 * Z) * W + Z = 0 := by
  rw [hZ, hW]
  field_simp [hden]
  ring

/-- Pure algebraic rearrangement of the coefficient equation in degree
`n >= 2`.  Here `aPrev,aNow` are consecutive coefficients of `W`, and
`convPrev,convNow` are the corresponding coefficients of `W^2`. -/
theorem radial_recurrence_step
    {R : Type*} [CommRing R]
    (aPrev aNow convPrev convNow : R)
    (hcoeff : convNow + convPrev - 3 * aNow - 2 * aPrev = 0) :
    3 * aNow = -2 * aPrev + convNow + convPrev := by
  calc
    3 * aNow = convNow + convPrev - 2 * aPrev := by
      apply eq_of_sub_eq_zero
      calc
        3 * aNow - (convNow + convPrev - 2 * aPrev) =
            -(convNow + convPrev - 3 * aNow - 2 * aPrev) := by ring
        _ = 0 := by rw [hcoeff, neg_zero]
    _ = -2 * aPrev + convNow + convPrev := by ring

end RadialZTransportCheck
