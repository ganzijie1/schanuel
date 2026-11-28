"""Exact checks for the Roy/principal-conormal based-factorization audit."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ROY-PRINCIPAL-CONORMAL-BASED-FACTORIZATION-AUDIT.md"


def delta(poly: sp.Expr, x: sp.Symbol, z: sp.Symbol, u: int = 1) -> sp.Expr:
    return sp.expand(u * sp.diff(poly, x) + sp.diff(poly, z))


def iterate(poly: sp.Expr, x: sp.Symbol, z: sp.Symbol, order: int,
            u: int = 1) -> sp.Expr:
    out = sp.expand(poly)
    for _ in range(order):
        out = delta(out, x, z, u)
    return sp.expand(out)


def theta(poly: sp.Expr, x: sp.Symbol, z: sp.Symbol, height: int) -> sp.Expr:
    return sp.expand(sum(x**h * iterate(poly, x, z, h) for h in range(height)))


def check_graded_identity() -> None:
    x, z = sp.symbols("x z")
    poly = 2 + 3*z + 5*z**2 + 7*z**3 + 11*z**4
    for height in range(1, 7):
        image = theta(poly, x, z, height)
        for h in range(height):
            coefficient = sp.expand(image).coeff(x, h)
            expected = iterate(poly, x, z, h).subs(x, 0)
            assert sp.expand(coefficient - expected) == 0


def check_transverse_diagonal() -> None:
    for u in (1, 2, 3, 5):
        for height in range(1, 9):
            diagonal = sp.diag(*(u**h for h in range(height)))
            assert diagonal.det() == u ** (height * (height - 1) // 2)


def check_constant_principal_flag_factorization() -> None:
    x, z = sp.symbols("x z")
    del z
    for u in (1, 2, 3):
        for height in range(1, 8):
            ordinary = sp.zeros(height)
            for i in range(height):
                for j in range(height):
                    ordinary[i, j] = iterate(x**j, x, sp.Symbol("z"), i, u).subs(x, 0)
            expected = sp.diag(*(factorial(j) * u**j for j in range(height)))
            assert ordinary == expected
            b_matrix = sp.diag(*(u**j for j in range(height)))
            factorial_columns = sp.diag(*(factorial(j) for j in range(height)))
            assert ordinary == b_matrix * factorial_columns


def falling(i: int, j: int) -> int:
    return factorial(i) // factorial(i - j)


def check_differential_coefficient_formula() -> None:
    x, z = sp.symbols("x z")
    coeffs = [1 + z, 2 - z + z**2, 3 + 2*z, z**3]
    packet = sum(x**j * coeffs[j] for j in range(len(coeffs)))
    for u in (1, 2, 3):
        for i in range(len(coeffs)):
            actual = iterate(packet, x, z, i, u).subs(x, 0)
            predicted = sum(
                falling(i, j) * u**j * sp.diff(coeffs[j], z, i - j)
                for j in range(i + 1)
            )
            assert sp.expand(actual - predicted) == 0


def check_theta_ambient_multiplier_sequence() -> None:
    x, z = sp.symbols("x z")
    # z^8 realizes nonzero derivatives through the checked range.
    poly = z**8
    image = theta(poly, x, z, 6)
    expected_sequence = []
    for i in range(6):
        ordinary = iterate(image, x, z, i).subs(x, 0)
        roy = iterate(poly, x, z, i).subs(x, 0)
        scalar = sum(falling(i, j) for j in range(i + 1))
        expected_sequence.append(scalar)
        assert sp.expand(ordinary - scalar * roy) == 0
    assert expected_sequence[:5] == [1, 2, 5, 16, 65]


def check_minimal_primitive_obstruction() -> None:
    x, z = sp.symbols("x z")
    poly = z
    image = theta(poly, x, z, 2)
    assert image == x + z
    graded = sp.Matrix([poly.subs(z, 0), sp.diff(poly, z).subs(z, 0)])
    ambient = sp.Matrix([
        image.subs({x: 0, z: 0}),
        iterate(image, x, z, 1).subs({x: 0, z: 0}),
    ])
    assert graded == sp.Matrix([0, 1])
    assert ambient == sp.Matrix([0, 2])
    # An integral scalar cannot send the nonprimitive subgroup 2Z onto Z.
    assert sp.gcd_list(list(ambient)) == 2
    assert sp.gcd_list(list(graded)) == 1


def check_independent_owners() -> None:
    for height in range(1, 9):
        factorial_owner = sp.prod(factorial(h) for h in range(height))
        row_factorial = sp.diag(*(factorial(h) for h in range(height)))
        assert row_factorial.det() == factorial_owner
        for u in (2, 3):
            transverse_owner = u ** (height * (height - 1) // 2)
            combined = sp.diag(*(factorial(h) * u**h for h in range(height)))
            assert combined.det() == factorial_owner * transverse_owner


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ROY_TO_PRINCIPAL_GRADED_FLAG:                         PROVED_IDENTITY",
        "SAME_RAW_COLUMNS_AND_PREFIXES:                        PROVED",
        "FACTORIAL_IN_GRADED_THETA_PLACEMENT:                  NONE",
        "CONORMAL_READOUT_TRANSVERSE_DIAGONAL:                 u^h",
        "AMBIENT_ORDINARY_ROWS_REALIZE_GRADED_EXTRACTION:      FALSE",
        "A_H_FACTORIZATION_IS_ACTUAL_THETA_FACTORIZATION:      FALSE",
        "MINIMAL_UNIT_TRANSVERSE_COUNTEREXAMPLE:               H=2_P=z",
        "CONORMAL_COLUMN_FACTORIAL_EQUALS_ROY_ROW_FACTORIAL:   DETERMINANT_ONLY",
        "AUTOMATIC_FACTORIAL_CANCELLATION:                     FALSE",
        "ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION:     OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_graded_identity()
    check_transverse_diagonal()
    check_constant_principal_flag_factorization()
    check_differential_coefficient_formula()
    check_theta_ambient_multiplier_sequence()
    check_minimal_primitive_obstruction()
    check_independent_owners()
    check_report_contract()
    print("T4_ROY_PRINCIPAL_CONORMAL_BASED_FACTORIZATION=PASS")
    print("ROY_TO_PRINCIPAL_GRADED_FLAG=IDENTITY")
    print("AMBIENT_ORDINARY_ROWS_REALIZE_GRADED_EXTRACTION=FALSE")
    print("FACTORIAL_OWNER_IDENTIFICATION=DETERMINANT_ONLY")
    print("TRANSVERSE_U_OWNER=U_TO_H_H_MINUS_1_OVER_2")
    print("ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()

