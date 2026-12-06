import Mathlib.Algebra.Module.Prod
import Mathlib.Algebra.Field.Basic

/-!
  Regression test for specialization at an algebraic exponential value.

  If the specialized exponential coordinate has dz = 0, then imposing the
  formal horizontal equation dz = z db with z nonzero kills db.
-/

namespace SchanuelRoute

theorem algebraic_exponential_fibre_kills_log_direction
    {K M : Type*} [Field K] [AddCommGroup M] [Module K M]
    (z : K) (db dz : M)
    (hz : z ≠ 0)
    (hdz : dz = 0)
    (horizontal : dz - z • db = 0) : db = 0 := by
  rw [hdz, zero_sub] at horizontal
  have hzdb : z • db = 0 := neg_eq_zero.mp horizontal
  simpa [smul_smul, hz] using congrArg (fun x : M => z⁻¹ • x) hzdb

end SchanuelRoute
