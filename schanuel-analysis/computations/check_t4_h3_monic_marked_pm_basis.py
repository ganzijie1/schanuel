"""Exact low-memory audit of the marked PM-Basis recursion.

The variables are t=y and z=log(1+t).  Thus the input column is
(1,z,...,z^(s-1),-t^s)^T and its last coordinate is the monic marker.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm
from pathlib import Path

from check_t4_h3_newton_log_shifted_popov import (
    add_poly,
    approximant_basis,
    discrepancy,
    shifted_leading_position,
    shifted_row_degree,
    system_series,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-MONIC-MARKED-PM-BASIS-RECURSION-AUDIT.md"


def convolve_full(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    if not left or not right:
        return []
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right):
            if b:
                result[i + j] += a * b
    while result and result[-1] == 0:
        result.pop()
    return result


def row_times_series(
    row: list[list[Fraction]],
    series: list[list[Fraction]],
    order: int,
) -> list[Fraction]:
    result = [Fraction(0)] * order
    for poly, values in zip(row, series):
        for i, a in enumerate(poly):
            if i >= order or not a:
                continue
            for j, b in enumerate(values[: order - i]):
                if b:
                    result[i + j] += a * b
    return result


def mbasis(
    series: list[list[Fraction]], shift: list[int], order: int
) -> list[list[list[Fraction]]]:
    """The scalar M-Basis update for an arbitrary one-column series."""
    size = len(series)
    basis = [
        [[Fraction(1)] if row == column else [] for column in range(size)]
        for row in range(size)
    ]
    for degree in range(order):
        deltas = [discrepancy(row, series, degree) for row in basis]
        active = [index for index, value in enumerate(deltas) if value]
        assert active
        pivot = min(
            active,
            key=lambda index: (
                shifted_row_degree(basis[index], shift),
                shifted_leading_position(basis[index], shift),
                index,
            ),
        )
        pivot_row = [poly[:] for poly in basis[pivot]]
        pivot_delta = deltas[pivot]
        for row_index in active:
            if row_index == pivot:
                continue
            quotient = deltas[row_index] / pivot_delta
            basis[row_index] = [
                add_poly(basis[row_index][column], pivot_row[column], -quotient)
                for column in range(size)
            ]
        basis[pivot] = [([Fraction(0)] + poly if poly else [])
                        for poly in pivot_row]
    return basis


def matrix_product(
    left: list[list[list[Fraction]]],
    right: list[list[list[Fraction]]],
) -> list[list[list[Fraction]]]:
    size = len(left)
    result = [[[] for _ in range(size)] for _ in range(size)]
    for i in range(size):
        for j in range(size):
            entry: list[Fraction] = []
            for k in range(size):
                entry = add_poly(entry, convolve_full(left[i][k], right[k][j]))
            result[i][j] = entry
    return result


def is_marked_block(matrix: list[list[list[Fraction]]]) -> bool:
    last = len(matrix) - 1
    return (
        all(not matrix[row][last] for row in range(last))
        and matrix[last][last] == [Fraction(1)]
    )


def primitive_integer_rows(
    matrix: list[list[list[Fraction]]],
) -> tuple[list[list[list[Fraction]]], list[int]]:
    result = []
    grades = []
    last = len(matrix) - 1
    for row_index, row in enumerate(matrix):
        denominator = 1
        for poly in row:
            for value in poly:
                denominator = lcm(denominator, value.denominator)
        integer_coefficients = [
            int(value * denominator) for poly in row for value in poly
        ]
        content = 0
        for value in integer_coefficients:
            content = gcd(content, abs(value))
        assert content
        scale = Fraction(denominator, content)
        integral_row = [[scale * value for value in poly] for poly in row]
        assert all(value.denominator == 1 for poly in integral_row for value in poly)
        result.append(integral_row)
        marker = integral_row[last]
        grades.append(int(marker[0]) if len(marker) == 1 else 0)
    return result, grades


def verify_case(s: int) -> tuple[int, int, int, int]:
    total_order = s * s // 2
    first_order = total_order // 2
    second_order = total_order - first_order
    original_shift = [0] * s + [s - 1]
    full_series = system_series(s, total_order)

    first = approximant_basis(s, first_order)
    assert is_marked_block(first)
    first_shift = [shifted_row_degree(row, original_shift) for row in first]

    residual = [
        row_times_series(row, full_series, total_order)[
            first_order:total_order
        ]
        for row in first
    ]
    second = mbasis(residual, first_shift, second_order)
    assert is_marked_block(second)
    product = matrix_product(second, first)
    assert is_marked_block(product)

    for row in product:
        for degree in range(total_order):
            assert discrepancy(row, full_series, degree) == 0

    # Check the exact affine block law b=b_2 K_1+b_1 coefficient by coefficient.
    last = s
    for column in range(s):
        expected = first[last][column][:]
        for middle in range(s):
            expected = add_poly(
                expected,
                convolve_full(second[last][middle], first[middle][column]),
            )
        assert expected == product[last][column]

    first_integer, first_grades = primitive_integer_rows(first)
    second_integer, second_grades = primitive_integer_rows(second)
    naive_product = matrix_product(second_integer, first_integer)
    _, naive_grades = primitive_integer_rows(naive_product)
    rational_product_grade = primitive_integer_rows(product)[1][-1]

    g1 = first_grades[-1]
    g2 = second_grades[-1]
    raw_naive_marker = naive_product[-1][-1]
    assert raw_naive_marker == [Fraction(g1 * g2)]
    return g1, g2, naive_grades[-1], rational_product_grade


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "RATIONAL_MARKED_BLOCK_RECURSION:                    PROVED",
        "MONICITY_UNDER_RATIONAL_PM_PRODUCTS:                PROVED",
        "FACTORWISE_INTEGER_ROW_CLEARING_PRESERVES_GRADE_ONE: FALSE",
        "SUBQUADRATIC_GLOBAL_HEIGHT_BOUND:                   OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    failures = 0
    for s in range(4, 9):
        g1, g2, naive_grade, rational_grade = verify_case(s)
        if g1 * g2 != 1:
            failures += 1
        print(
            f"s={s} split={s*s//4}+{s*s//2-s*s//4} "
            f"factor_grades=({g1},{g2}) "
            f"naive_primitive_product_grade={naive_grade} "
            f"rational_product_primitive_grade={rational_grade}"
        )
    assert failures > 0
    check_report()
    print("MONIC_MARKED_PM_BASIS_RECURSION_CHECK: PASS")


if __name__ == "__main__":
    main()
