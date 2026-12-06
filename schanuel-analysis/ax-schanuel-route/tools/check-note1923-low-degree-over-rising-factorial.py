#!/usr/bin/env python3
"""Exact checks of the scalar beta-image parametrization in Note 1923."""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def audit_rational_parametrization():
    n, q, alpha = 7, 3, 4
    m_size = n + q
    r, s = sp.symbols("r s")
    polynomial = sp.Poly(3 - 2 * r + 5 * r ** 2 - r ** 5 + 2 * r ** 6, r)
    denominator = sp.prod(r + alpha + m for m in range(m_size))

    residues = []
    for m in range(m_size):
        other = 1
        for j in range(m_size):
            if j != m:
                other *= j - m
        residues.append(Fraction(int(polynomial.eval(-alpha - m)), other))

    y_poly = sum(sp.Rational(value.numerator, value.denominator) * s ** m
                 for m, value in enumerate(residues))
    assert sp.rem(sp.Poly(y_poly, s), sp.Poly((1 - s) ** q, s)) == 0
    reconstructed = sum(
        sp.Rational(value.numerator, value.denominator) / (r + alpha + m)
        for m, value in enumerate(residues)
    )
    assert sp.cancel(reconstructed - polynomial.as_expr() / denominator) == 0

    quotient = sp.Poly(sp.cancel(y_poly / (1 - s) ** q), s)
    assert quotient.degree() < n


def audit_finite_difference_and_minimality():
    n, q, alpha = 6, 2, 3
    m_size = n + q
    r = sp.symbols("r")
    polynomial = sp.Poly(1 + 4 * r - 2 * r ** 3 + r ** 5, r)
    values = [polynomial.eval(index) for index in range(n + 1)]
    for _ in range(n):
        values = [values[index + 1] - values[index]
                  for index in range(len(values) - 1)]
    assert values == [0]

    # Evaluation at w+1 distinct points is onto for degree <= w < n.
    for width in range(n):
        vandermonde = sp.Matrix([
            [(11 + j) ** degree for degree in range(width + 1)]
            for j in range(width + 1)
        ])
        assert vandermonde.det() != 0


def audit_convolution_lift():
    h = 2
    limit = 45
    ders = [0] * (limit + h + 2)
    ders[0] = 1
    ders[1] = 0
    for index in range(2, len(ders)):
        ders[index] = (index - 1) * (ders[index - 1] + ders[index - 2])
    moments = [
        (-1) ** v * sum(comb(h, ell) * ders[v + ell]
                        for ell in range(h + 1))
        for v in range(limit)
    ]
    coefficients = [Fraction((-1) ** r * (r + 2), r + 3) for r in range(8)]

    def convolution(a, power):
        return sum(coefficients[r] * r ** power * moments[a + r]
                   for r in range(len(coefficients)))

    for a in range(2, 25):
        for power in range(4):
            assert (convolution(a + 1, power)
                    == a * convolution(a - 1, power)
                    - (a + h) * convolution(a, power)
                    + convolution(a - 1, power + 1)
                    - convolution(a, power + 1))


if __name__ == "__main__":
    audit_rational_parametrization()
    audit_finite_difference_and_minimality()
    audit_convolution_lift()
    print("Note 1923 low-degree over rising factorial: PASS")

