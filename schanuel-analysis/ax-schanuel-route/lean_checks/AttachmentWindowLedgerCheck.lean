import Mathlib.Tactic.Ring

/-! Arithmetic ledger for Note 1202.

The mathematical attachment theorem is not formalized here.  These lemmas
only certify the parity formulas locating its conjectural terminal window.
-/

namespace AttachmentWindowLedger

def cutoff (s : ℤ) : ℤ := s^2 + 3*s + 1
def windowStart (s : ℤ) : ℤ := s^2 - 2*s + 2

theorem even_first_degree (k : ℤ) :
    ((2*k)^2 + 3*(2*k) + 1) - 7*k = 4*k^2 - k + 1 := by
  ring

theorem even_window_length (k : ℤ) :
    (4*k^2 - k + 1) - (3*k - 1) = windowStart (2*k) := by
  simp [windowStart]
  ring

theorem even_wall_distance (k : ℤ) :
    cutoff (2*k) - windowStart (2*k) = 5*(2*k) - 1 := by
  simp [cutoff, windowStart]
  ring

theorem odd_first_degree (k : ℤ) :
    ((2*k+1)^2 + 3*(2*k+1) + 1) - (7*k+3) =
      4*k^2 + 3*k + 2 := by
  ring

theorem odd_window_length (k : ℤ) :
    (4*k^2 + 3*k + 2) - (3*k + 1) = windowStart (2*k+1) := by
  simp [windowStart]
  ring

theorem odd_wall_distance (k : ℤ) :
    cutoff (2*k+1) - windowStart (2*k+1) = 5*(2*k+1) - 1 := by
  simp [cutoff, windowStart]
  ring

end AttachmentWindowLedger
