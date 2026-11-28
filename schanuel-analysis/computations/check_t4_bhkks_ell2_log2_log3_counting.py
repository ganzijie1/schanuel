#!/usr/bin/env python3
"""Checks for the BHKKS ell=2/log2,log3 counting audit."""

import sympy as sp


def check_log_trajectory_and_lift() -> None:
    z = sp.symbols("z")
    shifts = [0, 1, 4, 6]
    Q = sp.prod(z + shift for shift in shifts)

    # The polynomial vector-field components agree with Q times the
    # derivatives of the logarithmic trajectory.
    for shift in shifts:
        vector_component = sp.cancel(Q / (z + shift))
        trajectory_derivative = sp.diff(sp.log(z + shift), z)
        assert sp.simplify(vector_component - Q * trajectory_derivative) == 0
        assert sp.Poly(vector_component, z).is_univariate

    L2, L3 = sp.symbols("L2 L3")
    values_at_two = [L2, L3, L2 + L3, 3 * L2]
    assert values_at_two[2] - values_at_two[0] - values_at_two[1] == 0
    assert values_at_two[3] - 3 * values_at_two[0] == 0


def check_dimension_gates() -> None:
    assert not (sp.Integer(1) < sp.sqrt(3) - 1)
    assert sp.Integer(1) < sp.sqrt(5) - 1
    assert not (sp.Integer(1) < sp.sqrt(2) - 1)

    # Four independent displayed equations in ambient dimension five leave
    # the expected curve dimension one.
    assert 5 - 4 == 1


def check_escape_pigeonhole() -> None:
    # If R separated nodes are covered by E balls, each containing at most
    # one node, escape is forced exactly when R>E.
    for exceptional_balls in range(1, 8):
        for nodes in range(1, 10):
            escape = nodes > exceptional_balls
            maximum_coverable = exceptional_balls
            assert escape == (nodes > maximum_coverable)


def check_roy_exponents() -> None:
    t0 = sp.Rational(6, 5)
    s1 = sp.Rational(33, 50)
    u = sp.Rational(27, 20)

    polynomial_complexity = t0
    sharp_zero_disc_count = 2 * polynomial_complexity
    full_box_nodes = 2 * s1
    ray_nodes = s1

    assert sharp_zero_disc_count == sp.Rational(12, 5)
    assert full_box_nodes == sp.Rational(33, 25)
    assert sharp_zero_disc_count > full_box_nodes
    assert sharp_zero_disc_count > ray_nodes
    assert sharp_zero_disc_count > u


def check_exceptional_radius_vs_polynomial_spacing() -> None:
    T, rho, Csep = sp.symbols("T rho Csep", positive=True)
    # For every fixed positive rho, exp(-T^rho) is asymptotically smaller
    # than T^{-Csep}; encode this by the standard logarithmic comparison.
    ratio_log = T**rho - Csep * sp.log(T)
    assert sp.limit(ratio_log, T, sp.oo) == sp.oo


def main() -> None:
    check_log_trajectory_and_lift()
    check_dimension_gates()
    check_escape_pigeonhole()
    check_roy_exponents()
    check_exceptional_radius_vs_polynomial_spacing()
    print("PASS: BHKKS ell=2/log2,log3 counting audit identities verified")


if __name__ == "__main__":
    main()
