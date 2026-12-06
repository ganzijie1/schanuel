import Lean.Elab.Tactic.Omega
import Mathlib.Data.Nat.Basic

/-! The arithmetic core of the one-excess-generator weight ledger. -/

namespace SchanuelRoute

theorem excessWeight_le_two_mul_cost
    (ordinary excess D : ℕ) (h : ordinary + excess ≤ D) :
    ordinary + 2 * excess ≤ 2 * D := by
  omega

theorem excessWeight_bound_sharp (D : ℕ) :
    0 + 2 * D = 2 * D ∧ 0 + D ≤ D := by
  omega

end SchanuelRoute
