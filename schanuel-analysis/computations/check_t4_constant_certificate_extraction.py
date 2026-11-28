#!/usr/bin/env python3
"""Low-memory exact checks for constant-certificate extraction."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CONSTANT-CERTIFICATE-EXTRACTION-AUDIT.md"
X = sp.symbols("X")


def operator_matrix(a_degree: int, depth: int, node: int = 3) -> sp.Matrix:
    rows = []
    for h in range(depth):
        for d in range(a_degree + 1):
            row = []
            for j in range(depth):
                for i in range(a_degree + 1):
                    k = i - d
                    if 0 <= k <= h:
                        value = (
                            node**j
                            * sp.binomial(h, k)
                            * factorial(i)
                            // factorial(d)
                            * j ** (h - k)
                        )
                    else:
                        value = 0
                    row.append(value)
            rows.append(row)
    return sp.Matrix(rows)


def expected_smith(a_degree: int, depth: int) -> list[int]:
    return sorted(
        3**j * factorial(j)
        for _ in range(a_degree + 1)
        for j in range(depth)
    )


def moment_row_reduction(a_degree: int, depth: int) -> tuple[sp.Matrix, sp.Matrix]:
    """Return U and the direct moment target with U*J=target."""
    size = depth * (a_degree + 1)
    transform = sp.zeros(size)
    target = sp.zeros(size)
    for h in range(depth):
        for d in range(a_degree + 1):
            out_row = h * (a_degree + 1) + d
            for k in range(min(h, a_degree - d) + 1):
                in_row = (h - k) * (a_degree + 1) + d + k
                transform[out_row, in_row] = (
                    (-1) ** k
                    * sp.binomial(h, k)
                    * factorial(d + k)
                    // factorial(d)
                )
            for j in range(depth):
                target[out_row, j * (a_degree + 1) + d] = 3**j * j**h
    return transform, target


def smith_checks() -> None:
    for a_degree in range(0, 3):
        for depth in range(1, 7):
            matrix = operator_matrix(a_degree, depth)
            transform, target = moment_row_reduction(a_degree, depth)
            assert transform.det() == 1
            assert transform * matrix == target
            normal = smith_normal_form(matrix, domain=ZZ)
            diagonal = sorted(
                abs(int(normal[i, i])) for i in range(normal.rows)
            )
            assert diagonal == expected_smith(a_degree, depth)

            determinant = (
                3 ** (depth * (depth - 1) // 2)
                * sp.prod(factorial(j) for j in range(depth))
            ) ** (a_degree + 1)
            assert abs(int(matrix.det())) == determinant


def extraction_row(a_degree: int, depth: int) -> tuple[sp.Matrix, list[int]]:
    polynomial = sp.expand(
        (-1) ** (depth - 1) * sp.prod(X - j for j in range(1, depth))
    )
    coefficients = [int(polynomial.coeff(X, h)) for h in range(depth)]
    row = sp.zeros(1, depth * (a_degree + 1))
    for h in range(depth):
        for k in range(min(a_degree, h) + 1):
            n = h - k
            row[0, n * (a_degree + 1) + k] += (
                (-1) ** k
                * factorial(h)
                // factorial(n)
                * coefficients[h]
            )
    return row, coefficients


def extraction_checks() -> None:
    for a_degree in range(0, 5):
        for depth in range(1, 8):
            matrix = operator_matrix(a_degree, depth)
            row, coefficients = extraction_row(a_degree, depth)
            target = sp.zeros(1, matrix.cols)
            target[0, 0] = factorial(depth - 1)
            assert row * matrix == target

            nonzero = [abs(int(value)) for value in row if value]
            content = 0
            for value in nonzero:
                content = gcd(content, value)
            assert content == 1

            exact_l1 = sum(nonzero)
            formula_l1 = sum(
                abs(coefficients[h])
                * sum(
                    factorial(h) // factorial(h - k)
                    for k in range(min(a_degree, h) + 1)
                )
                for h in range(depth)
            )
            assert exact_l1 == formula_l1
            assert sum(abs(value) for value in coefficients) == factorial(depth)
            assert exact_l1 <= factorial(depth) * depth * factorial(depth - 1)

            # The first inverse row has denominator exactly (H-1)!.
            inverse_row = matrix.inv()[0, :]
            denominator = 1
            for value in inverse_row:
                denominator = sp.ilcm(denominator, int(sp.denom(value)))
            assert denominator == factorial(depth - 1)


def counterexample_checks() -> None:
    # A=1,H=2: P=(-3-2Z)+(1+Z)W gives q0=V, q1=3V+4.
    matrix = operator_matrix(1, 2)
    source = sp.Matrix([-3, -2, 1, 1])
    output = matrix * source
    assert list(output) == [0, 1, 4, 3]
    coefficient_rows = sp.Matrix([[0, 1], [4, 3]])
    assert coefficient_rows.det() == -4
    V = sp.symbols("V")
    q0, q1 = V, 3 * V + 4
    assert abs(int(sp.resultant(q0, q1, V))) == 4
    assert sp.expand(q1 - 3 * q0) == 4
    assert gcd(*[abs(int(value)) for value in source]) == 1

    # A=2,H=3: primitive input, independent output rows, content exactly 2.
    matrix = operator_matrix(2, 3)
    source = sp.Matrix([5, 0, 2, -2, 0, -2, 3, -2, 0])
    output = matrix * source
    assert list(output) == [26, -18, -4, 30, -44, -6, 22, -96, -6]
    coefficient_rows = sp.Matrix(3, 3, list(output))
    assert coefficient_rows.det() == -1328
    assert gcd(*[abs(int(value)) for value in source]) == 1
    assert gcd(*[abs(int(value)) for value in output]) == 2


def budget_checks() -> None:
    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(33, 25) < u


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "OPERATOR_VANDERMONDE_SNF: (3^j*j!) repeated (A+1) times",
        "RATIONAL_RANK_FULL: PROVED",
        "MAXIMAL_MINOR_IDEAL_UNIT_FOR_H_GE_2: FALSE",
        "MINIMAL_UNIVERSAL_CONSTANT_MULTIPLIER: (H-1)!",
        "UNIVERSAL_PRIMITIVE_CONSTANT_EXTRACTION_FOR_H_GE_3: FALSE",
        "EXPLICIT_PRIMITIVE_EXTRACTION_ROW: PROVED",
        "RANK_INDEPENDENCE_IMPLIES_UNIT_IDEAL: FALSE",
        "PRIMITIVE_INPUT_IMPLIES_UNIT_OUTPUT_IDEAL: FALSE",
        "NONZERO_RESULTANT_IMPLIES_UNIT_IDEAL: FALSE",
        "NORM_PLUS_MINUS_ONE_CERTIFIES_A_UNIT: TRUE",
        "SAME_COMMONROY_INTEGER_EXTRACTION: CONDITIONAL_ON_ELIMINATION_IDEAL",
        "CONSTANT_CERTIFICATE_EXTRACTION: CONTROLLED_ISOGENY_ONLY",
        "LITERAL_Q_T4_CONSTANT_RETURN: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not read, cited, mined, or used",
    ):
        assert token in text, token


def main() -> None:
    smith_checks()
    extraction_checks()
    counterexample_checks()
    budget_checks()
    report_contract()
    print("operator-Vandermonde SNF: 3^j*j!, repeated A+1")
    print("minimal universal p_(0,0) multiplier: (H-1)!")
    print("explicit primitive extraction row and exact l1 height: verified")
    print("primitive/rank/resultant unit-ideal counterexamples: verified")
    print("2rho=33/25<u=27/20")
    print("T4_CONSTANT_CERTIFICATE_EXTRACTION_AUDIT: PASS")


if __name__ == "__main__":
    main()
