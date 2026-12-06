from fractions import Fraction
from math import exp, log


def tail(rho: Fraction, n: int, terms: int = 200) -> Fraction:
    return sum((rho**j) / j for j in range(n + 1, terms + 1))


# (2.1): the maximum branch beats A iff both branches beat A.
for A in (0.1, 1.0, 7.0):
    for gamma in (0.05, 2.0, 20.0):
        for psi in (0.03, 3.0, 30.0):
            lhs = A + max(-gamma, -psi)
            assert (lhs < 0) == (gamma > A and psi > A)

# (5.1): exact rational partial tails satisfy the geometric upper bound.
for rho in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)):
    for n in (1, 2, 5, 10, 30):
        partial = tail(rho, n)
        upper = rho ** (n + 1) / ((n + 1) * (1 - rho))
        assert 0 < partial < upper

# Exponential-over-polynomial collision supply in (3.1) diverges.
varrho = 1.07
degree = 4
vals = [varrho**m / ((m + 1) ** degree) for m in (100, 500, 2000, 5000)]
assert vals[-1] > 10**50 * vals[0]

# A strict normalized surplus forces an integer norm below one.
delta = 0.01
for scale in (1000, 10000, 100000):
    assert exp(-delta * scale) < 1

print("note2246 two-branch norm budget, tail bound, and collision supply verified")
