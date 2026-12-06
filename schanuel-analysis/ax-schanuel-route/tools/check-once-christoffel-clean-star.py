#!/usr/bin/env python3
"""Exact checker for the once-transformed m=1 clean adjacent star."""

from __future__ import annotations

import sympy as s


x, theta, alpha, b = s.symbols("x Theta alpha b")


def general_two_pivot_check():
    s0, s1, w0, w1 = s.symbols("s0 s1 w0 w1")
    denominator = w1 - w0
    Q = s.Matrix([
        [x + (s1*w0 - s0*w1)/denominator,
         -(s1-s0)/denominator],
        [w0*w1*(s1-s0)/denominator,
         x + (w0*s0 - w1*s1)/denominator],
    ])
    for ss, ww in ((s0, w0), (s1, w1)):
        assert all(s.factor(entry) == 0
                   for entry in Q.subs(x, ss) * s.Matrix([1, ww]))
    specialized = Q.subs({s0: 0, s1: 1, w0: 1, w1: b})
    expected = s.Matrix([[x + 1/(b-1), -1/(b-1)],
                         [b/(b-1), x-b/(b-1)]])
    assert all(s.factor(entry) == 0 for entry in specialized-expected)


def transformed_column(i, j):
    xx = i + alpha*j
    y = b**i * theta**j
    Q = s.Matrix([[xx + 1/(b-1), -1/(b-1)],
                  [b/(b-1), xx-b/(b-1)]])
    rho = Q * s.Matrix([1, y])
    return s.Matrix([rho[0], xx*rho[0], rho[1]])


def build_coefficient_matrix():
    high = [transformed_column(2, 1), transformed_column(3, 1)]
    polynomials = []
    for low in (2, 3):
        raw = s.det(s.Matrix.hstack(*high, transformed_column(low, 0)))
        normalized = s.factor(raw * (b-1) / b)
        assert s.denom(s.cancel(normalized)) == 1
        assert s.degree(normalized, theta) == 2
        polynomials.append(normalized)
    matrix = s.Matrix([
        [s.Poly(poly, theta).coeff_monomial(theta**degree)
         for poly in polynomials]
        for degree in range(3)
    ])
    return polynomials, matrix


def factor_checks():
    polynomials, matrix = build_coefficient_matrix()
    D02 = s.factor(matrix.extract([0, 2], [0, 1]).det())
    D12 = s.factor(matrix.extract([1, 2], [0, 1]).det())
    F = ((b-1)**2*alpha**2 + (b-1)*(b-5)*alpha + 6)
    assert s.factor(D02 - (-4*b**4*(alpha+2)*(b-1)**2
                           * (alpha*(b-1)+3*b))) == 0
    assert s.factor(D12 - 2*b**5*(alpha+2)*(b-1)**2*F) == 0
    assert s.factor(F.subs(alpha, -3*b/(b-1))
                    - 3*(b+2)*(2*b+1)) == 0

    minors = [s.factor(matrix.extract(rows, [0, 1]).det())
              for rows in ((0, 1), (0, 2), (1, 2))]
    common = s.factor(s.gcd(s.gcd(minors[0], minors[1]), minors[2]))
    assert common == b*(alpha+2)*(b-1)**2

    collapsed = [s.factor(poly.subs(alpha, -2)) for poly in polynomials]
    target = (b**2*theta-1)**2
    assert collapsed == [2*target, 6*target]
    assert matrix.subs(alpha, -2).rank() == 1
    assert matrix.subs({b: -s.Rational(1, 2), alpha: -1}).rank() == 1

    # Exact samples exercise both branches of the two-minor cover.
    for bb, aa in ((s.Rational(6, 5), s.Rational(2, 7)),
                   (s.Integer(3), s.Rational(2, 7)),
                   (s.Integer(10), s.Rational(-7, 3))):
        assert matrix.subs({b: bb, alpha: aa}).rank() == 2
    # Force D02=0; D12 must remain nonzero for positive b.
    for bb in (s.Rational(6, 5), s.Integer(2), s.Integer(10)):
        aa = -3*bb/(bb-1)
        assert D02.subs({b: bb, alpha: aa}) == 0
        assert D12.subs({b: bb, alpha: aa}) != 0


if __name__ == "__main__":
    general_two_pivot_check()
    factor_checks()
    print("PASS: one matrix-Christoffel m=1 clean star keeps rank two")
    print("SCOPE: one transformed local block; interface gluing remains open")
