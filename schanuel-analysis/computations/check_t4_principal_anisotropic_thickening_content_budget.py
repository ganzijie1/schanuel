#!/usr/bin/env python3
"""Exact checks for the principal anisotropic thickening content budget."""

from __future__ import annotations

from fractions import Fraction
from math import lcm
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRINCIPAL-ANISOTROPIC-THICKENING-CONTENT-BUDGET-AUDIT.md"
V = sp.symbols("V")


def denominator(matrix: sp.MatrixBase) -> int:
    out = 1
    for value in matrix:
        out = lcm(out, int(sp.denom(value)))
    return out


def layer_matrix(d: int, hmax: int, c: int) -> sp.Matrix:
    f = c * V**d + sum((k + 3) * V**k for k in range(d))
    columns = []
    for h in range(hmax):
        for k in range(d):
            polynomial = sp.expand(f**h * V**k)
            columns.append(
                [polynomial.coeff(V, degree) for degree in range(d * hmax)]
            )
    return sp.Matrix(columns).T


def check_layer_lattice() -> None:
    for c in (2, 3, 5):
        for d in range(1, 5):
            for hmax in range(1, 7):
                matrix = layer_matrix(d, hmax, c)
                expected = c ** (d * hmax * (hmax - 1) // 2)
                assert matrix.det() == expected
                inverse_denominator = denominator(matrix.inv())
                assert c ** (d * (hmax - 1)) % inverse_denominator == 0


def normal_remainder(polynomial: sp.Expr, f: sp.Expr) -> sp.Expr:
    return sp.rem(sp.Poly(polynomial, V, domain=sp.QQ), sp.Poly(f, V, domain=sp.QQ)).as_expr()


def check_normal_denominators() -> None:
    # Fixed nonmonic normal equations; c^B is a deliberately coarse common
    # clearing factor for every monomial through normal degree B.
    examples = (
        (2, 2 * V**2 + 3 * V + 5),
        (3, 3 * V**3 - 2 * V**2 + 4 * V - 7),
        (5, 5 * V**2 - 6 * V + 11),
    )
    for c, f in examples:
        for bound in range(1, 13):
            for degree in range(bound + 1):
                remainder = normal_remainder(V**degree, f)
                den = lcm(*(int(sp.denom(x)) for x in sp.Poly(remainder, V).all_coeffs()))
                assert c**bound % den == 0


def check_unimodular_normal_direction() -> None:
    # A primitive normal direction can be completed to a GL_2(Z) matrix.
    U = sp.symbols("U")
    top = U**4 - 2 * U**2 * V**2 + 3 * V**4
    direction = sp.Matrix([2, 1])
    completion = sp.Matrix([[1, 2], [0, 1]])
    assert completion.det() == 1
    assert completion[:, 1] == direction
    c = sp.expand(top.subs({U: 2, V: 1}))
    transformed = sp.expand(
        top.subs({U: U + 2 * V, V: V}, simultaneous=True)
    )
    assert sp.Poly(transformed, V).LC() == c != 0


def check_budget() -> None:
    t1 = Fraction(3, 5)
    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    exponent = rho + max(t1, rho)
    assert exponent == Fraction(33, 25)
    assert u - exponent == Fraction(3, 100)
    assert exponent < u


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "fixed-principal anisotropic normal-form denominator       PROVED",
        "exact f-adic layer determinant                            PROVED",
        "selected rank-r exterior content bound                    PROVED",
        "active exponent 2rho=33/25<u=27/20                       PROVED",
        "literal four-face moving identification                   OPEN",
        "actual T2 weighted exterior comparison                    OPEN",
        "Gate I / Schanuel                                         OPEN",
        "PrincipalMovingWeightedReturn",
    ):
        assert anchor in text, anchor


def main() -> None:
    check_layer_lattice()
    check_normal_denominators()
    check_unimodular_normal_direction()
    check_budget()
    check_report()
    print(
        {
            "layer_determinant": "c^(d H(H-1)/2)",
            "inverse_denominator_divides": "c^(d(H-1))",
            "normal_remainder_denominator": "divides c^B",
            "selected_exterior_loss_exponent": "33/25",
            "budget_margin": "3/100",
            "literal_moving_weighted_return": "OPEN",
            "T4_PRINCIPAL_ANISOTROPIC_THICKENING_CONTENT_BUDGET": "PASS",
        }
    )


if __name__ == "__main__":
    main()
