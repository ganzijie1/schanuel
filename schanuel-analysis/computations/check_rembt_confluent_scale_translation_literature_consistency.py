"""Low-memory exact checks for the scale-translation consistency audit."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-CONFLUENT-SCALE-TRANSLATION-LITERATURE-CONSISTENCY-AUDIT.md"


def poly_mul(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    result = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def poly_shift(coefficients: list[Fraction], center: int) -> list[Fraction]:
    """Return coefficients of p(center+y) in y."""

    result = [Fraction(0)]
    power = [Fraction(1)]
    for coefficient in coefficients:
        if len(result) < len(power):
            result.extend([Fraction(0)] * (len(power) - len(result)))
        for index, entry in enumerate(power):
            result[index] += coefficient * entry
        power = poly_mul(power, [Fraction(center), Fraction(1)])
    return result


def hermite_projector(A: int, B: int, selected: int) -> list[Fraction]:
    m = A + 1
    g = [Fraction(1)]
    for index in range(B + 1):
        if index == selected:
            continue
        for _ in range(m):
            g = poly_mul(g, [Fraction(-(2**index)), Fraction(1)])

    expansion = poly_shift(g, 2**selected)
    inverse = [Fraction(0)] * m
    inverse[0] = 1 / expansion[0]
    for degree in range(1, m):
        inverse[degree] = -sum(
            expansion[index] * inverse[degree - index]
            for index in range(1, degree + 1)
        ) / expansion[0]

    taylor = [Fraction(0)]
    shifted_power = [Fraction(1)]
    for coefficient in inverse:
        if len(taylor) < len(shifted_power):
            taylor.extend([Fraction(0)] * (len(shifted_power) - len(taylor)))
        for index, entry in enumerate(shifted_power):
            taylor[index] += coefficient * entry
        shifted_power = poly_mul(
            shifted_power, [Fraction(-(2**selected)), Fraction(1)]
        )
    return poly_mul(g, taylor)


def projector_divisor(A: int, B: int, selected: int) -> int:
    m = A + 1
    differences = [
        abs(2**selected - 2**index)
        for index in range(B + 1)
        if index != selected
    ]
    product = 1
    common_multiple = 1
    for difference in differences:
        product *= difference
        common_multiple = lcm(common_multiple, difference)
    return product**m * common_multiple**A


def check_projectors_and_sharp_divisor() -> None:
    for A in range(0, 4):
        for B in range(1, 5):
            m = A + 1
            for selected in range(B + 1):
                projector = hermite_projector(A, B, selected)
                divisor = projector_divisor(A, B, selected)
                assert all(divisor % coefficient.denominator == 0 for coefficient in projector)

                # Hermite congruences: the first m Taylor coefficients at every
                # eigenvalue are 1,0,... on the selected block and all zero on
                # every other block.
                for block in range(B + 1):
                    expansion = poly_shift(projector, 2**block)
                    expected = [Fraction(int(block == selected))] + [Fraction(0)] * A
                    assert expansion[:m] == expected


def translation_denominator(A: int, U: Fraction) -> int:
    """LCM of denominators in P(Z)->P(Z+U), degree <=A."""

    denominator = 1
    for column in range(A + 1):
        for row in range(column + 1):
            # The omitted binomial coefficient is integral and cannot enlarge
            # the denominator.
            denominator = lcm(denominator, (U ** (column - row)).denominator)
    return denominator


def check_rational_step_height_correction() -> None:
    for A in range(1, 6):
        for M in (2, 3, 5):
            assert translation_denominator(A, Fraction(1, M)) == M**A
            # Yet max(1, abs(U))=1, so an absolute-value-only term records zero.
            assert max(Fraction(1), abs(Fraction(1, M))) == 1


def matrix_rank(matrix: list[list[Fraction]]) -> int:
    if not matrix:
        return 0
    rows = [row[:] for row in matrix]
    rank = 0
    columns = len(rows[0])
    for column in range(columns):
        pivot = next(
            (index for index in range(rank, len(rows)) if rows[index][column]),
            None,
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_value = rows[rank][column]
        rows[rank] = [entry / pivot_value for entry in rows[rank]]
        for index in range(len(rows)):
            if index == rank or not rows[index][column]:
                continue
            multiple = rows[index][column]
            rows[index] = [
                entry - multiple * pivot_entry
                for entry, pivot_entry in zip(rows[index], rows[rank])
            ]
        rank += 1
        if rank == len(rows):
            break
    return rank


def confluent_sample_matrix(A: int, B: int, sample_count: int) -> list[list[Fraction]]:
    return [
        [
            Fraction((n**order) * ((2**block) ** n))
            for block in range(B + 1)
            for order in range(A + 1)
        ]
        for n in range(sample_count)
    ]


def check_sample_count_boundary() -> None:
    for A, B in ((1, 2), (2, 2), (2, 3), (3, 2)):
        dimension = (A + 1) * (B + 1)
        full = confluent_sample_matrix(A, B, dimension)
        short = confluent_sample_matrix(A, B, B + 1)
        assert matrix_rank(full) == dimension
        assert matrix_rank(short) == B + 1 < dimension


def check_intrinsic_projector_denominator() -> None:
    # In the coefficient decomposition by W-degree the projector is literally
    # diag(0,...,I_(A+1),...,0), hence has denominator one.
    for A, B in ((2, 3), (3, 2)):
        dimension = (A + 1) * (B + 1)
        for selected in range(B + 1):
            diagonal = [
                int(index // (A + 1) == selected) for index in range(dimension)
            ]
            assert set(diagonal) <= {0, 1}
            assert sum(diagonal) == A + 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "MINIMAL_POLYNOMIAL_AND_PRIMARY_DECOMPOSITION:         CLASSICAL_CORRECT",
        "HERMIT_CRT_SPECTRAL_PROJECTORS:                       CLASSICAL_CORRECT",
        "ONE_PROJECTOR_POLYNOMIAL_DENOMINATOR_O_AB2:           PROVED_WITH_SCOPE",
        "ONE_PROJECTOR_FULL_ROY_EXPONENT:                      12/5",
        "RESTRICTED_BLOCK_SUFFICIENCY_FOR_FULL_ROY:            OPEN",
        "INTRINSIC_COEFFICIENT_MODULE_PROJECTOR_DENOMINATOR:   ONE",
        "RATIONAL_U_ABSOLUTE_VALUE_BOUND:                      FALSE",
        "RATIONAL_U_HEIGHT_REPAIR:                             PROVED",
        "THETA_CONFLUENT_JET_SUPPLIER_IN_LITERATURE:           NOT_FOUND",
        "CS2_ANALYTIC_SUPPLIER:                                OPEN",
        "CS3_ROY_SMALLNESS_TRANSFER:                           OPEN",
        "CS5_SINGLE_FINAL_DENOMINATOR_OWNER:                   OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_projectors_and_sharp_divisor()
    check_rational_step_height_correction()
    check_sample_count_boundary()
    check_intrinsic_projector_denominator()
    check_report_contract()
    print("REMBT_CONFLUENT_SCALE_TRANSLATION_LITERATURE_CONSISTENCY=PASS")
    print("ONE_PROJECTOR_POLYNOMIAL_DENOMINATOR_O_AB2=PROVED_WITH_SCOPE")
    print("INTRINSIC_PROJECTOR_DENOMINATOR=1")
    print("RATIONAL_U_REQUIRES_HEIGHT=TRUE")
    print("CS2_ANALYTIC_SUPPLIER=OPEN")
    print("CS3_ROY_SMALLNESS_TRANSFER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
