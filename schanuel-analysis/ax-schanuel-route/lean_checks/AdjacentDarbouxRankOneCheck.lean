import Mathlib.Tactic.Ring

/-!
Lean audit of the entrywise polynomial identity in Note 1764.

For `P = [[p,q],[r,u]]`, `delta = det P`, and
`Qhat(z) = P * diag(z,z-1) * adj(P)`, the four theorems below are exactly
the entries of

`Qhat(z)^T J Qhat(z+1)
  = delta^2 z^2 J + delta (adj(P)^T e₂)(e₁^T adj(P))`.

Only the commutative-ring identity is formalized here.  Pivot
invertibility and ECT positivity are separate analytic statements.
-/

namespace AdjacentDarbouxRankOneCheck

section

variable {R : Type*} [CommRing R]
variable (p q r u z : R)

private def delta : R := p * u - q * r
private def a0 : R := delta p q r u * z + q * r
private def b0 : R := -p * q
private def c0 : R := r * u
private def d0 : R := delta p q r u * z - p * u
private def a1 : R := delta p q r u * (z + 1) + q * r
private def b1 : R := -p * q
private def c1 : R := r * u
private def d1 : R := delta p q r u * (z + 1) - p * u

theorem rank_one_entry_11 :
    a0 p q r u z * c1 p q r u z - c0 p q r u z * a1 p q r u z
      = -delta p q r u * r * u := by
  simp only [a0, c0, a1, c1, delta]
  ring

theorem rank_one_entry_12 :
    a0 p q r u z * d1 p q r u z - c0 p q r u z * b1 p q r u z
      = (delta p q r u)^2 * z^2 + delta p q r u * r * q := by
  simp only [a0, c0, d1, b1, delta]
  ring

theorem rank_one_entry_21 :
    b0 p q r u z * c1 p q r u z - d0 p q r u z * a1 p q r u z
      = -(delta p q r u)^2 * z^2 + delta p q r u * p * u := by
  simp only [b0, c1, d0, a1, delta]
  ring

theorem rank_one_entry_22 :
    b0 p q r u z * d1 p q r u z - d0 p q r u z * b1 p q r u z
      = -delta p q r u * p * q := by
  simp only [b0, d1, d0, b1, delta]
  ring

theorem fraction_free_determinant :
    a0 p q r u z * d0 p q r u z - b0 p q r u z * c0 p q r u z
      = (delta p q r u)^2 * z * (z - 1) := by
  simp only [a0, d0, b0, c0, delta]
  ring

end

end AdjacentDarbouxRankOneCheck
