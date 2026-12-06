import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Closed source/target labels for the two newborn terminal blocks. -/

namespace NewbornTerminalLabelCheck

def sourceLabel (s k : ℤ) : ℤ := 2 * s^2 - 2 * s + 2 + 2 * k
def sourceDegree (s k : ℤ) : ℤ := s^2 + 3 + k
def targetLabel (s k : ℤ) : ℤ := 2 * s^2 + 1 + k

theorem source_label_from_degree (s k : ℤ) :
    2 * sourceDegree s k - 2 * s - 4 = sourceLabel s k := by
  simp [sourceDegree, sourceLabel]
  ring

theorem first_gap (s k : ℤ) :
    targetLabel s k - sourceLabel s k = 2 * s - 1 - k := by
  simp [targetLabel, sourceLabel]
  ring

theorem second_gap (s k : ℤ) :
    (targetLabel s k + 1) - (sourceLabel s k + 2) =
      2 * s - 2 - k := by
  simp [targetLabel, sourceLabel]
  ring

theorem adjacent_newborn_sources (s : ℤ) :
    sourceLabel s 0 + 2 = sourceLabel s 1 := by
  simp [sourceLabel]

theorem adjacent_newborn_targets (s : ℤ) :
    targetLabel s 0 + 1 = targetLabel s 1 := by
  simp [targetLabel]

end NewbornTerminalLabelCheck
