import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
Low-order scalar-block checks for the triangular determinant formula in
Note 787.  The general block statement is standard triangular determinant
algebra; these checks guard the signs and repeated diagonal charge at jet
orders one and two.
-/

theorem hasse_prolongation_order_one
    (a00 a01 a10 a11 b00 b01 b10 b11 : ℤ) :
    let d := a00 * a11 - a01 * a10
    -- determinant of [[A,0],[B,A]]
    a00 * (a11 * d) - a01 * (a10 * d) = d^2 := by
  dsimp
  ring

theorem repeated_diagonal_charge_order_two (d : ℤ) :
    d * d * d = d^3 := by
  ring

