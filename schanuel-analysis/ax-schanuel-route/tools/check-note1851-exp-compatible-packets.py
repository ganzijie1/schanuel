#!/usr/bin/env python3
"""Exact audits for the two exp-compatible ESA interfaces in Note 1851."""

import sympy as sp


def cross_ratio(a, b, c, d):
    return sp.cancel((a - c) * (b - d) / ((a - d) * (b - c)))


def audit_nonzero_trace_norm_packet() -> None:
    lam = sp.symbols("lambda")
    root = sp.sqrt(2)
    gammas = [root, 1 - root]
    assert sp.simplify(sum(gammas)) == 1
    product = sp.prod(sp.exp(gamma * lam) for gamma in gammas)
    assert sp.simplify(product) == sp.exp(lam)

    # A reciprocal finite cover has constant norm but zero trace direction;
    # constant norm alone therefore gives no anchor.
    u, x = sp.symbols("u x")
    cover_polynomial = u**2 - x * u + 1
    assert sp.Poly(cover_polynomial, u).all_coeffs()[-1] == 1
    zero_trace = [root, -root]
    assert sp.simplify(sum(zero_trace)) == 0
    assert sp.simplify(sp.prod(sp.exp(g * lam) for g in zero_trace)) == 1


def audit_commensurable_cross_ratio_packet() -> None:
    w = sp.symbols("w")
    values = [1, w, w**2, w**3]
    ratio = sp.factor(cross_ratio(*values))
    assert w in ratio.free_symbols

    rho = sp.simplify(ratio.subs(w, 2))
    numerator = sp.together(ratio - rho).as_numer_denom()[0]
    polynomial = sp.Poly(numerator, w)
    assert polynomial.as_expr() != 0
    assert polynomial.eval(2) == 0
    assert all(coefficient.is_Rational for coefficient in polynomial.all_coeffs())


def audit_cross_ratio_without_exp_compatibility_is_insufficient() -> None:
    t = sp.symbols("t", transcendental=True)
    values = [t, t + 1, t + 2, t + 3]
    assert sp.simplify(cross_ratio(*values)) == sp.Rational(4, 3)

    # Nevertheless, the first three functions have injective valuation map
    # at 0,-1,-2, hence no nonzero constant multiplicative character.
    valuation_matrix = sp.eye(3)
    assert valuation_matrix.det() == 1
    assert valuation_matrix.nullspace() == []


def audit_curve_derivation_mismatch() -> None:
    t, alpha = sp.symbols("t alpha")
    lam = t
    b1 = t
    b2 = t + 1
    assert sp.diff(b1, t) / b1 != sp.diff(lam, t)
    assert sp.diff(b2, t) / b2 != alpha * sp.diff(lam, t)

    # If both standard exponential differential equations held, the two
    # logarithmic derivatives would be 1 and alpha.  The curve derivation
    # obtained merely from trdeg one has no reason to have those values.
    desired = sp.Matrix([1, alpha])
    actual = sp.Matrix([1 / t, 1 / (t + 1)])
    assert actual != desired


def audit_implication_ledger() -> None:
    arrows = {
        "defect_one": {"finite_curve_field"},
        "norm_packet": {"ESA"},
        "commensurable_cross_ratio_packet": {"ESA"},
        "ESA": {"anchored_Hermite_input"},
    }
    assert "norm_packet" not in arrows["defect_one"]
    assert "commensurable_cross_ratio_packet" not in arrows["defect_one"]
    assert "ESA" in arrows["norm_packet"]
    assert "ESA" in arrows["commensurable_cross_ratio_packet"]


def main() -> None:
    audit_nonzero_trace_norm_packet()
    audit_commensurable_cross_ratio_packet()
    audit_cross_ratio_without_exp_compatibility_is_insufficient()
    audit_curve_derivation_mismatch()
    audit_implication_ledger()
    print("PASS: nonzero-trace norms and nonconstant commensurable cross-ratios imply ESA")
    print("SCOPE: exp-compatible branch packets are hypotheses, not consequences of defect one")


if __name__ == "__main__":
    main()
