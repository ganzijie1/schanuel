import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! Arithmetic ledger for the terminal Schur block decomposition of Note 1257. -/

namespace BaseTerminalBlockLedgerCheck

def pairBlocks (s : ℤ) : ℤ := 2 * s - 2
def singletonBlocks (s : ℤ) : ℤ := 4 * s
def terminalSize (s : ℤ) : ℤ := 8 * s - 4
def supportSize (s : ℤ) : ℤ := 14 * s - 7

theorem pair_block_count (s : ℤ) :
    pairBlocks s = 2 * (s - 1) := by
  simp [pairBlocks]
  ring

theorem vertex_count (s : ℤ) :
    2 * pairBlocks s + singletonBlocks s = terminalSize s := by
  simp [pairBlocks, singletonBlocks, terminalSize]
  ring

theorem base_parameter_conversion (q : ℤ) :
    terminalSize (q + 1) = 4 * (2 * q + 1) := by
  simp [terminalSize]
  ring

theorem component_count (s : ℤ) :
    pairBlocks s + singletonBlocks s = 6 * s - 2 := by
  simp [pairBlocks, singletonBlocks]
  ring

theorem excess_support_over_matching (s : ℤ) :
    supportSize s - terminalSize s = 6 * s - 3 := by
  simp [supportSize, terminalSize]
  ring

end BaseTerminalBlockLedgerCheck
