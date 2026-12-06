#!/usr/bin/env python3
"""Exact checker for Note 1752's three-block, two-interface packet."""

from __future__ import annotations

from itertools import combinations

import sympy as s


x, theta, alpha, b = s.symbols("x Theta alpha b")


def q1_matrix():
    return s.Matrix([
        [x + 1/(b-1), -1/(b-1)],
        [b/(b-1), x-b/(b-1)],
    ])


def canonical_two_point_matrix(x0, w0, x1, w1):
    """Return the monic 2 by 2 degree-one annihilator of (1,w_i)."""
    aa, bb, cc, dd = s.symbols("aa bb cc dd")
    equations = [
        x0 + aa + bb*w0,
        cc + (x0 + dd)*w0,
        x1 + aa + bb*w1,
        cc + (x1 + dd)*w1,
    ]
    solution = s.solve(equations, (aa, bb, cc, dd), dict=True)
    assert len(solution) == 1
    solution = solution[0]
    return s.simplify(s.Matrix([
        [x + solution[aa], solution[bb]],
        [solution[cc], x + solution[dd]],
    ]))


def coefficient_vector(poly):
    polynomial = s.Poly(s.cancel(poly), theta)
    assert polynomial.degree() <= 2
    return s.Matrix([
        polynomial.coeff_monomial(theta**degree) for degree in range(3)
    ])


def build():
    Q1 = q1_matrix()

    def first_ratio(i):
        rho = Q1.subs(x, i) * s.Matrix([1, b**i])
        assert s.factor(rho[0]) != 0
        return s.factor(rho[1] / rho[0])

    w2, w3 = first_ratio(2), first_ratio(3)
    assert s.factor(w2 + b) == 0
    assert s.factor(w3 + b*(2*b+1)/(b+2)) == 0

    Q2 = canonical_two_point_matrix(2, w2, 3, w3)
    expected_Q2 = s.Matrix([
        [(b*x-b-x+4)/(b-1), (b+2)/(b*(b-1))],
        [-b*(2*b+1)/(b-1), (b*x-4*b-x+1)/(b-1)],
    ])
    assert all(s.factor(entry) == 0 for entry in (Q2-expected_Q2))

    total = s.simplify(Q2 * Q1)
    for i in (2, 3):
        killed = total.subs(x, i) * s.Matrix([1, b**i])
        assert all(s.factor(entry) == 0 for entry in killed)

    def column(i, j):
        xx = i + alpha*j
        yy = b**i * theta**j
        residual = total.subs(x, xx) * s.Matrix([1, yy])
        return s.Matrix([residual[0], xx*residual[0], residual[1]])

    H4, H5 = column(4, 1), column(5, 1)
    W = s.simplify(H4.cross(H5))
    raw_p4 = s.factor(W.dot(column(4, 0)))
    raw_p5 = s.factor(W.dot(column(5, 0)))

    # I0 and I1 are two coordinates of the same wedge H4 x H5.  They do
    # not require two additional Hermite columns.
    I0 = s.factor((b-1)**4 * W[0])
    I1 = s.factor((b-1)**3 * W[1])
    p4 = s.factor((b-1)**2 * raw_p4)
    p5 = s.factor((b-1)**2 * raw_p5)
    for poly in (I0, I1, p4, p5):
        assert s.denom(s.cancel(poly)) == 1
        assert s.degree(poly, theta) <= 2
    return I0, I1, p4, p5


def check_factors():
    polynomials = build()
    common = (b**14*(alpha+1)*(alpha+2)**3*(alpha+3)**3
              *(alpha+4)**3*(alpha+5)*(b-1)**11)
    expected = {
        (0, 1, 2): -4*common,
        (0, 1, 3): -4*common*(3*b+2),
        (0, 2, 3): -8*common*(b-1)*(2*b-7),
        (1, 2, 3): 8*common*(b-1),
    }
    vectors = tuple(map(coefficient_vector, polynomials))
    for indices in combinations(range(4), 3):
        determinant = s.Matrix.hstack(*(vectors[i] for i in indices)).det()
        assert s.factor(determinant - expected[indices]) == 0

    I0, I1, p4, p5 = polynomials
    # The one-interface choice fails genuinely at b=7/2.
    relation = (I0 - s.Rational(5, 2)*p4
                + s.Rational(1, 5)*p5).subs(b, s.Rational(7, 2))
    assert s.factor(relation) == 0
    assert s.Matrix.hstack(vectors[0], vectors[2], vectors[3]).subs(
        b, s.Rational(7, 2)).rank() == 2

    # The second interface plus the two local residuals is uniform in b>1
    # away from the displayed rational alpha collisions.
    repaired = s.Matrix.hstack(vectors[1], vectors[2], vectors[3])
    for bb, aa in ((s.Rational(6, 5), s.Rational(2, 7)),
                   (s.Rational(7, 2), s.Rational(2, 7)),
                   (s.Integer(4), s.Rational(2, 7)),
                   (s.Integer(10), -s.Rational(7, 3))):
        assert repaired.subs({b: bb, alpha: aa}).det() != 0


def check_column_ledger():
    # For T=s*m, s-1 eliminated packets and one terminal packet use exactly
    # the original 2T+1 square-determinant slots.  Interface coordinates do
    # not occur in this sum because they are cofactors of retained columns.
    for m in range(1, 8):
        for blocks in range(1, 8):
            T = blocks*m
            used = 2*m*(blocks-1) + (2*m+1)
            assert used == 2*T+1
            for r in range(1, 16):
                assert ((used <= r*r) == (2*T+1 <= r*r))


if __name__ == "__main__":
    check_factors()
    check_column_ledger()
    print("PASS: the three-block m=1 packet and all four maximal minors factor exactly")
    print("STATE: two cofactor coordinates use one high-column wedge, hence no column tax")
    print("SCOPE: local three-block evidence only; no all-block rank or height theorem")
