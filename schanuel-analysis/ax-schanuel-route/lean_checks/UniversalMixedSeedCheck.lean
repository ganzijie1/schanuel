import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring

/-!
  Formal ring checks for the universal four-term mixed chain.
  These identities are the generating-function core of Note 1165.
-/

theorem universal_seed_identity (x : ℚ) :
    -2 - 2*x*(2+x) + (2+x)*(1+x) + x*(1+x) = 0 := by
  ring

theorem universal_first_lift_identity (x : ℚ) :
    -4 - 4*x*(2+x) - 2*(2+x)*(1+x)
      - (5/2 : ℚ)*x*(2+x)^2*(1+x)
      + 2*(2+x)^2*(1+x)^2
      = -(1/2 : ℚ)*x^3*(1+x) := by
  ring

theorem universal_second_lift_identity (x : ℚ) :
    - (16/3 : ℚ) - (16/3 : ℚ)*x*(2+x) - 8*(2+x)*(1+x)
      - (49/6 : ℚ)*x*(2+x)^2*(1+x)
      + 3*(2+x)^2*(1+x)^2
      - (4/3 : ℚ)*x*(2+x)^3*(1+x)^2
      + (7/6 : ℚ)*(2+x)^3*(1+x)^3
      = -(1/6 : ℚ)*x^5*(1+x) := by
  ring
