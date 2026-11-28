#!/usr/bin/env python3
"""Exact checks for T4-ROY-ORBIT-DIFFERENTIAL-PRIME-AUDIT.md."""

from __future__ import annotations

import json

import sympy as sp


Y1, Y2, A1, A2 = sp.symbols("Y1 Y2 A1 A2")
X0, X1 = sp.symbols("X0 X1")


def delta(expr: sp.Expr, vector: tuple[int, int]) -> sp.Expr:
    """Parameter-ring exponential vector field delta_v."""
    v1, v2 = vector
    return sp.expand(
        v1 * (sp.diff(expr, Y1) + A1 * sp.diff(expr, A1))
        + v2 * (sp.diff(expr, Y2) + A2 * sp.diff(expr, A2))
    )


def roy_d(expr: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(expr, X0) + X1 * sp.diff(expr, X1))


def iterate(operator, expr: sp.Expr, count: int) -> sp.Expr:
    for _ in range(count):
        expr = operator(expr)
    return sp.expand(expr)


def check_node_chain_rule() -> bool:
    p = X0**3 * X1**2 + 2 * X0 * X1**3 + 5 * X0**2 + 7 * X1 + 11
    m = (2, 3)
    linear = m[0] * Y1 + m[1] * Y2
    character = A1 ** m[0] * A2 ** m[1]
    jets = [sp.expand(iterate(roy_d, p, k).subs({X0: linear, X1: character})) for k in range(5)]
    for k in range(4):
        assert sp.expand(delta(jets[k], (1, 0)) - m[0] * jets[k + 1]) == 0
        assert sp.expand(delta(jets[k], (0, 1)) - m[1] * jets[k + 1]) == 0
        assert sp.expand(delta(jets[k], (2, -1)) - (2 * m[0] - m[1]) * jets[k + 1]) == 0
    return True


def check_prime_envelope_counterexample() -> dict[str, str | bool]:
    y, a = sp.symbols("y a")

    def d(expr: sp.Expr) -> sp.Expr:
        return sp.expand(sp.diff(expr, y) + a * sp.diff(expr, a))

    f = a - y
    df = d(f)
    d2f = d(df)
    groebner = sp.groebner([f], a, y, domain=sp.QQ)
    remainder = sp.expand(groebner.reduce(df)[1])
    unit_certificate = sp.expand(d2f - df)
    assert remainder != 0
    assert unit_certificate == 1
    assert d(y - 1) == 1
    return {
        "prime_generator": str(f),
        "delta_f_remainder_mod_p": str(remainder),
        "differential_envelope_contains_one": unit_certificate == 1,
        "actual_exponential_point_relation_Y_minus_1_is_nontangent": True,
    }


def check_diagonal_versus_axes() -> bool:
    additive_relation = Y2 - Y1
    multiplicative_relation = A2 - 2 * A1
    assert delta(additive_relation, (1, 1)) == 0
    assert sp.expand(delta(multiplicative_relation, (1, 1)) - multiplicative_relation) == 0
    assert delta(additive_relation, (1, 0)) == -1
    assert delta(additive_relation, (0, 1)) == 1
    assert sp.expand(delta(multiplicative_relation, (1, 0)) + 2 * A1) == 0
    assert sp.expand(delta(multiplicative_relation, (0, 1)) - A2) == 0
    return True


def check_constructive_simplicity_step() -> dict[str, str]:
    y, a = sp.symbols("y a")

    def d(expr: sp.Expr) -> sp.Expr:
        return sp.expand(sp.diff(expr, y) + a * sp.diff(expr, a))

    def shifted(expr: sp.Expr, eigenvalue: int) -> sp.Expr:
        return sp.expand(d(expr) - eigenvalue * expr)

    f = (y**2 + 1) + a**2 * (y + 3) + a**5 * (2 * y**2 - y)
    target_exponent = 2
    degree_bound = 2
    isolated = f
    for other_exponent in (0, 5):
        for _ in range(degree_bound + 1):
            isolated = shifted(isolated, other_exponent)
    isolated = sp.expand(isolated)
    assert isolated != 0
    assert all(term.as_powers_dict().get(a, 0) == target_exponent for term in sp.Add.make_args(isolated))

    reduced = isolated
    while sp.Poly(sp.expand(reduced / a**target_exponent), y).degree() > 0:
        reduced = shifted(reduced, target_exponent)
    reduced = sp.expand(reduced)
    quotient = sp.expand(reduced / a**target_exponent)
    assert quotient.is_Rational and quotient != 0
    return {"isolated_component": str(isolated), "unit_up_to_laurent_monomial": str(reduced)}


def check_full_axis_action_and_dimension() -> dict[str, object]:
    s1, s2, l1, l2 = sp.symbols("s1 s2 l1 l2")
    action = sp.Matrix([Y1 + s1, A1 * l1, Y2 + s2, A2 * l2])
    parameters = sp.Matrix([s1, l1, s2, l2])
    jacobian = action.jacobian(parameters)
    determinant = sp.factor(jacobian.det())
    assert determinant == A1 * A2

    costs = {}
    for ell in range(1, 13):
        largest_counterexample_dimension = ell - 1
        minimum_jump = 2 * ell - largest_counterexample_dimension
        assert minimum_jump == ell + 1
        costs[str(ell)] = minimum_jump
    return {
        "ell_2_action_jacobian_determinant": str(determinant),
        "generic_rank": 4,
        "minimum_dimension_jump_2ell_minus_d": costs,
    }


def main() -> None:
    report = {
        "roy_node_chain_rule": check_node_chain_rule(),
        "prime_envelope_counterexample": check_prime_envelope_counterexample(),
        "diagonal_stable_but_axes_fail": check_diagonal_versus_axes(),
        "constructive_differential_simplicity_step": check_constructive_simplicity_step(),
        "full_axis_orbit": check_full_axis_action_and_dimension(),
        "status": {
            "actual_relation_prime_full_axis_tangent": False,
            "full_axis_core": "zero ideal",
            "full_axis_envelope": "unit ideal",
            "tangent_SL3": "impossible for nonzero relation prime",
            "ambient_nontangent_mapping_cone": "open",
        },
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
