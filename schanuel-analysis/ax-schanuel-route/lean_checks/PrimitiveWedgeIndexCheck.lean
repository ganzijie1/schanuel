import Mathlib.Data.Int.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Ring

/-! Linear index identities behind Note 1221.

This file proves the all-order row-bound and witness arithmetic.  The
factorial divisibility is then an elementary consequence on paper; the
unimodular determinant is not formalized here.
-/

namespace PrimitiveWedgeIndex

theorem level_le_sloping
    (s r t j a : ℤ)
    (hj : j ≤ s - 2)
    (hk : 2 * r + 2 ≤ a + 2 * j + t) :
    2 * s + 2 + r - j - a ≤ 3 * s - 2 - r + t := by
  omega

theorem level_le_parity
    (s r p eps j a : ℤ)
    (ha : 0 ≤ a) (he0 : 0 ≤ eps) (he1 : eps ≤ 1)
    (hk : 2 * r + 2 ≤ a + 2 * j + (2 * p + eps)) :
    2 * s + 2 + r - j - a ≤ 2 * s + 1 + p := by
  omega

theorem content_le_sloping_gap
    (s r t j a h : ℤ)
    (hh : h ≤ s - j - 2)
    (hk : 2 * r + 2 ≤ a + 2 * j + t) :
    (2 * s + 2 + r - j - a) + h ≤ 3 * s - 2 - r + t := by
  omega

theorem content_le_parity_gap
    (s r p eps j q delta h : ℤ)
    (he0 : 0 ≤ eps) (he1 : eps ≤ 1)
    (hd0 : 0 ≤ delta) (hd1 : delta ≤ 1)
    (hh : h ≤ q)
    (hk : 2 * r + 2 ≤ (2 * q + delta) + 2 * j + (2 * p + eps)) :
    (2 * s + 2 + r - j - (2 * q + delta)) + h ≤
      2 * s + 1 + p := by
  omega

theorem parity_witness
    (s r p eps : ℤ) :
    let j := r - p - eps + 1
    let a := eps
    let t := 2 * p + eps
    (2 * s + 2 + r - j - a = 2 * s + 1 + p) ∧
    (a + 2 * j - 2 * r + t - 2 = 0) := by
  dsimp
  constructor <;> ring

theorem sloping_witness
    (s r t : ℤ) :
    let j := s - 2
    let a := 2 * r - t - 2 * s + 6
    (2 * s + 2 + r - j - a = 3 * s - 2 - r + t) ∧
    (a + 2 * j - 2 * r + t - 2 = 0) := by
  dsimp
  constructor <;> ring

end PrimitiveWedgeIndex
