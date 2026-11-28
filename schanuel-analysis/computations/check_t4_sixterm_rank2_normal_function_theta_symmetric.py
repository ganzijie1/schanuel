#!/usr/bin/env python3
"""Exact symmetric-power theta/Smith certificate for the rank-two owner."""

from fractions import Fraction
from math import gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


D = sp.diag(8, 3)
M = sp.Matrix(((-2, 1), (1, 3)))
C = D * M


def sym_power_2x2(matrix: sp.Matrix, degree: int) -> sp.Matrix:
    """Matrix on homogeneous binary forms, columns are images of monomials."""
    x, y = sp.symbols("x y")
    a, b, c, d = map(int, (matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]))
    basis = [x ** (degree - j) * y**j for j in range(degree + 1)]
    rows = []
    images = [sp.Poly(sp.expand((a*x+c*y)**(degree-j) * (b*x+d*y)**j), x, y) for j in range(degree + 1)]
    for i in range(degree + 1):
        monomial = x ** (degree - i) * y**i
        rows.append([int(poly.coeff_monomial(monomial)) for poly in images])
    return sp.Matrix(rows)


def smith_diagonal(matrix: sp.Matrix):
    form = smith_normal_form(matrix, domain=ZZ)
    values = [abs(int(form[i, i])) for i in range(min(form.shape))]
    return tuple(value for value in values if value)


def main():
    assert C == sp.Matrix(((-16, 8), (3, 9)))
    entry_gcd = 0
    for value in C:
        entry_gcd = gcd(entry_gcd, abs(int(value)))
    assert entry_gcd == 1
    assert C.det() == -168
    assert smith_diagonal(C) == (1, 168)

    for degree in range(0, 8):
        power = sym_power_2x2(C, degree)
        assert power.shape == (degree + 1, degree + 1)
        expected = tuple(168**j for j in range(degree + 1))
        assert smith_diagonal(power) == expected
        assert abs(int(power.det())) == 168 ** (degree * (degree + 1) // 2)

    h = sp.symbols("h", integer=True, nonnegative=True)
    top_rank = h + 1
    top_index_exponent = h * (h + 1) / 2
    prefix_rank = (h + 1) * (h + 2) / 2
    prefix_index_exponent = h * (h + 1) * (h + 2) / 6
    assert top_rank.subs(h, 7) == 8
    assert top_index_exponent.subs(h, 7) == 28
    assert prefix_rank.subs(h, 7) == 36
    assert prefix_index_exponent.subs(h, 7) == 84

    rho = Fraction(33, 50)
    height = Fraction(27, 20)
    assert 2 * rho == Fraction(33, 25)
    assert height - 2 * rho == Fraction(3, 100)
    assert 3 * rho == Fraction(99, 50) > height

    print("FIRST_LAYER_MATRIX:", C.tolist())
    print("FIRST_LAYER_SMITH: (1,168)")
    print("SYMMETRIC_POWER_SMITH_H: (168^j)_(j=0..h)")
    print("TOP_LAYER_RANK: h+1")
    print("TOP_LAYER_INDEX_EXPONENT_IN_h: h(h+1)/2")
    print("PREFIX_RANK: (h+1)(h+2)/2")
    print("PREFIX_INDEX_EXPONENT_IN_h: h(h+1)(h+2)/6")
    print("TOP_LAYER_N_EXPONENT:", 2 * rho)
    print("TOP_LAYER_HEIGHT_MARGIN:", height - 2 * rho)
    print("FULL_PREFIX_N_EXPONENT:", 3 * rho)
    print("INTEGRAL_MOTIVIC_SYMMETRIC_OWNER: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_RANK2_NORMAL_FUNCTION_THETA_SYMMETRIC_AUDIT: PASS")


if __name__ == "__main__":
    main()
