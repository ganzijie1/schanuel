#!/usr/bin/env python3
"""Exact checker for Note 1748's first interface gluing."""

from __future__ import annotations

import sympy as s


x, theta, alpha, b = s.symbols("x Theta alpha b")


def transformed_column(i, j):
    xx = i + alpha*j
    y = b**i * theta**j
    Q = s.Matrix([[xx + 1/(b-1), -1/(b-1)],
                  [b/(b-1), xx-b/(b-1)]])
    rho = Q * s.Matrix([1, y])
    return s.Matrix([rho[0], xx*rho[0], rho[1]])


def coefficient_vector(poly):
    polynomial = s.Poly(s.cancel(poly), theta)
    assert polynomial.degree() <= 2
    return s.Matrix([polynomial.coeff_monomial(theta**degree)
                     for degree in range(3)])


def build():
    H2 = transformed_column(2, 1)
    H3 = transformed_column(3, 1)
    W = H2.cross(H3)
    p2 = s.det(s.Matrix.hstack(H2, H3, transformed_column(2, 0)))
    p3 = s.det(s.Matrix.hstack(H2, H3, transformed_column(3, 0)))

    I0 = s.factor((b-1)**2 * W[0])
    I1 = s.factor((b-1) * W[1])
    p2 = s.factor((b-1) * p2 / b)
    p3 = s.factor((b-1) * p3 / b)
    for poly in (I0, I1, p2, p3):
        assert s.denom(s.cancel(poly)) == 1
        assert s.degree(poly, theta) <= 2

    # The contractions really are the local three-column determinants.
    for low, poly in ((2, p2), (3, p3)):
        contraction = s.factor(W.dot(transformed_column(low, 0)))
        assert s.factor(poly - (b-1)*contraction/b) == 0
    return I0, I1, p2, p3


def check_factors():
    I0, I1, p2, p3 = build()
    G0 = s.Matrix.hstack(*map(coefficient_vector, (I0, p2, p3)))
    G1 = s.Matrix.hstack(*map(coefficient_vector, (I1, p2, p3)))

    expected0 = (-b**6*(alpha+1)*(alpha+2)**3*(alpha+3)
                 *(b-4)*(b-1)**6)
    expected1 = (b**6*(alpha+1)*(alpha+2)**3*(alpha+3)
                 *(b-1)**6)
    assert s.factor(G0.det() - expected0) == 0
    assert s.factor(G1.det() - expected1) == 0

    relation = s.simplify((I0 + 12*p2 - s.Rational(4, 3)*p3).subs(b, 4))
    assert s.factor(relation) == 0
    assert G0.subs(b, 4).rank() == 2

    enlarged = s.Matrix.hstack(*map(coefficient_vector,
                                    (I0, I1, p2, p3)))
    for bb, aa in ((s.Rational(6, 5), s.Rational(2, 7)),
                   (s.Integer(3), s.Rational(2, 7)),
                   (s.Integer(4), s.Rational(2, 7)),
                   (s.Integer(10), -s.Rational(7, 3))):
        assert enlarged.subs({b: bb, alpha: aa}).rank() == 3
    assert G1.subs({b: 4, alpha: s.Rational(2, 7)}).det() != 0


if __name__ == "__main__":
    check_factors()
    print("PASS: first interface gluing and b=4 failure factored exactly")
    print("REPAIR: the second top interface cofactor restores rank locally")
    print("SCOPE: smallest two-block packet only; no general block induction")
