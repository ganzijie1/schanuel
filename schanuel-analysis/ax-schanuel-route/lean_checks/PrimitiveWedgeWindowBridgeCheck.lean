import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Linear index identities for the wedge-to-Popov window bridge. -/

namespace PrimitiveWedgeWindowBridge

theorem target_window_identity (s r t : Int) :
    let B := s * s + 3 * s + 1
    let alpha0 := -(s - 2) * (s + 1)
    let T := 4 * s + 2
    T + t - (alpha0 + r) = B - 1 - r + t := by
  dsimp
  ring

theorem old_minimum_degree_bound
    (s r j a : Int)
    (ha : a <= 2 * s - 2 * j - 3) :
    2 * (2 * s + 2 + r - j - a) + a >=
      2 * s + 7 + 2 * r := by
  omega

theorem current_minimum_degree_bound
    (s r b : Int)
    (hb : b <= 2 * s - 3) :
    2 * (2 * s + 2 + r - b) + b >=
      2 * s + 7 + 2 * r := by
  omega

theorem past_terminal_window
    (s r : Int) (hr : 2 * s - 4 <= r) :
    4 * s + 2 + r < 2 * s + 7 + 2 * r := by
  omega

end PrimitiveWedgeWindowBridge
