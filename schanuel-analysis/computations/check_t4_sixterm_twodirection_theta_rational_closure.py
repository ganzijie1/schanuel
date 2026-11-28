#!/usr/bin/env python3
"""Exact checks for the two-direction theta rational-closure target."""

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SIXTERM-TWODIRECTION-THETA-RATIONAL-CLOSURE-AUDIT.md"
Z, W, X = sp.symbols("Z W X")


def euler(poly: sp.Expr) -> sp.Expr:
    return sp.expand(W * sp.diff(poly, W))


def apply_poly_e(poly: sp.Expr, operator: sp.Poly) -> sp.Expr:
    result = 0
    current = poly
    for power in range(operator.degree() + 1):
        result += operator.nth(power) * current
        current = euler(current)
    return sp.expand(result)


def selector_checks() -> None:
    for a_degree in range(0, 5):
        for b_degree in range(0, 5):
            poly = sum(
                (1 + 2 * i + 3 * j) * Z**i * W**j
                for i in range(a_degree + 1)
                for j in range(b_degree + 1)
            )
            for j0 in range(b_degree + 1):
                r = sp.Poly(
                    sp.prod(X - j for j in range(b_degree + 1) if j != j0),
                    X,
                )
                projected = apply_poly_e(poly, r)
                selected = sp.expand((sp.diff(projected, Z, a_degree)).subs({Z: sp.log(3), W: 3}))
                coefficient = 1 + 2 * a_degree + 3 * j0
                d = (-1) ** (b_degree - j0) * factorial(j0) * factorial(b_degree - j0)
                expected = factorial(a_degree) * d * 3**j0 * coefficient
                assert sp.simplify(selected - expected) == 0
                assert r.degree() == b_degree


def rank_checks() -> None:
    def entry(k: int, b: int, i: int, j: int) -> int:
        if i > k:
            return 0
        falling = factorial(k) // factorial(k - i)
        exponent = k - i + b
        spectral = 1 if exponent == 0 else j**exponent
        return falling * spectral

    for a_degree in range(1, 5):
        for b_degree in range(1, 5):
            for k_count in range(1, a_degree + 2):
                for h in range(0, b_degree + 1):
                    rows = []
                    for k in range(k_count):
                        for b in range(h + 1):
                            rows.append([
                                entry(k, b, i, j)
                                for i in range(a_degree + 1)
                                for j in range(b_degree + 1)
                            ])
                    matrix = sp.Matrix(rows)
                    assert matrix.rank() == k_count * (h + 1)


def budget_checks() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    u = Fraction(27, 20)
    h_e = 1 + t0 + t1 - 2 * u
    assert h_e == Fraction(1, 10)
    assert h_e < t1 < t0 < s0 < u
    assert max(t0, t1) == Fraction(6, 5) < u


def report_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "TWO_DIRECTION_INTEGRAL_COEFFICIENT_SELECTOR:  EXPLICIT",
        "SELECTOR_TOTAL_DEPTH_EXPONENT:                 6/5",
        "AVAILABLE_EULER_DEPTH_EXPONENT:                1/10",
        "REQUIRED_EULER_DEPTH_EXPONENT:                 3/5",
        "MULTILEVEL_THETA_TRANSVERSE_JET_SUPPLIER:      OPEN",
        "SCHANUEL_PROVED:                               FALSE",
    ):
        assert token in text, token


def main() -> None:
    selector_checks()
    rank_checks()
    budget_checks()
    report_checks()
    print("T4_SIXTERM_TWODIRECTION_THETA_RATIONAL_CLOSURE: PASS")
    print("SELECTOR_DEPTH_AND_HEIGHT: 6/5 < 27/20")
    print("EULER_DEPTH: AVAILABLE 1/10 < REQUIRED 3/5")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
