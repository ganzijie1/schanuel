import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Chain-label identities for the missing-chart high-tail matrix. -/

namespace MissingHighTailLabel

theorem requested_degree_identity
    (D q H lambda : Int) :
    let d := 2 * q - (D - 1) - H
    let alpha := d - q
    let level := alpha + lambda
    d - 2 * level = (D - 1) + H - 2 * lambda := by
  dsimp
  ring

theorem label_difference_identity
    (D H lambda j : Int) :
    ((D - 1) + H - 2 * lambda) - ((D - 1) + j) =
      H - (2 * lambda + j) := by
  ring

theorem diagonal_factorial_level
    (D q H lambda : Int) :
    let d := 2 * q - (D - 1) - H
    let alpha := d - q
    alpha + lambda = q - (D - 1) - H + lambda := by
  dsimp
  ring

theorem slope_intervals_are_translates
    (D U m lambda : Int) :
    (m + 1 - D <= lambda ∧ lambda <= U + m + 1 - D) ↔
      (m + 2 - D <= lambda + 1 ∧
        lambda + 1 <= U + m + 2 - D) := by
  omega

end MissingHighTailLabel
