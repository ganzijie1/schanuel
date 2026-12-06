import Mathlib.Data.Nat.Choose.Lucas

/-! Lean checks for the exact arithmetic identities used in Note 1835. -/

namespace DividedPowerCarryCheck

def dpCoeff (a b : ℕ) : ℕ := (a + b).choose a

def mixedLeading (i j : ℕ) : ℕ := 2 ^ i * (i + j).choose i

theorem divided_power_product_coefficient (a b : ℕ) :
    dpCoeff a b = (a + b).choose a := by
  rfl

theorem mixed_leading_clears_factorials (i j : ℕ) :
    mixedLeading i j * i.factorial * j.factorial =
      2 ^ i * (i + j).factorial := by
  rw [mixedLeading, mul_assoc, mul_assoc,
    Nat.add_choose_mul_factorial_mul_factorial]

/-- The Lucas digit formula used to turn nonzero divided-power products
into a base-p digit condition. -/
theorem divided_power_lucas_digits {p n k width : ℕ} [Fact p.Prime]
    (hn : n < p ^ width) (hk : k < p ^ width) :
    n.choose k ≡
      ∏ r ∈ Finset.range width, (n / p ^ r % p).choose (k / p ^ r % p)
      [MOD p] := by
  exact Choose.lucas_theorem_nat hn hk

end DividedPowerCarryCheck
