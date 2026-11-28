#!/usr/bin/env python3
"""Exact checks for the monic moving restricted Roy--Hasse flag."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MONIC-MOVING-ROY-HASSE-FLAG-AUDIT.md"
U, V, t = sp.symbols("U V t")


def truncate_t(expression: sp.Expr, order: int) -> sp.Expr:
    return sp.series(sp.expand(expression), t, 0, order + 1).removeO().expand()


def monic_flag_matrix(f: sp.Expr, degree: int, height: int) -> sp.Matrix:
    """Rows are U^k coefficients in the monic remainder basis."""
    modulus = sp.Poly(sp.expand(f**height), U)
    columns = []
    for h in range(height):
        remainder = sp.rem(sp.Poly(sp.expand(f**h), U), modulus).as_expr()
        columns.append([sp.expand(remainder).coeff(U, k) for k in range(degree * height)])
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def primitive_flag_checks() -> None:
    examples = (
        (2, U**2 + (V + 1) * U + V**2 + 2),
        (3, U**3 - V * U**2 + (V**2 + 1) * U - 2 * V),
    )
    for degree, f in examples:
        for height in range(1, 7):
            matrix = monic_flag_matrix(f, degree, height)
            pivot_rows = [degree * h for h in range(height)]
            square = matrix.extract(pivot_rows, range(height))
            assert sp.expand(square.det()) == 1
            for prefix in range(1, height + 1):
                leading = square[:prefix, :prefix]
                assert sp.expand(leading.det()) == 1


def moving_translation_checks() -> None:
    f = U**2 - V
    tests = (sp.Integer(1), U, V, f, f**2 * (V + 2), U**5 + 3 * U * V)
    for order in range(0, 8):
        for expression in tests:
            forward = truncate_t(expression.subs(U, U + t), order)
            backward = truncate_t(forward.subs(U, U - t), order)
            assert sp.expand(backward - expression) == 0

        moved = truncate_t(f.subs(U, U + t), order)
        for h in range(1, 6):
            assert truncate_t((f**h).subs(U, U + t), order) == truncate_t(
                moved**h, order
            )

    # Translation in the monomial U-basis is triangular with unit diagonal.
    for rank in range(1, 9):
        translation = sp.zeros(rank)
        for column in range(rank):
            for row in range(column + 1):
                translation[row, column] = sp.binomial(column, row) * t ** (
                    column - row
                )
        assert translation.det() == 1
        inverse = translation.subs(t, -t)
        assert sp.simplify(translation * inverse) == sp.eye(rank)


def operator_jet_matrix(A: int, H: int, c: int = 3) -> sp.Matrix:
    """Rows (h,d), columns (j,i) for (partial+j)^h on Z^i at Z=V."""
    rows = []
    for h in range(H):
        for d in range(A + 1):
            row = []
            for j in range(H):
                for i in range(A + 1):
                    delta = i - d
                    if 0 <= delta <= h:
                        value = (
                            c**j
                            * sp.binomial(h, delta)
                            * factorial(i) // factorial(d)
                            * j ** (h - delta)
                        )
                    else:
                        value = 0
                    row.append(value)
            rows.append(row)
    return sp.Matrix(rows)


def operator_vandermonde_checks() -> None:
    for A in range(0, 4):
        for H in range(1, 5):
            matrix = operator_jet_matrix(A, H)
            determinant = abs(int(matrix.det()))
            base = 3 ** (H * (H - 1) // 2)
            for j in range(1, H):
                base *= factorial(j)
            assert determinant == base ** (A + 1)
            assert matrix.rank() == H * (A + 1)


def budget_checks() -> None:
    rho = Fraction(33, 50)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    assert rho + t1 == Fraction(63, 50) < u
    assert 2 * rho == Fraction(33, 25) < u


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "MONIC_RESTRICTED_REES_FLAG_PRIMITIVE: PROVED",
        "RESTRICTED_CONORMAL_READOUT_CONTENT: 1",
        "MOVING_FLAG_TRANSLATION_ISOMORPHISM: PROVED",
        "ALL_T_PREFIXES_COMPATIBLE: PROVED",
        "NEW_FLAG_SMITH_HEIGHT: 0",
        "ACTUAL_Q_T4_FLAG_PRESERVATION: OPEN",
        "ACTUAL_RETURNED_FACE_HOMOLOGY_PROJECTION: OPEN",
        "T2_WEIGHTED_EXTERIOR_IDENTIFICATION: OPEN",
        "TOTALIZED_MONIC_MOVING_ROY_FLAG: CANDIDATE_THEOREM",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not read, cited, mined, or used",
    ):
        assert token in text, token


def main() -> None:
    primitive_flag_checks()
    moving_translation_checks()
    operator_vandermonde_checks()
    budget_checks()
    report_contract()
    print("monic flag primitive minors: content 1")
    print("moving translation/inverse prefixes: orders 0..7")
    print("operator-Vandermonde ranks: A=0..3, H=1..4")
    print("rho+t1=63/50<u and 2rho=33/25<u")
    print("T4_MONIC_MOVING_ROY_HASSE_FLAG_AUDIT: PASS")


if __name__ == "__main__":
    main()
