import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic identities for the even-order multilevel lift of Note 1247. -/

namespace EvenMultilevelLift

theorem lift_identities
    (a h delta H q d : Int)
    (hH : H = 8 * a^2 + 10 * a + 2 - h)
    (hd : d = 12 * a + 12 - delta)
    (hrow : d = 2 * q - (4 * a + 4) - H) :
    let H' := H + delta + h
    let q' := q + delta + h
    let d' := 2 * q' - (4 * a + 4) - H'
    H' = 8 * a^2 + 10 * a + 2 + delta ∧
    d' = 12 * a + 12 + h := by
  dsimp
  constructor
  · rw [hH]
    ring
  · rw [hrow] at hd
    omega

theorem factorial_slack_invariant
    (s H q lambda shift : Int) :
    (q + shift) - (2 * s + (H + shift) - lambda + 1) =
      q - (2 * s + H - lambda + 1) := by
  ring

theorem lifted_q_upper_bound
    (a h delta H q d : Int) (ha : 0 ≤ a)
    (hhd : h + delta ≤ 2 * a)
    (hH : H = 8 * a^2 + 10 * a + 2 - h)
    (hd : d = 12 * a + 12 - delta)
    (hrow : d = 2 * q - (4 * a + 4) - H) :
    q + delta + h ≤ 4 * a^2 + 14 * a + 9 := by
  rw [hH] at hrow
  rw [hd] at hrow
  omega

theorem lifted_degree_range
    (a h : Int) (ha : 0 ≤ a) (hh : 0 ≤ h) (hha : h ≤ 2 * a - 1) :
    12 * a + 12 ≤ 12 * a + 12 + h ∧
    12 * a + 12 + h ≤ 8 * a^2 + 24 * a + 17 := by
  constructor
  · omega
  have hs : 0 ≤ a^2 := sq_nonneg a
  omega

end EvenMultilevelLift
