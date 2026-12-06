import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Index identities behind the raw stable-face theorem in Note 1229. -/

namespace PrimitiveWedgeRawFace

theorem low_defects
    (x y e delta : Int) :
    let g := delta - e + x - y
    let k := 2 * (x - y) + delta - e
    (g, k) = (delta - e + x - y,
              2 * (x - y) + delta - e) := by
  rfl

theorem low_forbidden
    (x y e delta : Int)
    (hx : 0 <= x) (hy : 0 <= y)
    (he0 : 0 <= e) (he1 : e <= 1)
    (hd0 : 0 <= delta) (hd1 : delta <= 1)
    (hxy : x < y) :
    delta - e + x - y < 0 ∨
      2 * (x - y) + delta - e < 0 := by
  omega

theorem high_defects
    (x y e delta : Int) :
    let g := 2 * (y - x) + delta - e
    let k := 2 * (y - x) + delta - e
    (g, k) = (2 * (y - x) + delta - e,
              2 * (y - x) + delta - e) := by
  rfl

theorem high_forbidden
    (x y e delta : Int)
    (hx : 0 <= x) (hy : 0 <= y)
    (he0 : 0 <= e) (he1 : e <= 1)
    (hd0 : 0 <= delta) (hd1 : delta <= 1)
    (hyx : y < x) :
    2 * (y - x) + delta - e < 0 := by
  omega

theorem cross_factorial_defect_negative
    (x y e delta : Int)
    (hx : 0 <= x) (hy : 0 <= y)
    (he0 : 0 <= e) (he1 : e <= 1)
    (hd0 : 0 <= delta) (hd1 : delta <= 1) :
    delta - e - 2 - 2 * x - y < 0 := by
  omega

theorem low_diagonal_defects (e delta : Int) :
    (delta - e + 0, 2 * 0 + delta - e) =
      (delta - e, delta - e) := by
  simp

theorem high_diagonal_defects (e delta : Int) :
    (2 * 0 + delta - e, 2 * 0 + delta - e) =
      (delta - e, delta - e) := by
  simp

end PrimitiveWedgeRawFace
