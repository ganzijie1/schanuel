#!/usr/bin/env python3
"""Symbolic checks for Note 1457's Gauss-nullity rigidity audit."""

from math import factorial

import sympy as sp


def check_tangent_developable():
    s, u = sp.symbols("s u")
    X = sp.Matrix([s + u, s**2 + 2 * s * u, s**3 + 3 * s**2 * u])
    Xu = X.diff(u)
    Xs = X.diff(s)
    normal = sp.Matrix([3 * s**2, -3 * s, 1])

    assert sp.expand(normal.dot(Xu)) == 0
    assert sp.expand(normal.dot(Xs)) == 0
    assert sp.simplify(Xs.cross(Xu) - (-2 * u) * normal) == sp.zeros(3, 1)

    # The Gauss normal is independent of u but nonconstant in s.
    assert normal.diff(u) == sp.zeros(3, 1)
    assert normal.cross(normal.diff(s)) != sp.zeros(3, 1)

    # No fixed nonzero additive direction is tangent for every s.
    a1, a2, a3 = sp.symbols("a1 a2 a3")
    tangent_condition = sp.Poly(normal.dot(sp.Matrix([a1, a2, a3])), s)
    assert sp.solve(tangent_condition.all_coeffs(), (a1, a2, a3), dict=True) == [
        {a1: 0, a2: 0, a3: 0}
    ]

    # Hence no rank-two fixed projection loses generic rank: such a loss
    # would put its nonzero kernel vector in every tangent plane.
    k1, k2, k3 = sp.symbols("k1 k2 k3")
    kernel_condition = sp.Poly(normal.dot(sp.Matrix([k1, k2, k3])), s)
    assert sp.solve(kernel_condition.all_coeffs(), (k1, k2, k3), dict=True) == [
        {k1: 0, k2: 0, k3: 0}
    ]

    # A rank-one projection m.X cannot be constant unless m=0.
    m1, m2, m3 = sp.symbols("m1 m2 m3")
    projection = sp.expand(sp.Matrix([m1, m2, m3]).dot(X))
    conditions = sp.Poly(sp.diff(projection, u), s).all_coeffs()
    conditions += sp.Poly(sp.diff(projection, s), s, u).coeffs()
    assert sp.solve(conditions, (m1, m2, m3), dict=True) == [
        {m1: 0, m2: 0, m3: 0}
    ]


def check_determinant_character():
    # Transition matrices for R and T_S induce block transition on T_V.
    R = sp.Matrix([[2, 1], [1, 1]])
    S = sp.Matrix([[3]])
    TV = sp.diag(1, 1, 1)
    TV[:2, :2] = R
    TV[2, 2] = S[0, 0]
    assert TV.det() == R.det() * S.det()
    # det R = det T_V / det T_S is the transition form of
    # omega_V^(-1) tensor kappa^* omega_S.
    assert R.det() == TV.det() / S.det()


def check_vertical_vs_exponential_direction():
    # In coordinates (additive, toric logarithmic), vertical additive and
    # diagonal exponential directions intersect only at zero.
    b1, b2 = sp.symbols("b1 b2")
    vertical = sp.Matrix([b1, b2, 0, 0])
    diagonal = sp.Matrix([b1, b2, b1, b2])
    equations = list(vertical - diagonal)
    assert sp.solve(equations, (b1, b2), dict=True) == [{b1: 0, b2: 0}]


def check_finite_contact():
    t = sp.symbols("t")
    for T in range(1, 10):
        trunc = sum(t**j / factorial(j) for j in range(T))
        residual = sp.exp(t) - trunc
        series = sp.series(residual, t, 0, T + 2).removeO().expand()
        assert series.coeff(t, T) == sp.Rational(1, factorial(T))
        assert all(series.coeff(t, j) == 0 for j in range(T))


def main():
    check_tangent_developable()
    check_determinant_character()
    check_vertical_vs_exponential_direction()
    check_finite_contact()
    print("Note 1457 checks passed: developable fibres, determinant line, Ax boundary, finite contact.")


if __name__ == "__main__":
    main()
