import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
The two identities below are the coefficient-elimination step in Note 772.
They show that two centre contractions recover both channels up to the
cofactor determinant.  The DVR Smith-form statement is not formalized here.
-/

theorem recover_first_channel
    (a11 a12 a21 a22 u v : ℤ) :
    a22 * (a11 * u + a12 * v) - a12 * (a21 * u + a22 * v)
      = (a11 * a22 - a12 * a21) * u := by
  ring

theorem recover_second_channel
    (a11 a12 a21 a22 u v : ℤ) :
    -a21 * (a11 * u + a12 * v) + a11 * (a21 * u + a22 * v)
      = (a11 * a22 - a12 * a21) * v := by
  ring

