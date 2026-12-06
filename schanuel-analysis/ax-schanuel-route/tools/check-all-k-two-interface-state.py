#!/usr/bin/env python3
"""Exact audits for Note 1754's all-k, m=1 two-interface formula."""

from __future__ import annotations

import math

import sympy as s


x, z, alpha, b = s.symbols("x z alpha b")


def canonical_q(k):
    """The kth monic degree-one matrix-Christoffel factor."""
    return s.Matrix([
        [((b-1)*x-(k-1)*b+(3*k-2))/(b-1),
         (-1)**k*((k-1)*b+k)/(b**(k-1)*(b-1))],
        [(-1)**(k+1)*b**(k-1)*(k*b+k-1)/(b-1),
         ((b-1)*x-(3*k-2)*b+(k-1))/(b-1)],
    ])


def alpha_collision(k):
    return ((alpha+1)*(alpha+2*k+1)
            * s.prod((alpha+j)**3 for j in range(2, 2*k+1)))


def check_transforms(max_k=6):
    S = s.eye(2)
    for k in range(1, max_k+1):
        Q = canonical_q(k)
        n = 2*k-2
        assert s.factor(Q.det()-(x-n)*(x-n-1)) == 0

        # The effective weights supplied by the preceding quotient.
        if k == 1:
            w0, w1 = s.Integer(1), b
        else:
            values = []
            for node in (n, n+1):
                vector = S.subs(x, node) * s.Matrix([1, b**node])
                values.append(s.factor(vector[1]/vector[0]))
            w0, w1 = values
        expected_w0 = (-1)**(k-1)*b**(k-1)
        expected_w1 = (expected_w0*(k*b+k-1)/((k-1)*b+k))
        assert s.factor(w0-expected_w0) == 0
        assert s.factor(w1-expected_w1) == 0
        for node, weight in ((n, w0), (n+1, w1)):
            killed = Q.subs(x, node)*s.Matrix([1, weight])
            assert all(s.factor(entry) == 0 for entry in killed)

        S = (Q*S).applyfunc(s.factor)
        assert s.factor(S.det()-s.prod(x-i for i in range(2*k))) == 0
        for node in range(2*k):
            killed = S.subs(x, node)*s.Matrix([1, b**node])
            assert all(s.factor(entry) == 0 for entry in killed)

        scale = s.factorial(k)*(b-1)**k
        low0 = S.subs(x, 2*k)*s.Matrix([1, b**(2*k)])
        low1 = S.subs(x, 2*k+1)*s.Matrix([1, b**(2*k+1)])
        expected0 = scale*s.Matrix([(-1)**k, b**k])
        expected1 = scale*s.Matrix([
            (-1)**k*(k*b+k+1), b**k*((k+1)*b+k)
        ])
        assert all(s.factor(entry) == 0 for entry in (low0-expected0))
        assert all(s.factor(entry) == 0 for entry in (low1-expected1))

        A, B = S[0, 0], S[0, 1]
        top_casoratian = s.factor(
            b**(2*k)*(b*A.subs(x, z)*B.subs(x, z+1)
                      - B.subs(x, z)*A.subs(x, z+1)))
        expected_casoratian = ((-1)**k*k*b**(k+1)
                               * s.prod(z-i for i in range(2*k-1)))
        assert s.factor(top_casoratian-expected_casoratian) == 0


def check_generic_wedge_identity():
    t = s.symbols("Theta")
    aa, AA, cc, CC = s.symbols("aa AA cc CC")
    dd, DD, ee, EE = s.symbols("dd DD ee EE")
    x0, x1 = s.symbols("x0 x1")
    u0, v0 = aa+AA*t, cc+CC*t
    u1, v1 = dd+DD*t, ee+EE*t
    W0 = s.expand(x0*u0*v1-x1*v0*u1)
    W1 = s.expand(v0*u1-u0*v1)
    W2 = s.expand((x1-x0)*u0*u1)

    def coefficients(poly):
        return s.Matrix([s.expand(poly).coeff(t, degree)
                         for degree in range(3)])

    determinant = s.Matrix.hstack(
        coefficients(W0), coefficients(W1), coefficients(W2)).det()
    expected = (-(x0-x1)**2*(-AA*cc+CC*aa)
                * (-AA*dd+DD*aa)*(-DD*ee+EE*dd))
    assert s.factor(determinant-expected) == 0


def check_all_minor_formulas(max_k=8):
    for k in range(1, max_k+1):
        collision = alpha_collision(k)
        wedge = (-1)**(k+1)*k*b**(5*k+2)*collision
        scale = math.factorial(k)*(b-1)**k
        l0 = scale*(-1)**k
        m0 = scale*b**k
        l1 = scale*(-1)**k*(k*b+k+1)
        m1 = scale*b**k*((k+1)*b+k)

        # Coefficient changes from (W0,W1,W2) to each selected triple.
        M012 = s.factor(m0*wedge)
        M013 = s.factor(m1*wedge)
        M023 = s.factor((2*k*l0*m1-(2*k+1)*l1*m0)*wedge)
        M123 = s.factor((l1*m0-l0*m1)*wedge)

        expected012 = ((-1)**(k+1)*k*math.factorial(k)
                       * b**(6*k+2)*(b-1)**k*collision)
        expected013 = expected012*((k+1)*b+k)
        expected023 = (-k*math.factorial(k)**2*b**(6*k+2)
                       *(b-1)**(2*k)*(k*b-3*k-1)*collision)
        expected123 = (k*math.factorial(k)**2*b**(6*k+2)
                       *(b-1)**(2*k+1)*collision)
        for actual, expected in ((M012, expected012),
                                 (M013, expected013),
                                 (M023, expected023),
                                 (M123, expected123)):
            assert s.factor(actual-expected) == 0

        assert s.solve(k*b-3*k-1, b) == [s.Rational(3*k+1, k)]


if __name__ == "__main__":
    check_transforms()
    check_generic_wedge_identity()
    check_all_minor_formulas()
    print("PASS: canonical Q_k, low evaluations, and top Casoratian through k=6")
    print("PASS: all-k four-minor formulas follow from the generic wedge identity")
    print("ANCHORS: 4, 7/2, 10/3, 13/4; repaired minor has no such root")
    print("SCOPE: m=1 interface rank only; no height or general-m theorem")
