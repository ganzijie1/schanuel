#!/usr/bin/env python3
"""Exact checks of the Cauchy--rational beta image in Note 1921."""

from fractions import Fraction
from math import comb

import sympy as sp


def audit(n=7, q=3, b=2, length=11):
    s, r_symbol = sp.symbols("s r")
    x_values = [(-1) ** k * (k + 2) for k in range(n)]
    x_poly = sum(value * s ** k for k, value in enumerate(x_values))
    y_poly = sp.Poly(sp.expand((1 - s) ** q * x_poly), s)
    m_size = n + q
    y_values = [int(y_poly.nth(m)) for m in range(m_size)]

    coefficients = []
    for r in range(length + 1):
        beta_form = sum(
            Fraction(x_values[k], 1)
            * Fraction(1, r + b + k + 1)
            / Fraction(comb(r + b + k + q + 1, q), 1)
            for k in range(n)
        )
        cauchy_form = sum(
            Fraction(y_values[m], r + b + m + 1)
            for m in range(m_size)
        )
        assert beta_form == cauchy_form
        coefficients.append(cauchy_form)

    denominator = sp.prod(
        r_symbol + b + m + 1 for m in range(m_size)
    )
    numerator = sp.expand(sum(
        y_values[m] * denominator / (r_symbol + b + m + 1)
        for m in range(m_size)
    ))
    numerator = sp.Poly(numerator, r_symbol)
    assert numerator.degree() < m_size
    for r, value in enumerate(coefficients):
        assert Fraction(int(numerator.eval(r)), int(denominator.subs(r_symbol, r))) == value

    recovered = []
    for m in range(m_size):
        pole = -b - m - 1
        other_product = 1
        for j in range(m_size):
            if j != m:
                other_product *= j - m
        recovered.append(Fraction(int(numerator.eval(pole)), other_product))
    assert recovered == [Fraction(value, 1) for value in y_values]
    assert all(sp.diff(y_poly.as_expr(), s, order).subs(s, 1) == 0
               for order in range(q))


if __name__ == "__main__":
    audit()
    print("Note 1921 Cauchy-rational beta image: PASS")

