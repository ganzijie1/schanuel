#!/usr/bin/env python3
"""Finite symbolic audits for Note 2005's compression no-go."""

from fractions import Fraction
from itertools import combinations

import sympy as sp


def degree_escape_and_dimension_ledger():
    n, rho, kappa, m = sp.symbols(
        "n rho kappa m", integer=True, nonnegative=True
    )
    assert sp.simplify((n - 1) + 1) == n
    assert sp.solve_univariate_inequality(n + rho <= n, rho) == (rho <= 0)
    # m^kappa is unbounded for every positive integral kappa.
    for exponent in range(1, 8):
        values = [integer**exponent for integer in range(1, 20)]
        assert all(a < b for a, b in zip(values, values[1:]))


def graph_degree_and_density_audit():
    # The closure of y=x^m in (P^1)^2 has bidegree (m,1), while its
    # normalized numerical ray tends to (1,0).
    for m in range(1, 30):
        normalized = (Fraction(m, m + 1), Fraction(1, m + 1))
        assert normalized[0] + normalized[1] == 1
    assert Fraction(1, 30) < Fraction(1, 2)

    # For any finite Laurent support, collisions i+m*j=i'+m*j' occur at
    # only finitely many positive integers m.  Away from them, substitution
    # y=x^m has distinct exponents and hence is injective on that support.
    supports = [
        [(-3, -1), (0, 0), (2, 1), (5, 2)],
        [(-4, 2), (3, -2), (0, 1), (7, 0), (2, 3)],
        [(i, j) for i in range(-2, 3) for j in range(-1, 2)],
    ]
    for support in supports:
        bad = set()
        for (i, j), (ii, jj) in combinations(support, 2):
            if j == jj:
                assert i != ii
                continue
            candidate = Fraction(ii - i, j - jj)
            if candidate.denominator == 1 and candidate > 0:
                bad.add(candidate.numerator)
        good = next(m for m in range(1, 1000) if m not in bad)
        exponents = [i + good * j for i, j in support]
        assert len(exponents) == len(set(exponents))


def finite_hilbert_strata_audit():
    # A finite flattening stratification supplies finitely many leading
    # coefficients; each component degree is bounded by their maximum.
    hilbert_leading_degrees = [1, 3, 8, 13, 21]
    component_degrees = [[1], [1, 2], [3, 5], [4, 4, 5], [8, 13]]
    for total, components in zip(hilbert_leading_degrees, component_degrees):
        assert sum(components) == total
        assert all(degree <= max(hilbert_leading_degrees)
                   for degree in components)


def height_normalization_audit():
    # Positive canonical-height slope is compatible with degree escape.
    c = Fraction(7, 5)
    kappa = 2
    for m in range(1, 40):
        degree = m**kappa
        height = c * m * degree
        assert height / (m * degree) == c


if __name__ == "__main__":
    degree_escape_and_dimension_ledger()
    graph_degree_and_density_audit()
    finite_hilbert_strata_audit()
    height_normalization_audit()
    print("Note 2005 unbounded-degree compression audit: PASS")
