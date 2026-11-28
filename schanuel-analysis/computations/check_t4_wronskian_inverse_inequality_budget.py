#!/usr/bin/env python3
"""Exact degree, spectrum, leading-term, and exponent checks for H_(P,n)."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp


Z, W, z = sp.symbols("Z W z")
ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-WRONSKIAN-INVERSE-INEQUALITY-BUDGET-AUDIT.md"


def falling(value: int, length: int) -> int:
    out = 1
    for offset in range(length):
        out *= value - offset
    return out


def invariant_derivative(poly: sp.Expr, order: int = 1) -> sp.Expr:
    for _ in range(order):
        poly = sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))
    return poly


def hankel_polynomial(poly: sp.Expr, size: int) -> sp.Expr:
    derivatives = [invariant_derivative(poly, k) for k in range(2 * size - 1)]
    return sp.factor(sp.Matrix(size, size, lambda i, j: derivatives[i + j]).det())


def spectrum_data(poly: sp.Expr) -> tuple[int, int, int, int]:
    polynomial = sp.Poly(sp.expand(poly), Z, W)
    by_frequency: dict[int, int] = {}
    for (z_degree, frequency), coefficient in polynomial.terms():
        if coefficient:
            by_frequency[frequency] = max(by_frequency.get(frequency, -1), z_degree)
    return (
        len(by_frequency),
        max(by_frequency, default=0),
        max(by_frequency.values(), default=0),
        sum(degree + 1 for degree in by_frequency.values()),
    )


def degree_and_spectrum_checks() -> None:
    samples = (
        (2 + 3 * Z - Z**2 + (1 + Z**2) * W + (2 - Z) * W**2, 3, 2, 2),
        ((1 + Z + Z**2) * (1 + W + W**2 + W**3), 2, 2, 3),
    )
    for poly, size, A, B in samples:
        determinant = hankel_polynomial(poly, size)
        assert determinant != 0
        polynomial = sp.Poly(determinant, Z, W)
        assert polynomial.degree(Z) <= size * A
        assert polynomial.degree(W) <= size * B
        count, max_frequency, max_degree, ode_order = spectrum_data(determinant)
        assert count <= size * B + 1
        assert max_frequency <= size * B
        assert max_degree <= size * A
        assert ode_order <= (size * B + 1) * (size * A + 1)


def leading_origin_formula_checks() -> None:
    for nu in range(3, 9):
        for size in range(2, min(5, nu + 2)):
            matrix = sp.Matrix(
                size, size, lambda i, j: falling(nu, i + j)
            )
            expected = (
                (-1) ** (size * (size - 1) // 2)
                * sp.prod(factorial(i) for i in range(size))
                * sp.prod(falling(nu, i) for i in range(size))
            )
            assert matrix.det() == expected

    # A direct analytic sample: f=(exp(z)-1)^nu.  The first Wronskian term
    # occurs at n(nu-n+1) and is one leading Taylor coefficient to the nth
    # power times the universal falling-factorial determinant.
    nu, size = 4, 3
    truncation = size * (nu - size + 1) + 3
    f = sp.series((sp.exp(z) - 1) ** nu, z, 0, nu + 2 * size + 3).removeO()
    derivatives = [sp.diff(f, z, k) for k in range(2 * size - 1)]
    wronskian = sp.expand(sp.Matrix(size, size, lambda i, j: derivatives[i + j]).det())
    order = min(term[0][0] for term in sp.Poly(wronskian, z).terms())
    assert order == size * (nu - size + 1)
    leading = sp.Poly(wronskian, z).coeff_monomial(z**order)
    universal = (
        (-1) ** (size * (size - 1) // 2)
        * sp.prod(factorial(i) for i in range(size))
        * sp.prod(falling(nu, i) for i in range(size))
    )
    # (exp(z)-1)^nu has leading ordinary Taylor coefficient one.
    assert leading == universal


def active_exponent_checks() -> None:
    degree_z = Fraction(3, 5) + Fraction(6, 5)
    degree_w = Fraction(3, 5) + Fraction(3, 5)
    ode_order = degree_z + degree_w
    gain = Fraction(3, 5) + Fraction(27, 20)
    assert degree_z == Fraction(9, 5)
    assert degree_w == Fraction(6, 5)
    assert ode_order == 3
    assert gain == Fraction(39, 20)
    assert ode_order > gain
    # At nu=U/log U, n*log(nu!) has the same power as nU.
    leading_factorial_power = Fraction(3, 5) + Fraction(27, 20)
    assert leading_factorial_power == gain


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "BLACK-BOX TURAN--NAZAROV/REMEZ COST:          SUPERCRITICAL",
        "LEADING ORIGIN COEFFICIENT:                   EXPLICIT POWER COLLAPSE",
        "OTHER INTEGER COEFFICIENT TO CURVE-NORM MAP:  OPEN",
        "SCHANUEL PROVED:                              FALSE",
    ):
        assert token in text, token


def main() -> None:
    degree_and_spectrum_checks()
    leading_origin_formula_checks()
    active_exponent_checks()
    report_contract()
    print("H_(P,n) bidegree, frequency count, and ODE order: PASS")
    print("leading-origin coefficient power-collapse formula: PASS")
    print("active Turan-Remez exponent budget: SUPERCRITICAL")
    print("leading factorial budget: CRITICAL")
    print("FINITE_A_FIN_PLUCKER_LOWER_BOUND_FROM_BLACK_BOX_INVERSE=FALSE")
    print("T4_WRONSKIAN_INVERSE_INEQUALITY_BUDGET=PASS")


if __name__ == "__main__":
    main()
