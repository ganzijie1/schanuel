"""Exact checks for fixed-relation transfer of Roy smallness."""

from __future__ import annotations

from fractions import Fraction

import sympy as sp


def falling(a: int, c: int) -> int:
    value = 1
    for j in range(c):
        value *= a - j
    return value


def delta(poly: sp.Expr, x: sp.Symbol, ys: tuple[sp.Symbol, ...]) -> sp.Expr:
    return sp.diff(poly, x) + sum(y * sp.diff(poly, y) for y in ys)


def iterate(poly: sp.Expr, r: int, x: sp.Symbol, ys: tuple[sp.Symbol, ...]) -> sp.Expr:
    value = poly
    for _ in range(r):
        value = sp.expand(delta(value, x, ys))
    return value


def monomial_formula(
    a: int, bs: tuple[int, ...], r: int, x: sp.Symbol, ys: tuple[sp.Symbol, ...]
) -> sp.Expr:
    b_total = sum(bs)
    ypart = sp.prod(y**b for y, b in zip(ys, bs))
    return sp.expand(sum(
        sp.binomial(r, c) * falling(a, c) * b_total ** (r - c)
        * x ** (a - c) * ypart
        for c in range(min(r, a) + 1)
    ))


def main() -> None:
    x, y, z = sp.symbols("x y z")
    ys = (y, z)

    # Exact commuting-derivation formula, including B=0 and r>a cases.
    monomials = ((0, (2, 1)), (3, (2, 1)), (4, (0, 0)), (2, (1, 3)))
    for a, bs in monomials:
        h = x**a * sp.prod(v**b for v, b in zip(ys, bs))
        for r in range(9):
            assert sp.expand(iterate(h, r, x, ys) - monomial_formula(a, bs, r, x, ys)) == 0

    f = 3 * x**3 * y**2 * z + 5 * x * z**2 - 7 * y + 11
    p = x**4 * y + 2 * x**2 * z + y * z
    for k in range(8):
        lhs = iterate(f * p, k, x, ys)
        rhs = sum(
            sp.binomial(k, a) * iterate(f, a, x, ys) * iterate(p, k - a, x, ys)
            for a in range(k + 1)
        )
        assert sp.expand(lhs - rhs) == 0

    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    assert max(Fraction(1), t0, 2 * t1) < min(s0, 2 * s1)
    assert max(s0, s1 + t1) < u < (1 + t0 + t1) / 2
    gap = u - s0
    assert gap == Fraction(7, 100) > 0

    # log(N)/N^(u-s0) tends to zero; these exact samples are only regression
    # checks, while positivity of the rational gap proves the limit.
    sample_ratios = {}
    previous = None
    for exponent in (100, 200, 400, 800):
        # Use N=2^exponent and compare log N / N^gap up to the fixed log 2.
        ratio_without_log2 = sp.Rational(exponent, 1) / sp.Pow(2, sp.Rational(exponent * gap.numerator, gap.denominator))
        numeric = float(ratio_without_log2)
        sample_ratios[exponent] = numeric
        if previous is not None:
            assert numeric < previous
        previous = numeric

    print({
        "exact_monomial_formula": True,
        "exact_leibniz_through_order": 7,
        "relation_growth_log_cost": "O_p(K log(M+1))",
        "roy_parameters": {
            "s0": str(s0), "s1": str(s1), "u": str(u), "u_minus_s0": str(gap)
        },
        "cost_is_o_Nu": True,
        "sample_logN_over_Ngap_without_log2": sample_ratios,
        "all_window_endpoint_identified": False,
        "actual_T2_metric_supplied": False,
        "gate_i_closed": False,
        "CRC_FIXED_RELATION_ROY_SMALLNESS_TRANSFER": "PASS",
    })


if __name__ == "__main__":
    main()
