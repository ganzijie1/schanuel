import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring

/-!
The identities formalized here are the rank-one blocks of the unimodular
cofactor-Hasse splitter in Note 775.
-/

theorem recover_u_from_first_hasse_jet (t u v : ℤ) :
    (t * u + v) - t * u = v := by
  ring

theorem cofactor_hasse_inverse_first (t b0 b1 : ℤ) :
    t * b1 + (b0 - t * b1) = b0 := by
  ring

theorem cofactor_hasse_block_det (t : ℤ) :
    t * 0 - 1 * 1 = -1 := by
  ring
