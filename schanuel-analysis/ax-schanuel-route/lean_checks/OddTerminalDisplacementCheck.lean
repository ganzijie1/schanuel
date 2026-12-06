import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic verification of the four odd-order terminal row formulas
from Note 1245.  All variables are integers; the hypotheses are precisely
the cell ranges in the two terminal Ferrers faces. -/

namespace OddTerminalDisplacement

def low (a t : Int) : Int := 8 * a^2 + 2 * a - t
def tailStart (a : Int) : Int := 8 * a + 6
def tailEnd (a : Int) : Int := 8 * a^2 + 16 * a + 7
def reservedEnd (a : Int) : Int := 12 * a + 6

theorem first_upper_arm
    (a t : Int) (ha : 1 ≤ a) (hat : a ≤ t) (hta : t ≤ 2 * a - 1) :
    let H := 8 * a^2 + 4 * a - 2 * t
    let q := 4 * a^2 + 10 * a + 4
    let d := 2 * q - (4 * a + 2) - H
    d = 12 * a + 6 + 2 * t ∧
    tailStart a ≤ d ∧ d ≤ tailEnd a ∧ reservedEnd a ≤ d ∧
    1 ≤ q - (4 * a + 2) - H + (4 * a^2 + 1) ∧
    1 ≤ H - low a t ∧ H - low a t ≤ 2 * a := by
  dsimp [tailStart, tailEnd, reservedEnd, low]
  have hs : 0 ≤ a^2 := sq_nonneg a
  constructor
  · ring
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor <;> omega

theorem first_lower_arm
    (a t : Int) (ha : 1 ≤ a) (ht : 0 ≤ t) (hta : t < a) :
    let H := 8 * a^2 + 2 * a + 1
    let q := 4 * a^2 + 10 * a + 4 - t
    let d := 2 * q - (4 * a + 2) - H
    d = 14 * a + 5 - 2 * t ∧
    tailStart a ≤ d ∧ d ≤ tailEnd a ∧ reservedEnd a ≤ d ∧
    1 ≤ q - (4 * a + 2) - H + (4 * a^2 + 1) ∧
    1 ≤ H - low a t ∧ H - low a t ≤ 2 * a := by
  dsimp [tailStart, tailEnd, reservedEnd, low]
  have hs : 0 ≤ a^2 := sq_nonneg a
  constructor
  · ring
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor <;> omega

theorem later_upper_arm
    (a j t : Int) (ha : 1 ≤ a) (hj : 1 ≤ j) (hja : j ≤ a)
    (hat : a - j ≤ t) (hta : t ≤ 2 * (a - j)) :
    let H := 8 * a^2 + 2 * a + 2 * j
    let q := 4 * a^2 + 11 * a + 4 - j - t
    let d := 2 * q - (4 * a + 2) - H
    d = 16 * a + 6 - 4 * j - 2 * t ∧
    tailStart a ≤ d ∧ d ≤ tailEnd a ∧ reservedEnd a ≤ d ∧
    1 ≤ q - (4 * a + 2) - H + (4 * a^2 + 1) ∧
    0 ≤ H - low a t ∧ H - low a t ≤ 2 * a := by
  dsimp [tailStart, tailEnd, reservedEnd, low]
  have hs : 0 ≤ a^2 := sq_nonneg a
  constructor
  · ring
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor <;> omega

theorem later_lower_arm
    (a j t : Int) (ha : 1 ≤ a) (hj : 1 ≤ j) (hja : j ≤ a)
    (ht : 0 ≤ t) (hta : t < a - j) :
    let H := 8 * a^2 + 2 * a + 2 * j + 1
    let q := 4 * a^2 + 10 * a + 4 - t
    let d := 2 * q - (4 * a + 2) - H
    d = 14 * a + 5 - 2 * j - 2 * t ∧
    tailStart a ≤ d ∧ d ≤ tailEnd a ∧ reservedEnd a ≤ d ∧
    1 ≤ q - (4 * a + 2) - H + (4 * a^2 + 1) ∧
    0 ≤ H - low a t ∧ H - low a t ≤ 2 * a := by
  dsimp [tailStart, tailEnd, reservedEnd, low]
  have hs : 0 ≤ a^2 := sq_nonneg a
  constructor
  · ring
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor
  · omega
  constructor <;> omega

/-! Arithmetic kernel of the descending top-row construction in Note 1246. -/

theorem effective_rank_boundary
    (a h r : Int) (hh : 0 ≤ h)
    (hr : (h < 2 * a ∧ r ≤ a) ∨ (2 * a ≤ h ∧ r ≤ 2 * a)) :
    (8 * a^2 + 2 * a - h) + 2 * r ≤
      (8 * a^2 + 2 * a) + 2 * a := by
  rcases hr with hr | hr <;> omega

theorem high_top_row_degree
    (a H r : Int)
    (hr : H + 2 * r ≤ 8 * a^2 + 4 * a) :
    let q := 4 * a^2 + 10 * a + 4 - r
    let d := 2 * q - (4 * a + 2) - H
    12 * a + 6 ≤ d := by
  dsimp
  omega

theorem low_top_row_degree
    (a H r U : Int) (ha : 0 ≤ a) (hr : r ≤ 2 * a)
    (hU : 8 * a^2 + 20 * a + 8 + H ≤ 2 * U) :
    let d := 2 * (U - r) - (4 * a + 2) - H
    12 * a + 6 ≤ d := by
  dsimp
  have hs : 0 ≤ a^2 := sq_nonneg a
  omega

theorem factorial_threshold_from_degree
    (a H lambda mu q d : Int)
    (ha : 0 ≤ a)
    (hlabel : H = 2 * lambda - 2 + mu)
    (hdegree : d = 2 * q - (4 * a + 2) - H)
    (hmu : mu ≤ 4 * a + 1)
    (hd : 12 * a + 6 ≤ d) :
    1 ≤ q - ((4 * a + 2) + H - lambda + 1) := by
  have hid :
      2 * (q - ((4 * a + 2) + H - lambda + 1)) =
        d - (4 * a + 2) - mu := by
    rw [hdegree]
    rw [hlabel]
    ring
  omega

end OddTerminalDisplacement
