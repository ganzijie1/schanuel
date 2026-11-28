"""Full capped cross-row saturation at the half-split PM nodes.

The determinantal divisors are computed by python-flint SNF. Only the
diagonal form is retained; no large transformation matrices are constructed.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm
from pathlib import Path

from flint import fmpz, fmpz_mat

from check_t4_h3_monic_marked_pm_basis import (
    matrix_product,
    mbasis,
    row_times_series,
)
from check_t4_h3_newton_log_shifted_popov import (
    approximant_basis,
    shifted_row_degree,
    system_series,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-MARKED-PM-FULL-SATURATION-FITTING-AUDIT.md"

EXPECTED_ANCHOR_GRADES = {
    4: (1, 1, 1),
    5: (1, 8, 1),
    6: (1, 16, 2),
    7: (1, 36, 1),
    8: (1, 729, 81),
    9: (1, 7776, 864),
    10: (1, 23_219_011_584, 35_831_808),
}


def pm_factors(s: int):
    order = s * s // 2
    first_order = order // 2
    shift = [0] * s + [s - 1]
    series = system_series(s, order)

    first = approximant_basis(s, first_order)
    first_degrees = [shifted_row_degree(row, shift) for row in first]
    residual = [
        row_times_series(row, series, order)[first_order:order]
        for row in first
    ]
    second = mbasis(residual, first_degrees, order - first_order)
    final_degrees = [
        shifted_row_degree(row, first_degrees) for row in second
    ]
    product = matrix_product(second, first)
    return (
        (first, shift, first_degrees),
        (second, first_degrees, final_degrees),
        (product, shift, final_degrees),
    )


def primitive_capped_generators(
    basis: list[list[list[Fraction]]],
    input_shift: list[int],
    output_degrees: list[int],
    cap: int,
) -> tuple[list[list[int]], int]:
    """Flatten every predictable-degree multiple below the given cap."""
    column_bounds = [cap - value for value in input_shift]
    assert all(bound > 0 for bound in column_bounds)
    generators: list[list[int]] = []

    for row, degree in zip(basis, output_degrees):
        for power in range(max(0, cap - degree)):
            vector: list[Fraction] = []
            for poly, bound in zip(row, column_bounds):
                shifted = ([Fraction(0)] * power + poly) if poly else []
                assert len(shifted) <= bound
                vector.extend(
                    shifted + [Fraction(0)] * (bound - len(shifted))
                )

            denominator = 1
            for value in vector:
                denominator = lcm(denominator, value.denominator)
            integers = [int(value * denominator) for value in vector]
            content = 0
            for value in integers:
                content = gcd(content, abs(value))
            assert content
            generators.append([value // content for value in integers])

    marker_column = sum(column_bounds[:-1])
    assert marker_column + 1 == sum(column_bounds)
    return generators, marker_column


def determinantal_divisor(rows: list[list[int]]) -> int:
    matrix = fmpz_mat(rows)
    smith = matrix.snf()
    divisor = fmpz(1)
    rank = 0
    for index in range(min(smith.nrows(), smith.ncols())):
        diagonal = abs(smith[index, index])
        if diagonal:
            divisor *= diagonal
            rank += 1
    assert rank == len(rows)
    return int(divisor)


def marked_fitting_data(
    rows: list[list[int]], marker_column: int
) -> tuple[int, int, int, int, int]:
    marked_rows = [
        index for index, row in enumerate(rows) if row[marker_column]
    ]
    assert len(marked_rows) == 1
    marked_row = marked_rows[0]
    anchor_grade = abs(rows[marked_row][marker_column])

    unmarked = [
        [value for column, value in enumerate(row)
         if column != marker_column]
        for index, row in enumerate(rows)
        if index != marked_row
    ]
    full_divisor = determinantal_divisor(rows)
    kernel_divisor = determinantal_divisor(unmarked)
    marked_minor_content = anchor_grade * kernel_divisor
    assert marked_minor_content % full_divisor == 0
    saturated_grade = marked_minor_content // full_divisor
    return (
        anchor_grade,
        full_divisor,
        kernel_divisor,
        marked_minor_content,
        saturated_grade,
    )


def verify_case(s: int):
    records = []
    for label, data in zip(("P1", "P2", "P2P1"), pm_factors(s)):
        rows, marker = primitive_capped_generators(*data, cap=s)
        fitting = marked_fitting_data(rows, marker)
        records.append((label, len(rows), len(rows[0]), fitting))

    anchor_grades = tuple(record[3][0] for record in records)
    assert anchor_grades == EXPECTED_ANCHOR_GRADES[s]
    assert all(record[3][4] == 1 for record in records)

    if s == 4:
        # Concrete failure of scalar maximal-content multiplicativity.
        assert tuple(record[3][1] for record in records) == (144, 108, 81)
        assert 81 != 144 * 108
    return records


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "FULL_CAPPED_SATURATED_MARKED_GRADE_S4_TO_S10:       ONE",
        "MARKED_FITTING_QUOTIENT_FORMULA:                    PROVED",
        "SCALAR_DETERMINANTAL_CONTENT_MULTIPLICATIVITY:       FALSE",
        "ALL_S_INTERNAL_RESIDUAL_MARKED_PRIMITIVITY:          OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    for s in range(4, 11):
        records = verify_case(s)
        fields = []
        for label, row_count, column_count, fitting in records:
            grade, divisor, kernel_divisor, _, saturated_grade = fitting
            fields.append(
                f"{label}:{row_count}x{column_count},g0={grade},"
                f"sat={saturated_grade},"
                f"bits=({divisor.bit_length()},{kernel_divisor.bit_length()})"
            )
        print(f"s={s} " + " ".join(fields))
    check_report()
    print("MARKED_PM_FULL_SATURATION_FITTING_CHECK: PASS")


if __name__ == "__main__":
    main()
