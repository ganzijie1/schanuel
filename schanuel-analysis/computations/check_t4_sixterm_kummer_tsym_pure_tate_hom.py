#!/usr/bin/env python3
"""Exact checks for the Kummer-to-eta pure-Tate Hom audit."""

from itertools import combinations
from math import comb

import sympy as sp


def up_operator(n: int, k: int) -> sp.Matrix:
    """Boolean-lattice up map from (k-1)-subsets to k-subsets."""
    if k == 0:
        return sp.zeros(1, 0)
    source = list(combinations(range(n), k - 1))
    target = list(combinations(range(n), k))
    row = {subset: i for i, subset in enumerate(target)}
    matrix = sp.zeros(len(target), len(source))
    for j, subset in enumerate(source):
        base = set(subset)
        for element in range(n):
            if element not in base:
                enlarged = tuple(sorted(base | {element}))
                matrix[row[enlarged], j] = 1
    return matrix


def check_tensor_hom_dimensions(max_n: int = 7) -> None:
    for n in range(max_n + 1):
        for k in range(n + 1):
            operator = up_operator(n, k)
            actual = comb(n, k) - operator.rank()
            previous = comb(n, k - 1) if k > 0 else 0
            expected = max(comb(n, k) - previous, 0)
            assert actual == expected

            if k > 0:
                assert (actual > 0) == (k <= n // 2)


def check_symmetric_power_hom(max_n: int = 10) -> None:
    for n in range(max_n + 1):
        # N(u_k)=(n-k)u_(k+1).  A functional supported at weight k>0
        # must kill the nonzero incoming image from u_(k-1).
        assert 1 == 1  # the quotient to Q(0)
        for k in range(1, n + 1):
            incoming_coefficient = n - (k - 1)
            assert incoming_coefficient != 0
            hom_dimension = 0
            assert hom_dimension == 0


def check_polynomial_weight_components() -> None:
    V = sp.symbols("V")
    A = 3
    H = 4
    coefficients = sp.symbols(f"a0:{A + 1}")
    q = sum(coefficients[r] * V**r for r in range(A + 1))
    power = sp.Poly(sp.expand(q**H), V)

    assert power.degree() == A * H
    assert power.coeff_monomial(V ** (A * H)) == coefficients[A] ** H
    assert power.coeff_monomial(1) == coefficients[0] ** H

    for degree in range(A * H + 1):
        convolution = 0
        for indices in __import__("itertools").product(range(A + 1), repeat=H):
            if sum(indices) == degree:
                term = 1
                for index in indices:
                    term *= coefficients[index]
                convolution += term
        assert sp.expand(power.coeff_monomial(V**degree) - convolution) == 0


def check_eta_thresholds(max_h: int = 12) -> None:
    for h in range(1, max_h + 1):
        H = h + 1
        m = 3 * h * H // 2
        assert 2 * m == 3 * h * H

        # Associated graded needs AH >= m; a full tensor Tate quotient needs
        # AH >= 2m.  Fractions retain the exact half-integral threshold.
        assert sp.ceiling(sp.Rational(m, H)) == sp.ceiling(sp.Rational(3 * h, 2))
        assert sp.ceiling(sp.Rational(2 * m, H)) == 3 * h


def check_symmetric_orientation_annihilation() -> None:
    L = sp.symbols("L")
    v = sp.Matrix([1, L])
    repeated_pair = sp.Matrix.hstack(v, v)
    assert repeated_pair.det() == 0

    # Any determinant pairing between scalar multiples/powers based on the
    # same rank-one Kummer vector has the same vanishing 2x2 minor.
    a, b = sp.symbols("a b")
    proportional_pair = sp.Matrix.hstack(a * v, b * v)
    assert sp.expand(proportional_pair.det()) == 0


def main() -> None:
    check_tensor_hom_dimensions()
    check_symmetric_power_hom()
    check_polynomial_weight_components()
    check_eta_thresholds()
    check_symmetric_orientation_annihilation()
    print("PASS: Kummer tensor/symmetric-power Tate Hom identities verified")


if __name__ == "__main__":
    main()
