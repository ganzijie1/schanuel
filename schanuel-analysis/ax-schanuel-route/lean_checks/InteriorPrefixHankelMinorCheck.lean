import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Index arithmetic for the explicit prefix Hankel minor of Note 1236. -/

namespace InteriorPrefixHankelMinor

theorem dimension_split (s : Int) :
    (2 * s + 1) + s * (s + 1) = s * s + 3 * s + 1 := by
  ring

theorem selected_radial_row_is_valid
    (s u : Int) (hs : 2 <= s)
    (hu0 : 0 <= u) (hu1 : u < s * (s + 1)) :
    0 <= 2 * s + 1 + u ∧
      2 * s + 1 + u < s * s + 3 * s + 1 := by
  constructor
  · omega
  · calc
      2 * s + 1 + u < 2 * s + 1 + s * (s + 1) := by omega
      _ = s * s + 3 * s + 1 := by ring

theorem selected_degree_bounds
    (s b : Int) (hs : 2 <= s) (hb0 : 0 <= b)
    (hb1 : b < 2 * s - 2) :
    4 * s + 2 <= 2 * (2 * s + 1) + b ∧
      2 * (2 * s + 1) + b <= 6 * s - 1 ∧
      2 * (2 * s + 1) + b <= 2 * s * (s + 2) + 1 := by
  constructor
  · omega
  constructor
  · omega
  · have hp : 0 <= s * (s - 1) :=
      Int.mul_nonneg (by omega) (by omega)
    have hd :
        (2 * s * (s + 2) + 1) - (6 * s - 1) =
          2 * (s * (s - 1) + 1) := by
      ring
    omega

theorem selected_level_identity (s u b up a : Int) :
    let D := 2 * s + 1
    let alpha := D - u + b
    let lambda := up - a
    alpha + lambda = D + (up - u) + (b - a) := by
  dsimp
  ring

theorem selected_pascal_index_identity (u b up a : Int) :
    (2 * (2 * s + 1) + b) -
        (2 * ((2 * s + 1 - u + b) + (up - a)) + a) =
      (2 * u - b) - (2 * up - a) := by
  ring

theorem diagonal_level_identity
    (s u b up a : Int)
    (hh : 2 * u - b = 2 * up - a) :
    2 * s + 1 + (up - u) + (b - a) = 2 * s + 1 + u - up := by
  omega

theorem same_chain_source_span
    (s u b up a : Int)
    (hb0 : 0 <= b) (hb1 : b < 2 * s - 2)
    (ha0 : 0 <= a) (ha1 : a < 2 * s - 2)
    (hh : 2 * u - b = 2 * up - a) :
    u - up <= s - 2 ∧ up - u <= s - 2 := by
  constructor <;> omega

theorem hankel_offset_positive
    (s span : Int) (hspan : span <= s - 2) :
    s + 3 <= 2 * s + 1 - span := by
  omega

end InteriorPrefixHankelMinor
