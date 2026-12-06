import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Ledger placing the smaller wall relative to the base-page Smith chains. -/

def sourceWall (s : ℤ) : ℤ := s * s + 3 * s + 1

def interiorLength (s : ℤ) : ℤ := s * (s + 1)

theorem smaller_wall_before_interior_terminal (s : ℤ) :
    sourceWall (s - 1) = interiorLength s - 1 := by
  simp [sourceWall, interiorLength]
  ring

theorem larger_wall_after_interior_terminal (s : ℤ) :
    sourceWall s = interiorLength s + 2 * s + 1 := by
  simp [sourceWall, interiorLength]
  ring

theorem odd_attachment_saturates_before_smaller_wall
    (s L : ℤ) (hs : 2 ≤ s) (hL : 2 * L = 2 * s * s - s + 3) :
    L ≤ interiorLength s - 1 := by
  have h : 5 ≤ 3 * s := by linarith
  simp [interiorLength]
  linarith

theorem even_attachment_saturates_before_smaller_wall
    (s Lmax : ℤ) (hs : 2 ≤ s)
    (hL : 2 * Lmax = 2 * s * s - s + 4) :
    Lmax ≤ interiorLength s - 1 := by
  have h : 6 ≤ 3 * s := by linarith
  simp [interiorLength]
  linarith

theorem peeling_state_count (s : ℤ) :
    2 * s + (2 * s - 2) = 4 * s - 2 := by ring

