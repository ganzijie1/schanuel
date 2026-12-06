import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
Degree-three exact check for the all-level Hasse translation in Note 779.
The note's theorem is proved for every degree by the binomial theorem; this
file guards the orientation and signs of the inverse translation.
-/

theorem recover_cubic_u0 (a u0 u1 u2 u3 : ℤ) :
    let h0 := u0 + a * u1 + a^2 * u2 + a^3 * u3
    let h1 := u1 + 2 * a * u2 + 3 * a^2 * u3
    let h2 := u2 + 3 * a * u3
    let h3 := u3
    h0 - a * h1 + a^2 * h2 - a^3 * h3 = u0 := by
  dsimp
  ring

theorem recover_cubic_u1 (a u1 u2 u3 : ℤ) :
    let h1 := u1 + 2 * a * u2 + 3 * a^2 * u3
    let h2 := u2 + 3 * a * u3
    let h3 := u3
    h1 - 2 * a * h2 + 3 * a^2 * h3 = u1 := by
  dsimp
  ring

theorem recover_cubic_u2 (a u2 u3 : ℤ) :
    let h2 := u2 + 3 * a * u3
    let h3 := u3
    h2 - 3 * a * h3 = u2 := by
  dsimp
  ring

