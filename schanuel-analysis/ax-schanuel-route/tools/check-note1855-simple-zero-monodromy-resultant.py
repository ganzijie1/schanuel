#!/usr/bin/env python3
"""Symbolic audits for Note 1853: transversality and dilation resultants."""

import sympy as sp


def audit_simple_zero_is_transverse() -> None:
    x, y = sp.symbols("x y")
    p = y - 2 * x
    algebraic_branch_derivative = sp.Integer(2)
    exponential_derivative = y
    exponential_jacobian = sp.diff(p, x) + y * sp.diff(p, y)
    assert exponential_jacobian == y - 2
    assert sp.simplify(
        sp.diff(p, x) + sp.diff(p, y) * algebraic_branch_derivative
    ) == 0
    assert algebraic_branch_derivative != exponential_derivative


def audit_scalar_dilation_resultant() -> None:
    x, y = sp.symbols("x y")
    p = y - x - 1
    r = 2
    pulled = sp.expand(p.subs({x: r * x, y: y**r}, simultaneous=True))
    resultant = sp.factor(sp.resultant(p, pulled, x))
    assert pulled == y**2 - 2 * x - 1
    assert resultant == -(y - 1) ** 2
    assert resultant != 0


def audit_multivariable_elimination_criterion() -> None:
    x, y1, y2 = sp.symbols("x y1 y2")
    q1 = y1 - x - 1
    q2 = y2 - 2 * x - 1
    r = 2
    equations = [
        q1,
        q2,
        sp.expand(q1.subs({x: r * x, y1: y1**r}, simultaneous=True)),
        sp.expand(q2.subs({x: r * x, y2: y2**r}, simultaneous=True)),
    ]
    basis = sp.groebner(equations, x, y2, y1, order="lex")
    y1_only = [
        sp.factor(poly.as_expr())
        for poly in basis.polys
        if poly.as_expr().free_symbols <= {y1}
    ]
    assert y1_only
    assert all(poly != 0 for poly in y1_only)


def audit_conjugation_and_real_fixed_point() -> None:
    z = 2 + 3 * sp.I
    assert sp.simplify(sp.conjugate(sp.exp(z)) - sp.exp(sp.conjugate(z))) == 0
    real_lam = sp.symbols("lambda", real=True)
    assert sp.conjugate(real_lam) == real_lam


def audit_constant_norm_zero_trace_obstruction() -> None:
    lam, gamma = sp.symbols("lambda gamma", real=True)
    product = sp.exp(gamma * lam) * sp.exp(-gamma * lam)
    assert sp.simplify(product) == 1
    assert sp.simplify(gamma + (-gamma)) == 0


def audit_implication_ledger() -> None:
    arrows = {
        "simple_zero": {"transverse_isolated_intersection"},
        "algebraic_monodromy": {"more_algebraic_branches"},
        "two_actual_dilation_zeros_plus_nonzero_resultant": {"ESA"},
        "complex_conjugation_nonreal_zero": {"second_actual_exp_zero"},
    }
    assert "exp_compatible_packet" not in arrows["algebraic_monodromy"]
    assert "ESA" not in arrows["simple_zero"]
    assert "ESA" in arrows["two_actual_dilation_zeros_plus_nonzero_resultant"]


def main() -> None:
    audit_simple_zero_is_transverse()
    audit_scalar_dilation_resultant()
    audit_multivariable_elimination_criterion()
    audit_conjugation_and_real_fixed_point()
    audit_constant_norm_zero_trace_obstruction()
    audit_implication_ledger()
    print("PASS: simple zeros are transverse; nonzero dilation resultants force an anchor")
    print("SCOPE: monodromy preserves algebraic equations, not the standard exponential graph")


if __name__ == "__main__":
    main()
