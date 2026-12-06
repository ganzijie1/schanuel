#!/usr/bin/env python3
"""Finite exact audits for Note 1687.

This checks algebra and counting only.  It does not claim the missing
family-specific transcendence estimate.
"""

from fractions import Fraction
from itertools import product
import sympy as sp


def check_common_denominator_reduction():
    X = sp.symbols("X")
    R1 = (X + 1) / (X - 1)
    R2 = (X**2 + 1) / (X + 2)
    u1 = 2 * X**2 - 3
    u2 = X - 5
    D = (X - 1) * (X + 2)
    G = sp.cancel(D * (u1 * R1 + u2 * R2))
    assert sp.denom(sp.cancel(G)) == 1
    assert sp.expand(G - (u1 * (X + 1) * (X + 2)
                          + u2 * (X**2 + 1) * (X - 1))) == 0


def check_finite_pigeonhole():
    # Rational x is used only to check the finite counting inequality.
    # For transcendental x, distinct coefficient tuples have distinct values.
    x = Fraction(3, 2)
    for degree, height in [(2, 3), (3, 2), (4, 3)]:
        values = []
        for coeffs in product(range(height + 1), repeat=degree + 1):
            value = sum(Fraction(a) * x**j for j, a in enumerate(coeffs))
            values.append((value, coeffs))
        values.sort()
        # Remove collisions caused by the rational test specialization.
        distinct = []
        for item in values:
            if not distinct or item[0] != distinct[-1][0]:
                distinct.append(item)
        min_gap = min(distinct[i + 1][0] - distinct[i][0]
                      for i in range(len(distinct) - 1))
        interval = Fraction(height) * sum(x**j for j in range(degree + 1))
        # The average-gap principle with the actually distinct test values.
        assert min_gap <= interval / (len(distinct) - 1)
        # The formal transcendental count is (H+1)^(q+1), as used in the note.
        assert (height + 1) ** (degree + 1) == len(values)


def check_unrestricted_parameter_failure():
    # If q > 2C and log H dominates q^2 log(q+2), the Dirichlet lower
    # exponent q log H beats C(log H + q^2 log(q+2)), ignoring lower-order
    # O_x(q), which can be absorbed by increasing log H.
    import math
    for C in [1, 3, 10, 50]:
        q = 2 * C + 2
        logH = 100 * C * q * q * math.log(q + 2)
        lhs = q * logH
        rhs = C * (logH + q * q * math.log(q + 2))
        assert lhs > 2 * rhs


def check_liouville_truncations():
    # q_m=10^(m!), and every later term is bounded by twice the first tail
    # term.  Verify exact truncation integrality and the exponent identity.
    import math
    for m in range(2, 7):
        qm = 10 ** math.factorial(m)
        partial = sum(Fraction(1, 10 ** math.factorial(n))
                      for n in range(1, m + 1))
        pm = qm * partial
        assert pm.denominator == 1
        first_tail = Fraction(1, 10 ** math.factorial(m + 1))
        assert first_tail == Fraction(1, qm ** (m + 1))
        # The next two terms already obey the claimed geometric domination;
        # all subsequent factorial gaps are still larger.
        tail3 = sum(Fraction(1, 10 ** math.factorial(n))
                    for n in range(m + 1, m + 4))
        assert tail3 < 2 * first_tail


def main():
    check_common_denominator_reduction()
    check_finite_pigeonhole()
    check_unrestricted_parameter_failure()
    check_liouville_truncations()
    print("Pluecker linear-form circularity audit: all checks passed")


if __name__ == "__main__":
    main()
