import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Checks the elementary reduction of Philippon's Theorem 2.11 numerical
hypothesis when the localization radius exponent is no larger than the
small-value exponent.
-/

namespace PhilipponThresholdReductionCheck

theorem radius_pow
    (R S : ℝ) (k : ℕ) (hR : 0 ≤ R) (hRS : R ≤ S) :
    R ^ (k + 1) ≤ S ^ (k + 1) := by
  gcongr

theorem threshold_reduction
    (C τ δ S R : ℝ) (k : ℕ)
    (hC : 0 ≤ C) (hτ : 0 ≤ τ) (hδ : 0 ≤ δ) (hS : 0 ≤ S)
    (hRadius : R ^ (k + 1) ≤ S ^ (k + 1))
    (hGain : 2 * C * τ * δ ^ k ≤ S) :
    C * τ * δ ^ k * (S ^ (k + 1) + R ^ (k + 1)) ≤ S ^ (k + 2) := by
  calc
    C * τ * δ ^ k * (S ^ (k + 1) + R ^ (k + 1))
        ≤ C * τ * δ ^ k * (S ^ (k + 1) + S ^ (k + 1)) := by
          gcongr
    _ = (2 * C * τ * δ ^ k) * S ^ (k + 1) := by ring
    _ ≤ S * S ^ (k + 1) := by
          gcongr
    _ = S ^ (k + 2) := by ring

end PhilipponThresholdReductionCheck
