#!/usr/bin/env python3
"""Algebraic transformation ledgers for Note 2016."""

import sympy as sp


def norm_descent_raises_degree():
    x1, x2 = sp.symbols("x1 x2")
    root2 = sp.sqrt(2)
    Q = x2**2 - root2*x1**2
    conjugate = x2**2 + root2*x1**2
    norm = sp.expand(Q * conjugate)
    assert norm == x2**4 - 2*x1**4
    assert sp.Poly(Q, x1, x2).total_degree() == 2
    assert sp.Poly(norm, x1, x2).total_degree() == 4


def no_rational_quadratic_in_descent_model():
    # At x=(1,gamma), gamma^4=2.  A rational homogeneous quadratic gives
    # q11 + q12*gamma + q22*gamma^2.  Degree(gamma)=4 makes these basis
    # elements linearly independent over Q.
    z = sp.symbols("z")
    minimal = sp.Poly(z**4 - 2, z, domain=sp.QQ)
    assert minimal.is_irreducible
    q11, q12, q22 = sp.symbols("q11 q12 q22")
    remainder = sp.rem(sp.Poly(q11 + q12*z + q22*z**2, z), minimal)
    assert remainder.as_expr() == q11 + q12*z + q22*z**2
    assert sp.solve(remainder.all_coeffs(), (q11, q12, q22), dict=True) == [
        {q11: 0, q12: 0, q22: 0}
    ]


def affine_homogenization_ledger():
    x0, x, A, B, C = sp.symbols("x0 x A B C", nonzero=True)
    P = A*x**2 + B*x + C
    homogenized = A*x**2 + B*x*x0 + C*x0**2
    assert sp.expand(homogenized.subs(x0, 1) - P) == 0


def binary_homogeneous_quadratic_splits_over_qbar():
    # Symbolic discriminant square root gives the two algebraic slopes.
    x, y, A, B, C = sp.symbols("x y A B C", nonzero=True)
    delta = B**2 - 4*A*C
    r_plus = (-B + sp.sqrt(delta)) / (2*A)
    r_minus = (-B - sp.sqrt(delta)) / (2*A)
    factorization = sp.expand(A*(x-r_plus*y)*(x-r_minus*y))
    assert sp.simplify(factorization - (A*x**2 + B*x*y + C*y**2)) == 0


def completing_square_uses_algebraic_translation():
    x, A, B, C = sp.symbols("x A B C", nonzero=True)
    completed = A*(x + B/(2*A))**2 + C - B**2/(4*A)
    assert sp.simplify(completed - (A*x**2 + B*x + C)) == 0
    shift = B/(2*A)
    assert shift != 0


def period_coordinate_needs_transcendental_coefficients():
    pi = sp.pi
    coefficient_for_linear_term = 1/(2*pi*sp.I)
    coefficient_for_constant = 1/(2*pi*sp.I)**2
    assert coefficient_for_linear_term.has(pi)
    assert coefficient_for_constant.has(pi)


if __name__ == "__main__":
    norm_descent_raises_degree()
    no_rational_quadratic_in_descent_model()
    affine_homogenization_ledger()
    binary_homogeneous_quadratic_splits_over_qbar()
    completing_square_uses_algebraic_translation()
    period_coordinate_needs_transcendental_coefficients()
    print("Note 2016 Roy-Waldschmidt boundary audit: PASS")
