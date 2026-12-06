#!/usr/bin/env python3
"""Check the algebraic ledgers in Note 1661."""

from fractions import Fraction


def derivative_terms(a, t):
    """Return (r, binomial(t,r)*(a)_r) in the Leibniz formula."""
    out = []
    falling = 1
    for r in range(min(a, t) + 1):
        if r:
            falling *= a - r + 1
        # exact integer binomial
        num = 1
        den = 1
        for q in range(1, r + 1):
            num *= t - q + 1
            den *= q
        out.append((r, (num // den) * falling))
    return out


for a in range(7):
    for t in range(9):
        terms = derivative_terms(a, t)
        assert len(terms) == min(a, t) + 1
        assert all(isinstance(coef, int) and coef > 0 for _, coef in terms)

# Dimension and optimized-radius ledgers for representative anisotropic data.
for A, I, J, S in [(5, 11, 1, 2), (7, 9, 3, 2), (12, 20, 2, 3)]:
    N = A * I * J
    T = (N - 1) // S
    assert S * T < N
    W = I + J
    R = Fraction(S * T - A, W)
    assert R > 0
    E = A + S * J
    assert E >= A and E >= S * J

# Bounded A,J and growing I keep N/W bounded: no growing Schwarz radius.
for I in [10, 100, 1000, 10000]:
    A, J, S = 3, 1, 2
    N = A * I * J
    T = (N - 1) // S
    ratio = Fraction(S * T, I + J)
    assert ratio < A * J + 1

# With J fixed and A growing, the norm degree grows at least linearly in A,
# so its cubic measure multiplier is unbounded.
previous = 0
for A in [2, 4, 8, 16, 32]:
    E = A + 2
    multiplier = E**3
    assert multiplier > previous
    previous = multiplier

print("anisotropic relative Schneider--Lang ledger: PASS")
