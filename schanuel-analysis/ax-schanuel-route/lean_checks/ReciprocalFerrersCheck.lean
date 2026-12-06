import Mathlib.Tactic.Ring

section ReciprocalFerrers

variable {K : Type*} [CommRing K]

def reciprocalP5 (a b r : K) : K :=
  a ^ 4 * r ^ 8 + 3 * a ^ 3 * b * r ^ 6 + 6 * a ^ 3 * r ^ 7
    + a ^ 2 * b ^ 2 * r ^ 4 + 12 * a ^ 2 * b * r ^ 5
    + 12 * a ^ 2 * r ^ 6 - 3 * a * b ^ 3 * r ^ 2
    - 2 * b ^ 4 - 6 * b ^ 3 * r

def reciprocalQ5 (a b r : K) : K :=
  a ^ 4 * (r ^ 7 + r ^ 6 + r ^ 5 + r ^ 4 + r ^ 3 + r ^ 2 + r + 1)
    + 3 * a ^ 3 * b * (r ^ 5 + r ^ 4 + r ^ 3 + r ^ 2 + r + 1)
    + 6 * a ^ 3 * (r ^ 6 + r ^ 5 + r ^ 4 + r ^ 3 + r ^ 2 + r + 1)
    + a ^ 2 * b ^ 2 * (r ^ 3 + r ^ 2 + r + 1)
    + 12 * a ^ 2 * b * (r ^ 4 + r ^ 3 + r ^ 2 + r + 1)
    + 12 * a ^ 2 * (r ^ 5 + r ^ 4 + r ^ 3 + r ^ 2 + r + 1)
    - 3 * a * b ^ 3 * (r + 1) - 6 * b ^ 3

theorem reciprocalP5_difference (a b r : K) :
    reciprocalP5 a b r - reciprocalP5 a b 1
      = (r - 1) * reciprocalQ5 a b r := by
  simp [reciprocalP5, reciprocalQ5]
  ring

-- The full Wronskian's only sign-changing displayed factor.
theorem turningFactor_identity (a b r : K) :
    a * r ^ 2 - b = -(b - a * r ^ 2) := by
  ring

end ReciprocalFerrers
