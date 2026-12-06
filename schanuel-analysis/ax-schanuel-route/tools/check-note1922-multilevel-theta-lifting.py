#!/usr/bin/env python3
"""Exact checks of the Pearson and beta theta-lifting identities."""

from fractions import Fraction
from math import comb, factorial

import sympy as sp


def derangements(limit):
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for index in range(2, limit + 1):
        values[index] = (index - 1) * (values[index - 1] + values[index - 2])
    return values


def audit_endpoint_pearson():
    h = 3
    limit = 40
    ders = derangements(limit + h + 2)
    a_moments = [
        (-1) ** v * sum(comb(h, ell) * ders[v + ell]
                        for ell in range(h + 1))
        for v in range(limit)
    ]
    b_moments = [
        (-1) ** v * sum(comb(h, ell) * factorial(v + ell)
                        for ell in range(h + 1))
        for v in range(limit)
    ]
    t = sp.symbols("t")
    polynomial = sp.Poly(2 - 3 * t + 5 * t ** 3 - t ** 5, t)
    lifted = sp.Poly(sp.expand((1 - t) * sp.diff(polynomial.as_expr(), t)), t)

    def moment(poly, exponent, moments):
        return sum(int(poly.nth(k)) * moments[exponent + k]
                   for k in range(poly.degree() + 1))

    for moments in (a_moments, b_moments):
        for exponent in range(1, 20):
            left = moment(lifted, exponent, moments)
            right = (moment(polynomial, exponent + 1, moments)
                     + (exponent + h) * moment(polynomial, exponent, moments)
                     - exponent * moment(polynomial, exponent - 1, moments))
            assert left == right


def audit_beta_lift():
    b, q, length = 3, 2, 9
    s, t = sp.symbols("s t")
    x_poly = sp.Poly(2 - s + 4 * s ** 2 - 3 * s ** 4, s)

    def beta_moment(poly, index):
        total = Fraction(0, 1)
        for degree in range(poly.degree() + 1):
            coefficient = int(poly.nth(degree))
            if coefficient:
                a = index + b + degree + 1
                total += Fraction(coefficient, a * comb(a + q, q))
        return total

    raising = sp.Poly(sp.expand(
        s * (1 - s) * sp.diff(x_poly.as_expr(), s)
        + ((b + 1) * (1 - s) - q * s) * x_poly.as_expr()
    ), s)
    for index in range(length):
        assert ((index + 1) * beta_moment(x_poly, index + 1)
                - index * beta_moment(x_poly, index)
                == beta_moment(raising, index))

    q_poly = sum(sp.Rational(beta_moment(x_poly, r).numerator,
                             beta_moment(x_poly, r).denominator) * t ** r
                 for r in range(length + 1))
    raised_poly = sum(sp.Rational(beta_moment(raising, r).numerator,
                                  beta_moment(raising, r).denominator) * t ** r
                      for r in range(length + 1))
    lhs = sp.expand((1 - t) * sp.diff(q_poly, t))
    boundary = sp.Rational(beta_moment(x_poly, length + 1).numerator,
                           beta_moment(x_poly, length + 1).denominator)
    rhs = sp.expand(raised_poly - (length + 1) * boundary * t ** length)
    assert sp.expand(lhs - rhs) == 0

    current = q_poly
    current_x = x_poly
    for level in range(1, 5):
        current = sp.expand((1 - t) * sp.diff(current, t))
        current_x = sp.Poly(sp.expand(
            s * (1 - s) * sp.diff(current_x.as_expr(), s)
            + ((b + 1) * (1 - s) - q * s) * current_x.as_expr()
        ), s)
        main = sum(sp.Rational(beta_moment(current_x, r).numerator,
                               beta_moment(current_x, r).denominator) * t ** r
                   for r in range(length + 1))
        error = sp.Poly(sp.expand(current - main), t)
        assert all(error.nth(degree) == 0
                   for degree in range(length - level + 1))


if __name__ == "__main__":
    audit_endpoint_pearson()
    audit_beta_lift()
    print("Note 1922 multilevel theta lifting: PASS")

