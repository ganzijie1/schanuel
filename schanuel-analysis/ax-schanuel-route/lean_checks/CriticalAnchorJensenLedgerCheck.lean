import Lean.Elab.Tactic.Omega
import Mathlib.Data.Nat.Basic

/-! The normalized endpoint Schur block has linear *internal* order.
This file does not identify the original radial cutoff `J_s = s^2+4s+1`. -/

theorem critical_endpoint_internal_order_le_four_mul
    (L s T : ℕ) (hL : 1 ≤ L) (hs : s ≤ 2 * L - 2)
    (hT : T = 2 * L + s + 2) :
    T ≤ 4 * L := by
  omega

theorem critical_endpoint_internal_order_formula
    (L s Q T : ℕ) (hQ : Q = (2 * L + 1) + s) (hT : T = Q + 1) :
    T = 2 * L + s + 2 := by
  omega
