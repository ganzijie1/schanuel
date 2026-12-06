#!/usr/bin/env python3
"""Symbolic audit of the strengthened partial-exponential G6 countermodel."""

import itertools

import sympy as sp


theta, lam, t = sp.symbols("theta lambda t", nonzero=True)
x1, x2, x3, y1, y2, y3 = sp.symbols("x1 x2 x3 y1 y2 y3")


def reduce_theta(expression):
    return sp.rem(
        sp.Poly(sp.expand(expression), theta),
        sp.Poly(theta**3 - 2, theta),
    ).as_expr()


def character(exponents):
    return sp.cancel(
        t ** exponents[0]
        * (t + 1) ** exponents[1]
        * (t + 2) ** exponents[2]
    )


def audit_simple_zero() -> None:
    polynomials = [
        x2**3 - 2 * x1**3,
        x1 * x3 - x2**2,
        y2 - y1 - 1,
    ]
    point = {
        x1: lam,
        x2: theta * lam,
        x3: theta**2 * lam,
        y1: t,
        y2: t + 1,
        y3: t + 2,
    }
    assert all(reduce_theta(poly.subs(point)) == 0 for poly in polynomials)

    variables_x = (x1, x2, x3)
    variables_y = (y1, y2, y3)
    exponential_jacobian = sp.Matrix(
        [
            [
                sp.diff(poly, variables_x[j])
                + variables_y[j] * sp.diff(poly, variables_y[j])
                for j in range(3)
            ]
            for poly in polynomials
        ]
    ).subs(point)
    determinant = reduce_theta(exponential_jacobian.det())
    expected = 3 * lam**3 * (2 * (t + 1) - theta**2 * t)
    assert sp.expand(determinant - expected) == 0
    assert determinant != 0
    assert exponential_jacobian.rank() == 3


def audit_minimal_circuit_and_no_character() -> None:
    predimension = {1: 2 - 1, 2: 2 - 2, 3: 2 - 3}
    assert predimension == {1: 1, 2: 0, 3: -1}

    # Divisors at t=0,-1,-2 prove this for all integer triples.  The box
    # is a finite regression of the exact valuation argument.
    for exponents in itertools.product(range(-3, 4), repeat=3):
        is_constant = t not in character(exponents).free_symbols
        assert is_constant == (exponents == (0, 0, 0))

    z = sp.symbols("z")
    assert sp.Poly(z**3 - 2, z).degree() == 3
    assert all((z**3 - 2).subs(z, root) != 0 for root in (1, -1, 2, -2))


def audit_torus_geometry() -> None:
    equations = [y2 - y1 - 1, y3 - y1 - 2]
    point = {y1: t, y2: t + 1, y3: t + 2}
    assert all(sp.expand(poly.subs(point)) == 0 for poly in equations)

    g1, g2, g3, u = sp.symbols("g1 g2 g3 u", nonzero=True)
    constraints = []
    for expression in (
        g2 * (u + 1) - (g1 * u + 1),
        g3 * (u + 2) - (g1 * u + 2),
    ):
        constraints.extend(sp.Poly(sp.expand(expression), u).all_coeffs())
    assert sp.solve(constraints, (g1, g2, g3), dict=True) == [
        {g1: 1, g2: 1, g3: 1}
    ]

    # The logarithmic tangent is (1/t,1/(t+1),1/(t+2)).  A common
    # character conormal m gives the displayed numerator polynomial.
    m1, m2, m3 = sp.symbols("m1 m2 m3")
    numerator = sp.expand(
        m1 * (t + 1) * (t + 2)
        + m2 * t * (t + 2)
        + m3 * t * (t + 1)
    )
    coefficients = sp.Poly(numerator, t).all_coeffs()
    assert sp.solve(coefficients, (m1, m2, m3), dict=True) == [
        {m1: 0, m2: 0, m3: 0}
    ]


def audit_fitting_rank_does_not_select_constant_kernel() -> None:
    # Both 1x2 matrices have rank one and unit maximal-minor/Fitting ideal.
    # Only the first kernel contains a nonzero constant integral vector.
    constant = sp.Matrix([[1, 0]])
    moving = sp.Matrix([[1, t]])
    assert constant.rank() == moving.rank() == 1
    assert constant[:, :1].det() == moving[:, :1].det() == 1
    assert constant.nullspace() == [sp.Matrix([0, 1])]
    moving_kernel = moving.nullspace()[0]
    assert moving_kernel == sp.Matrix([-t, 1])
    a, b = sp.symbols("a b")
    assert sp.solve([a + t * b], (a, b), dict=True) == [{a: -b * t}]
    # Requiring a,b to be constants makes the polynomial identity force 0.
    assert sp.solve(sp.Poly(a + t * b, t).all_coeffs(), (a, b), dict=True) == [
        {a: 0, b: 0}
    ]


def main() -> None:
    audit_simple_zero()
    audit_minimal_circuit_and_no_character()
    audit_torus_geometry()
    audit_fitting_rank_does_not_select_constant_kernel()
    print(
        "PASS: essential defect one, a rational simple system, trivial "
        "stabilizer, and fixed Fitting ranks coexist with character rank zero"
    )
    print("SCOPE: partial exponential countermodel, not classical complex exp")


if __name__ == "__main__":
    main()
