import Mathlib.Data.Nat.Basic

/-!
The coefficient-level identity behind finite radial translation.

`sourceShiftCoeff c B Q u` is the coefficient of the old source variable
`x u` after shifting source indices by two inside a finite window of width
`B`.  `targetShiftCoeff c Q u` is the same coefficient after shifting the
target row by two.  Causality is built into the Toeplitz convention: a
coefficient is zero unless the source index is at most the target index.
-/

section FiniteToeplitzTranslation

variable {R : Type*} [Zero R]

def sourceShiftCoeff (c : ℕ → R) (B Q u : ℕ) : R :=
  if u + 2 < B then
    if u + 2 ≤ Q then c (Q - (u + 2)) else 0
  else 0

def targetShiftCoeff (c : ℕ → R) (Q u : ℕ) : R :=
  if 2 ≤ Q then
    if u ≤ Q - 2 then c ((Q - 2) - u) else 0
  else 0

theorem finite_toeplitz_translation_coeff
    (c : ℕ → R) (B Q u : ℕ) (hQ : Q < B) :
    sourceShiftCoeff c B Q u = targetShiftCoeff c Q u := by
  unfold sourceShiftCoeff targetShiftCoeff
  by_cases hQ2 : 2 ≤ Q
  · by_cases huB : u + 2 < B
    · by_cases huQ : u + 2 ≤ Q
      · have hu : u ≤ Q - 2 := by omega
        simp [hQ2, huB, huQ, hu]
        congr 1
        omega
      · have hu : ¬u ≤ Q - 2 := by omega
        simp [hQ2, huB, huQ, hu]
    · have hu : ¬u ≤ Q - 2 := by omega
      simp [hQ2, huB, hu]
  · have huQ : ¬u + 2 ≤ Q := by omega
    simp [hQ2, huQ]

end FiniteToeplitzTranslation
