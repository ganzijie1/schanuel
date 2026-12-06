import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

/-! Support inequalities for the unit Ferrers border in Note 1222. -/

namespace PrimitiveWedgeBorder

theorem low_low_index
    (s x y delta e : ℤ) :
    let t := 2 * (s - 3 - x) + delta
    let r := t
    let j := s - 2 - y
    let a := e
    a + 2 * j - 2 * r + t - 2 = 2 * (x - y) + e - delta := by
  dsimp
  ring

theorem low_low_support
    (x y delta e : ℤ)
    (hd0 : 0 ≤ delta) (hd1 : delta ≤ 1)
    (he0 : 0 ≤ e) (he1 : e ≤ 1)
    (hk : 0 ≤ 2 * (x - y) + e - delta) :
    y < x ∨ (y = x ∧ delta ≤ e) := by
  omega

theorem high_low_index_negative
    (x y delta e : ℤ)
    (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hd0 : 0 ≤ delta) (hd1 : delta ≤ 1)
    (he0 : 0 ≤ e) (he1 : e ≤ 1) :
    e - delta - 2 * x - 2 * y - 2 < 0 := by
  omega

theorem high_high_index
    (s x y delta e : ℤ) :
    let t := 2 * (s - 3 - x) + delta
    let r := t + 1 + 2 * x
    let j := s - 2
    let a := 2 + 2 * y + e
    a + 2 * j - 2 * r + t - 2 = 2 * (y - x) + e - delta := by
  dsimp
  ring

theorem high_high_support
    (x y delta e : ℤ)
    (hd0 : 0 ≤ delta) (hd1 : delta ≤ 1)
    (he0 : 0 ≤ e) (he1 : e ≤ 1)
    (hk : 0 ≤ 2 * (y - x) + e - delta) :
    x < y ∨ (x = y ∧ delta ≤ e) := by
  omega

theorem diagonal_index (x delta : ℤ) :
    2 * (x - x) + delta - delta = 0 := by
  ring

end PrimitiveWedgeBorder
