import Mathlib.Tactic.Ring

theorem poly_id (t : Int) :
    -(2+t)^2 + 2*(1+t)*(2+t) - (1+t)^2 + 1 = 0 := by
  ring
