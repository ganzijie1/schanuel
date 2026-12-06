import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Counting and label identities for the terminal hook of Note 1249. -/

namespace TerminalHalfPacket

theorem quotient_dimension (s : Int) :
    2 * s * (2 * s + 1)^2 - s * (6 * s^2 + 9 * s - 1) =
      s * (2 * s^2 - s + 3) := by
  ring

theorem base_rank_decomposition (s : Int) :
    s * (4 * s^2 + 9 * s + 1) + 2 * s * (s^2 - 1) =
      s * (6 * s^2 + 9 * s - 1) := by
  ring

theorem even_parameters (r : Int) :
    let s := 2 * r
    let L := 4 * r^2 - r + 1
    let Hstar := 2 * L - 2 * s - 2
    Hstar = 8 * r^2 - 6 * r := by
  dsimp
  ring

theorem lower_hook_label (r j : Int) :
    let s := 2 * r
    let L := 4 * r^2 - r + 1
    let lambda0 := L - 2 * s + 1
    let Hstar := 2 * L - 2 * s - 2
    2 * (lambda0 + j) - 2 + (2 * s - 2) = Hstar + 2 * j := by
  dsimp
  ring

theorem upper_hook_label (r j : Int) :
    let s := 2 * r
    let L := 4 * r^2 - r + 1
    let lambda0 := L - 2 * s + 1
    let Hstar := 2 * L - 2 * s - 2
    2 * (lambda0 + j) - 2 + (2 * s - 1) = Hstar + 2 * j + 1 := by
  dsimp
  ring

theorem terminal_row_label (r i : Int) :
    let s := 2 * r
    let B := s^2 + 3 * s + 1
    let L := 4 * r^2 - r + 1
    let Hstar := 2 * L - 2 * s - 2
    2 * (B - 1) - 2 * s - (6 * s + i) = Hstar + s - i := by
  dsimp
  ring

end TerminalHalfPacket
