import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Label identities for the interior/missing Schur filtration. -/

namespace SchurFiltrationLabel

theorem level_identity (L q d lambda Hrow : Int)
    (hrow : Hrow = 2 * q - L - d) :
    d - q + lambda = q - L - Hrow + lambda := by
  rw [hrow]
  ring

theorem requested_degree_identity (L q d lambda Hrow : Int)
    (hrow : Hrow = 2 * q - L - d) :
    d - 2 * (d - q + lambda) = L + Hrow - 2 * lambda := by
  rw [hrow]
  ring

theorem label_gap_identity
    (L Hrow lambda mu : Int) :
    (L + Hrow - 2 * lambda) - mu =
      Hrow - (2 * lambda + mu - L) := by
  ring

theorem interior_column_label (s u a : Int) :
    2 * (u - a) + a - 2 * s = 2 * u - a - 2 * s := by
  ring

theorem selected_interior_row_label (s u b : Int) :
    let D := 2 * s + 1
    2 * (D + u) - 2 * s - (2 * D + b) = 2 * u - b - 2 * s := by
  dsimp
  ring

end SchurFiltrationLabel
