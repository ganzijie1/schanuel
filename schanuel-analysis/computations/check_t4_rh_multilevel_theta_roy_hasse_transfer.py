#!/usr/bin/env python3
"""Exact operator checks for the RH theta to Roy-Hasse transfer audit."""

from math import factorial
from pathlib import Path

import sympy as sp


def stirling2(n: int, k: int):
    return sp.functions.combinatorial.numbers.stirling(n, k, kind=2)


def check_hasse_laws() -> None:
    x = sp.symbols("x")
    f = 1 + 2 * x + 3 * x**2 + x**4
    g = 2 - x + 5 * x**3
    for n in range(7):
        lhs = sp.diff(f * g, x, n) / factorial(n)
        rhs = sum(
            sp.diff(f, x, i) / factorial(i)
            * sp.diff(g, x, n - i) / factorial(n - i)
            for i in range(n + 1)
        )
        assert sp.expand(lhs - rhs) == 0
    for a in range(5):
        for b in range(5):
            lhs = sp.diff(sp.diff(f, x, b) / factorial(b), x, a) / factorial(a)
            rhs = sp.binomial(a + b, a) * sp.diff(f, x, a + b) / factorial(a + b)
            assert sp.expand(lhs - rhs) == 0


def check_euler_stirling_and_mixed_flow() -> None:
    z, w = sp.symbols("z w")

    def euler(poly):
        return sp.expand(w * sp.diff(poly, w))

    def iterate(op, poly, n):
        for _ in range(n):
            poly = op(poly)
        return sp.expand(poly)

    # binom(E,k) is evaluated through its falling polynomial in E.
    def euler_binom(poly, k):
        result = poly
        for j in range(k):
            result = sp.expand(euler(result) - j * result)
        return sp.expand(result / factorial(k))

    for s in range(-4, 7):
        for k in range(6):
            assert sp.simplify(euler_binom(w**s, k) - sp.binomial(s, k) * w**s) == 0

    p = 3 + z + z**2 * w + 2 * w**3

    def flow(poly):
        return sp.expand(sp.diff(poly, z) + euler(poly))

    for r in range(7):
        lhs_e = iterate(euler, p, r)
        rhs_e = sum(stirling2(r, k) * factorial(k) * euler_binom(p, k) for k in range(r + 1))
        assert sp.expand(lhs_e - rhs_e) == 0

        lhs_a = iterate(flow, p, r)
        rhs_a = 0
        for b in range(r + 1):
            for k in range(r - b + 1):
                rhs_a += (
                    sp.binomial(r, b)
                    * stirling2(r - b, k)
                    * factorial(k)
                    * sp.diff(euler_binom(p, k), z, b)
                )
        assert sp.expand(lhs_a - rhs_a) == 0

    # A^2/2 contains the nonintegral coefficient 1/2 on E.
    assert sp.Rational(stirling2(2, 1), factorial(2)) == sp.Rational(1, 2)


def check_wronskian() -> None:
    x = sp.symbols("x")
    q = 2 + 3 * x + 5 * x**2 + 7 * x**3 + 11 * x**4 + 13 * x**5
    for rank in range(1, 6):
        matrix = sp.Matrix(
            [[sp.diff(x**j * q, x, i).subs(x, 0) for j in range(rank)] for i in range(rank)]
        )
        expected = sp.prod(factorial(j) for j in range(rank)) * q.subs(x, 0) ** rank
        assert matrix.det() == expected
        divided = sp.diag(*[sp.Rational(1, factorial(i)) for i in range(rank)]) * matrix
        assert divided.det() == q.subs(x, 0) ** rank


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (root / "T4-RH-MULTILEVEL-THETA-ROY-HASSE-TRANSFER-AUDIT.md").read_text(encoding="utf-8")
    for anchor in [
        "RH_REPEATED_THETA_IS_ROY_DERIVATION:                 FALSE",
        "TRANSFERABLE_GAIN_VS_COMPLEXITY_PARADIGM:            TRUE",
        "CONFLUENT_WRONSKIAN_MULTIPLICITY_SIMULATION:          PROVED",
        "RELATION/CONORMAL DESCENT:                           STILL OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ]:
        assert anchor in text


def main() -> None:
    check_hasse_laws()
    check_euler_stirling_and_mixed_flow()
    check_wronskian()
    check_document_contract()
    print("T4_RH_MULTILEVEL_THETA_ROY_HASSE_TRANSFER: PASS")
    print("RH_THETA_CHAIN_TO_ROY_OPERATOR: NO LITERAL IDENTIFICATION")
    print("TRANSFER: GAIN_VS_COMPLEXITY_BUDGET + EXACT STIRLING/WRONSKIAN PACKAGE")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
