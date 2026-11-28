#!/usr/bin/env python3
"""Exact checks for the U=3 versus raw D_3 Roy-row audit."""

from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-T4-U3-D3-RAW-ROY-AUDIT.md"
X, Y, U = sp.symbols("X Y U")


def direction(poly: sp.Expr, slope: int) -> sp.Expr:
    return sp.expand(sp.diff(poly, X) + slope * Y * sp.diff(poly, Y))


def power_direction(poly: sp.Expr, slope: int, order: int) -> sp.Expr:
    out = poly
    for _ in range(order):
        out = direction(out, slope)
    return sp.expand(out)


def euler_u(poly: sp.Expr, order: int) -> sp.Expr:
    out = poly
    for _ in range(order):
        out = sp.expand(U * sp.diff(out, U))
    return out


def specialization_checks() -> None:
    multipliers = {
        (0, 0): 2 - U + U**2,
        (0, 2): 1 + 3 * U,
        (1, 0): -2 + U**2,
        (2, 1): U + 2 * U**3,
    }
    for slope in (1, 3, 5):
        specialized = sp.expand(sum(
            b.subs(U, slope) * X**k * Y**m
            for (m, k), b in multipliers.items()
        ))
        for node in range(4):
            for order in range(4):
                folded = sum(
                    b.subs(U, slope)
                    * power_direction(X**k * Y**m, slope, order).subs(
                        {X: node, Y: 2**node}
                    )
                    for (m, k), b in multipliers.items()
                )
                raw = power_direction(specialized, slope, order).subs(
                    {X: node, Y: 2**node}
                )
                assert sp.expand(folded - raw) == 0


def theta_weight_checks() -> None:
    for k in range(6):
        for ell in range(k + 1):
            for spectral_degree in range(6):
                coefficient = -3
                b = coefficient * U**spectral_degree
                actual = (
                    (-1) ** (k - ell)
                    * comb(k, ell)
                    * euler_u(b, k - ell).subs(U, 3)
                )
                expected = (
                    coefficient
                    * (-1) ** (k - ell)
                    * comb(k, ell)
                    * spectral_degree ** (k - ell)
                    * 3**spectral_degree
                )
                assert actual == expected


def pure_direction_counterexample() -> None:
    q = 3 * X**2 - 4 * X * (Y - 1) + (Y - 1) ** 2
    point = {X: 0, Y: 1}
    for slope in (1, 3):
        for order in range(3):
            assert power_direction(q, slope, order).subs(point) == 0

    n2 = sp.diff(q, X, 2).subs(point)
    ne = sp.diff(Y * sp.diff(q, Y), X).subs(point)
    e2 = (Y * sp.diff(Y * sp.diff(q, Y), Y)).subs(point)
    assert (n2, ne, e2) == (6, -4, 2)
    assert e2 != 0


def symmetric_power_checks() -> None:
    # Row a represents D^(q-a) D_3^a in the basis N^(q-i) E^i.
    for q in range(1, 8):
        rows = []
        for a in range(q + 1):
            symbol = sp.Poly(
                sp.expand((X + Y) ** (q - a) * (X + 3 * Y) ** a),
                X,
                Y,
            )
            rows.append([
                symbol.coeff_monomial(X ** (q - i) * Y**i)
                for i in range(q + 1)
            ])
        matrix = sp.Matrix(rows)
        assert matrix.rank() == q + 1
        assert abs(int(matrix.det())) == 2 ** (q * (q + 1) // 2)

        pure = sp.Matrix([rows[0], rows[-1]])
        assert pure.rank() == 2
        if q >= 2:
            assert pure.rank() < q + 1


def report_marker_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "U3_PURE_FOLD_IS_RAW_D3_OF_SPECIALIZED_POLYNOMIAL: TRUE",
        "B_MK_AT_3_ARE_AUTOMATICALLY_ORIGINAL_COEFFICIENTS: FALSE",
        "PURE_D_AND_D3_POWERS_GIVE_FULL_MIXED_JETS: FALSE",
        "MIXED_D_D3_COMPOSITIONS_GIVE_FULL_JETS_OVER_Q: TRUE",
        "EXISTING_RAW_D_SUPPLIER_AUTOMATICALLY_SUPPLIES_D3: FALSE",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in markers:
        assert marker in text


if __name__ == "__main__":
    specialization_checks()
    theta_weight_checks()
    pure_direction_counterexample()
    symmetric_power_checks()
    report_marker_checks()
    print("U3_D3_SPECIALIZATION_IDENTITY=PASS")
    print("THETA_EVALUATION_WEIGHTS=PASS")
    print("PURE_TWO_DIRECTION_ORDER2_COUNTEREXAMPLE=PASS")
    print("MIXED_TWO_DIRECTION_SYMMETRIC_POWER=PASS")
    print("SCHANUEL_PROVED=FALSE")
