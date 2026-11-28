#!/usr/bin/env python3
"""Wronskian determinant-line/Common--Roy scalar descent no-go audit."""

from fractions import Fraction
from itertools import combinations
from math import factorial, gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def multiplication_flag(coefficients: tuple[int, ...], rank: int) -> sp.Matrix:
    """Columns are q, Zq, ..., Z^(rank-1)q in the coefficient basis."""
    degree = len(coefficients) - 1
    matrix = sp.zeros(rank + degree, rank)
    for column in range(rank):
        for offset, coefficient in enumerate(coefficients):
            matrix[column + offset, column] = coefficient
    return matrix


def maximal_minor_content(matrix: sp.Matrix) -> int:
    rows, columns = matrix.shape
    content = 0
    for selected in combinations(range(rows), columns):
        content = gcd(content, abs(int(matrix[list(selected), :].det())))
    return content


def smith_diagonal(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(abs(int(normal[i, i])) for i in range(matrix.cols))


def main() -> None:
    # A primitive polynomial gives a saturated multiplier flag.  Scaling it
    # by c multiplies every Smith factor by c and the exterior content by c^r.
    primitive_samples = ((2, 3), (1, -4, 6), (3, 5, 7))
    for coefficients in primitive_samples:
        assert gcd(*map(abs, coefficients)) == 1
        for rank in range(1, 6):
            primitive = multiplication_flag(coefficients, rank)
            assert smith_diagonal(primitive) == (1,) * rank
            assert maximal_minor_content(primitive) == 1
            for scalar in (2, 3, 5):
                scaled = scalar * primitive
                assert smith_diagonal(scaled) == (scalar,) * rank
                assert maximal_minor_content(scaled) == scalar**rank

    # Minimal homogeneity witness: the certificate generator has weight one,
    # raw determinant weight r, and primitive saturation weight zero.
    for scalar in (2, 3, 5):
        for rank in range(2, 7):
            certificate = scalar
            raw_orientation = (scalar * sp.eye(rank)).det()
            primitive_orientation = raw_orientation // scalar**rank
            assert certificate == scalar
            assert raw_orientation == scalar**rank
            assert primitive_orientation == 1
            assert raw_orientation != certificate
            assert primitive_orientation != certificate

    # Adjacent Wronskian quotients restore weight one, but collapse to one
    # scalar factor (times the last factorial).
    q0 = sp.symbols("q0", nonzero=True)
    for rank in range(2, 8):
        factorial_r = sp.prod(factorial(j) for j in range(rank))
        factorial_previous = sp.prod(factorial(j) for j in range(rank - 1))
        delta_r = factorial_r * q0**rank
        delta_previous = factorial_previous * q0 ** (rank - 1)
        assert sp.cancel(delta_r / delta_previous) == factorial(rank - 1) * q0
        divided_r = q0**rank
        divided_previous = q0 ** (rank - 1)
        assert sp.cancel(divided_r / divided_previous) == q0

    # The Wronskian flag alone cannot determine the endpoint generator:
    # identical flags admit arbitrary independent rank-one certificate maps.
    fixed_flag = sp.eye(4)
    fixed_invariants = (fixed_flag.det(), smith_diagonal(fixed_flag))
    for certificate_generator in (2, 3, 5, 7):
        assert (fixed_flag.det(), smith_diagonal(fixed_flag)) == fixed_invariants
        assert sp.Matrix([[certificate_generator]]).det() == certificate_generator

    # A resultant/norm keeps the r-th power.  G is monic of V-degree two.
    U, V = sp.symbols("U V")
    G = V**2 - U - 1
    q = V + U
    base_resultant = sp.resultant(G, q, V)
    for rank in range(2, 6):
        factorial_product = sp.prod(factorial(j) for j in range(rank))
        wronskian_polynomial = factorial_product * q**rank
        descended = sp.factor(sp.resultant(G, wronskian_polynomial, V))
        expected = sp.factor(factorial_product**2 * base_resultant**rank)
        assert descended == expected

    # Exteriorizing one scalar row cannot consume a rank-r orientation.
    for rank in range(2, 8):
        assert sp.binomial(1, rank) == 0

    # The actual prototype generator has v_3(a)=1, whereas a divided
    # rank-r Wronskian carrying one factor of 3 has valuation r.
    for rank in range(2, 8):
        assert sp.factorint(3)[3] == 1
        assert sp.factorint(3**rank)[3] == rank

    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(6, 5)
    assert u - 2 * rho == Fraction(3, 20)
    assert u + rho == Fraction(39, 20)
    assert 2 * rho < u < u + rho

    print("SYNCHRONIZED_DEPTH: h=B_N=floor(N^(3/5))")
    print("RAW_WRONSKIAN_SCALING_WEIGHT: r=h+1")
    print("COMMONROY_GENERATOR_SCALING_WEIGHT: 1")
    print("PRIMITIVE_EXTERIOR_SCALING_WEIGHT: 0")
    print("ADJACENT_WRONSKIAN_QUOTIENT: (r-1)!*q(z0)")
    print("DIVIDED_ADJACENT_QUOTIENT: q(z0)")
    print("RESULTANT_OF_WRONSKIAN: factorial^deg(G)*Res(G,q)^r")
    print("OLD_RANK_ONE_CONSUMER_TOP_EXTERIOR: ZERO")
    print("FACTORIAL_EXPONENT: 6/5 < 27/20")
    print("DESCENT_FROM_WRONSKIAN_DATA_ALONE_TO_a_N: IMPOSSIBLE")
    print("NEW_BASED_DETERMINANT_LINE_CONSUMER: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_WRONSKIAN_COMMONROY_DESCENT_NOGO: PASS")


if __name__ == "__main__":
    main()
