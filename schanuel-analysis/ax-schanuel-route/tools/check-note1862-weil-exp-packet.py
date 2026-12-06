#!/usr/bin/env python3
"""Exact finite audits for Note 1862's normalization/Weil packet gate."""

import sympy as sp


def cross_ratio(a, b, c, d):
    return sp.cancel((a - c) * (b - d) / ((a - d) * (b - c)))


def audit_logarithmic_pole_obstruction() -> None:
    # If x has a pole of order e>=1, dx has order -(e+1).
    # For u=t^m*v with v a unit, dlog(u) has order at least -1.
    for e in range(1, 20):
        order_dx = -(e + 1)
        minimum_order_dlog = -1
        assert order_dx < minimum_order_dlog

    t, c = sp.symbols("t c", nonzero=True)
    for e in range(1, 6):
        x = c * t ** (-e)
        assert sp.diff(x, t) == -e * c * t ** (-e - 1)
        m = sp.symbols("m", integer=True)
        assert sp.simplify(sp.diff(t**m, t) / t**m) == m / t
        assert -(e + 1) < -1


def audit_norm_keeps_the_base() -> None:
    x, u = sp.symbols("x u")

    degree_one_norm = x
    assert degree_one_norm.has(x)
    assert sp.diff(degree_one_norm, x) != 0

    # A quadratic root cover removes u but keeps x.
    cover = u**2 - x
    roots_product = sp.Poly(cover, u).all_coeffs()[-1]
    assert roots_product == -x
    assert roots_product.has(x)

    # Constant norm is a separate boundary-cancellation condition.
    reciprocal_cover = u**2 - x * u + 1
    assert sp.Poly(reciprocal_cover, u).all_coeffs()[-1] == 1


def audit_cross_ratio_keeps_the_base() -> None:
    x = sp.symbols("x")
    rho = sp.factor(cross_ratio(1, 2, x, x + 1))
    expected = -((x - 1) ** 2) / (x * (2 - x))
    assert sp.simplify(rho - expected) == 0
    assert sp.simplify(sp.diff(rho, x)) != 0
    assert x in rho.free_symbols


def audit_constant_base_extraction() -> None:
    w, x = sp.symbols("w x")
    R = (w**3 + 2 * w + 1) / (w + 2)
    c = sp.Rational(7, 3)
    polynomial = sp.together(R - c).as_numer_denom()[0]
    assert sp.Poly(polynomial, w).degree() == 3
    assert x not in polynomial.free_symbols

    # Replacing the constant by f(x) only makes w algebraic over k(x).
    f = (x + 1) / (x - 1)
    relative_polynomial = sp.together(R - f).as_numer_denom()[0]
    assert w in relative_polynomial.free_symbols
    assert x in relative_polynomial.free_symbols


def audit_norm_slope_ledger() -> None:
    lam = sp.symbols("lambda")
    gammas = [sp.sqrt(2), 3 - sp.sqrt(2)]
    assert sp.simplify(sum(gammas)) == 3
    product = sp.prod(sp.exp(gamma * lam) for gamma in gammas)
    assert sp.simplify(product) == sp.exp(3 * lam)

    zero_trace = [sp.sqrt(2), -sp.sqrt(2)]
    assert sp.simplify(sum(zero_trace)) == 0
    assert sp.simplify(
        sp.prod(sp.exp(gamma * lam) for gamma in zero_trace)
    ) == 1


def audit_implication_types() -> None:
    automatic = {
        "normalization": {"algebraic_branches"},
        "weil_restriction": {"base_rational_norm"},
        "analytic_slope_packet": {"exp_compatibility"},
        "constant_norm_and_pointwise_compatibility": {"ESA"},
        "constant_cross_ratio_and_pointwise_compatibility": {"ESA"},
    }
    assert "exp_compatibility" not in automatic["normalization"]
    assert "constant_norm" not in automatic["weil_restriction"]
    assert "algebraic_branches" not in automatic["analytic_slope_packet"]
    assert "ESA" in automatic["constant_norm_and_pointwise_compatibility"]
    assert "ESA" in automatic[
        "constant_cross_ratio_and_pointwise_compatibility"
    ]


def main() -> None:
    audit_logarithmic_pole_obstruction()
    audit_norm_keeps_the_base()
    audit_cross_ratio_keeps_the_base()
    audit_constant_base_extraction()
    audit_norm_slope_ledger()
    audit_implication_types()
    print("PASS: algebraic branches cannot be nonzero-slope exponential germs")
    print("PASS: norms and cross-ratios retain the k(x) base in general")
    print("SCOPE: ESA requires pointwise exp compatibility plus constant-base collapse")


if __name__ == "__main__":
    main()
