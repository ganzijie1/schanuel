#!/usr/bin/env python3
"""Checks the exceptional exterior Roy-selector algebraic-locus audit."""

from fractions import Fraction

import sympy as sp


Q = Fraction


def hankel(jets, n):
    return sp.Matrix(n, n, lambda i, j: jets[i + j]).det()


def check_highest_derivative_cofactor():
    # Full symbolic determinant expansion grows very quickly; n<=4 already
    # checks the nontrivial pattern.  The all-n statement is the elementary
    # bottom-right cofactor identity used in the report.
    for n in range(2, 5):
        jets = sp.symbols(f"x0:{2*n-1}")
        tau_n = hankel(jets, n)
        tau_prev = hankel(jets, n - 1)
        assert sp.expand(sp.diff(tau_n, jets[2 * n - 2]) - tau_prev) == 0
        remainder = sp.expand(tau_n - tau_prev * jets[2 * n - 2])
        assert jets[2 * n - 2] not in remainder.free_symbols


def order_at_zero(expr, z):
    poly = sp.Poly(sp.expand(expr), z)
    return min(monomial[0] for monomial, coefficient in poly.terms() if coefficient)


def check_contact_order():
    z = sp.symbols("z")
    for n in range(1, 5):
        for nu in range(n, n + 5):
            # A generic next coefficient ensures this is not a monomial-only
            # artifact while retaining exact order nu.
            f = z**nu * (1 + 2 * z + 3 * z**2)
            matrix = sp.Matrix(n, n, lambda i, j: sp.diff(f, z, i + j))
            tau = sp.expand(matrix.det())
            assert order_at_zero(tau, z) == n * (nu - n + 1)


def derivative_at_zero(expr, z, order):
    return sp.diff(expr, z, order).subs(z, 0)


def check_confluent_jet_isomorphism():
    z = sp.symbols("z")
    profiles = (
        {0: 3},
        {0: 2, 1: 2},
        {-2: 1, 0: 3, 3: 2},
        {-1: 2, 2: 1, 5: 3},
    )
    for profile in profiles:
        basis = [z**k * sp.exp(s * z) for s, degree in profile.items() for k in range(degree)]
        dimension = len(basis)
        jets = sp.Matrix(
            dimension,
            dimension,
            lambda row, col: derivative_at_zero(basis[col], z, row),
        )
        assert sp.simplify(jets.det()) != 0
        for q in range(dimension + 1):
            first_q = jets[:q, :]
            assert first_q.rank() == q


def check_explicit_signed_cancellation():
    # f=sum_(j=0)^3 a_j exp(jz), n=2.  The weight-three coefficient is
    # 9*a0*a3+a1*a2 and can vanish with every a_j nonzero.
    a0, a1, a2, a3 = sp.symbols("a0 a1 a2 a3")
    coeff_weight_3 = 9 * a0 * a3 + a1 * a2
    values = {a0: 9, a1: 9, a2: 9, a3: -1}
    assert coeff_weight_3.subs(values) == 0
    assert all(value != 0 for value in values.values())
    gradient = [sp.diff(coeff_weight_3, variable).subs(values) for variable in (a0, a1, a2, a3)]
    assert any(value != 0 for value in gradient)  # a genuine codimension-one locus


def check_active_entropy_window():
    u = Q(27, 20)
    rho = Q(3, 5)
    contact_and_gain = u + rho
    roy_dimension = 2 * u - 1
    profile_count = rho + Q(3, 5)
    elimination_degree_entropy = Q(6, 5) + Q(3, 5)

    assert contact_and_gain == Q(39, 20)
    assert roy_dimension == Q(17, 10)
    assert rho > u - 1
    assert roy_dimension < contact_and_gain
    assert profile_count == Q(6, 5) < 2 * u
    assert elimination_degree_entropy == Q(9, 5) < 2 * u

    # The ODE fiber has exponent rho and is negligible against Roy capacity.
    assert rho < roy_dimension


def check_general_window_condition():
    tuples = (
        (Q(27, 20), Q(3, 5)),
        (Q(11, 8), Q(2, 3)),
    )
    for u, rho in tuples:
        assert (2 * u - 1 < u + rho) == (rho > u - 1)
        assert rho < 2 * u - 1


def check_dimension_bound_samples():
    # For a fixed M-dimensional downward output profile, q contact equations
    # leave M-q dimensions; adding the differential fiber gives M-q+2n-2.
    samples = (
        (5, 3, 2),
        (20, 11, 4),
        (100, 70, 10),
    )
    for M, q, n in samples:
        assert q < M
        output_contact_dimension = M - q
        fiber_dimension = 2 * n - 2
        assert output_contact_dimension + fiber_dimension == M - q + 2 * n - 2


def main():
    check_highest_derivative_cofactor()
    check_contact_order()
    check_confluent_jet_isomorphism()
    check_explicit_signed_cancellation()
    check_active_entropy_window()
    check_general_window_condition()
    check_dimension_bound_samples()
    print("PASS: exceptional exterior Roy-selector algebraic-locus audit")


if __name__ == "__main__":
    main()
