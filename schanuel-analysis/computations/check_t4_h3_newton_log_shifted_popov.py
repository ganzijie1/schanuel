"""Low-memory exact shifted approximant-basis audit for Newton--log systems."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-NEWTON-LOG-SHIFTED-POPOV-AUDIT.md"
NEG_INF = -10**9

EXPECTED_ARITHMETIC = {
    4: (1, 78_120),
    5: (1, 145_938_870),
    6: (2, 39_558_530_072_250),
    7: (1, 3_824_435_700_957_619_440),
    8: (81, 5_735_096_089_408_552_576_428_919_200),
    9: (864, 415_092_529_439_733_783_559_258_114_976_998_800),
    10: (
        35_831_808,
        14_967_286_577_422_704_980_939_517_253_851_863_986_427_035_962_600,
    ),
}


def trim(poly: list[Fraction]) -> list[Fraction]:
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def add_poly(
    left: list[Fraction], right: list[Fraction], scale: Fraction = Fraction(1)
) -> list[Fraction]:
    result = [Fraction(0)] * max(len(left), len(right))
    for index in range(len(result)):
        result[index] = (
            (left[index] if index < len(left) else 0)
            + scale * (right[index] if index < len(right) else 0)
        )
    return trim(result)


def convolve(
    left: list[Fraction], right: list[Fraction], order: int
) -> list[Fraction]:
    result = [Fraction(0)] * order
    for i, left_value in enumerate(left[:order]):
        if left_value == 0:
            continue
        for j, right_value in enumerate(right[: order - i]):
            result[i + j] += left_value * right_value
    return result


def system_series(s: int, order: int) -> list[list[Fraction]]:
    logarithm = [Fraction(0)] + [
        Fraction((-1) ** (degree - 1), degree)
        for degree in range(1, order)
    ]
    powers = [[Fraction(1)] + [Fraction(0)] * (order - 1)]
    for _ in range(1, s):
        powers.append(convolve(powers[-1], logarithm, order))
    endpoint = [Fraction(0)] * order
    if s < order:
        endpoint[s] = -1
    powers.append(endpoint)
    return powers


def shifted_row_degree(
    row: list[list[Fraction]], shift: list[int]
) -> int:
    degrees = [len(poly) - 1 + shift[index]
               for index, poly in enumerate(row) if poly]
    return max(degrees, default=NEG_INF)


def shifted_leading_position(
    row: list[list[Fraction]], shift: list[int]
) -> int:
    degree = shifted_row_degree(row, shift)
    return max(
        index for index, poly in enumerate(row)
        if poly and len(poly) - 1 + shift[index] == degree
    )


def discrepancy(
    row: list[list[Fraction]], series: list[list[Fraction]], degree: int
) -> Fraction:
    value = Fraction(0)
    for column, poly in enumerate(row):
        for poly_degree, coefficient in enumerate(poly):
            if poly_degree <= degree:
                value += coefficient * series[column][degree - poly_degree]
    return value


def approximant_basis(
    s: int, order: int | None = None
) -> list[list[list[Fraction]]]:
    """Scalar M-basis update, yielding an ordered shifted weak-Popov basis."""
    if order is None:
        order = s * s // 2
    size = s + 1
    shift = [0] * s + [s - 1]
    series = system_series(s, order)
    basis = [
        [[[Fraction(1)]] if row == column else [] for column in range(size)]
        for row in range(size)
    ]
    # Remove one accidental nesting from the diagonal initializer.
    basis = [
        [entry[0] if entry else [] for entry in row]
        for row in basis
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


def monomial_multiple(
    poly: list[Fraction], coefficient: Fraction, degree: int
) -> list[Fraction]:
    if not poly:
        return []
    return [Fraction(0)] * degree + [coefficient * value for value in poly]


def popov_reduce(
    basis: list[list[list[Fraction]]]
) -> list[list[list[Fraction]]]:
    """Reduce an ordered weak-Popov basis to canonical column-reduced form."""
    size = len(basis)
    while True:
        changed = False
        for pivot in range(size):
            pivot_poly = basis[pivot][pivot]
            pivot_degree = len(pivot_poly) - 1
            assert pivot_poly and pivot_poly[-1] == 1
            for row in range(size):
                if row == pivot:
                    continue
                while (
                    basis[row][pivot]
                    and len(basis[row][pivot]) - 1 >= pivot_degree
                ):
                    quotient_degree = (
                        len(basis[row][pivot]) - 1 - pivot_degree
                    )
                    quotient_lead = basis[row][pivot][-1]
                    basis[row] = [
                        add_poly(
                            basis[row][column],
                            monomial_multiple(
                                basis[pivot][column],
                                quotient_lead,
                                quotient_degree,
                            ),
                            -1,
                        )
                        for column in range(size)
                    ]
                    changed = True
        if not changed:
            return basis


def rational_rank(matrix: list[list[Fraction]]) -> int:
    work = [row[:] for row in matrix]
    row_count = len(work)
    column_count = len(work[0])
    rank = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(rank, row_count) if work[row][column]), None
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        value = work[rank][column]
        work[rank] = [entry / value for entry in work[rank]]
        for row in range(row_count):
            if row == rank or work[row][column] == 0:
                continue
            value = work[row][column]
            work[row] = [
                work[row][index] - value * work[rank][index]
                for index in range(column_count)
            ]
        rank += 1
    return rank


def primitive_row_stats(row: list[list[Fraction]]) -> tuple[int, int, int]:
    coefficients = [value for poly in row for value in poly]
    denominator = 1
    for value in coefficients:
        denominator = lcm(denominator, value.denominator)
    integers = [int(value * denominator) for value in coefficients]
    content = 0
    for value in integers:
        content = gcd(content, abs(value))
    assert content
    primitive = [value // content for value in integers]
    return denominator // content, max(abs(value) for value in primitive), content


def expected_profile(s: int) -> list[int]:
    if s % 2 == 0:
        degrees = [s // 2] * s
    else:
        half = s // 2
        degrees = [half + 1] * half + [half] * (half + 1)
    return degrees + [s - 1]


def balanced_prefix_profile(s: int, order: int) -> list[int]:
    quotient, remainder = divmod(order, s)
    return [quotient + 1] * remainder + [quotient] * (s - remainder) + [s - 1]


def verify_case(s: int) -> tuple[list[int], int, int, int, int]:
    order = s * s // 2
    shift = [0] * s + [s - 1]
    basis = popov_reduce(approximant_basis(s))
    series = system_series(s, order)
    for row in basis:
        for degree in range(order):
            assert discrepancy(row, series, degree) == 0

    degrees = [shifted_row_degree(row, shift) for row in basis]
    positions = [shifted_leading_position(row, shift) for row in basis]
    assert degrees == expected_profile(s)
    assert positions == list(range(s + 1))
    assert sum(degrees) - sum(shift) == order

    leading_matrix = []
    for row, degree in zip(basis, degrees):
        leading_matrix.append([
            poly[degree - shift[column]]
            if 0 <= degree - shift[column] < len(poly) else Fraction(0)
            for column, poly in enumerate(row)
        ])
    assert rational_rank(leading_matrix) == s + 1

    # Canonical Popov column condition: every off-pivot entry has lower degree
    # than the monic pivot in that column.
    for pivot in range(s + 1):
        pivot_degree = len(basis[pivot][pivot]) - 1
        assert basis[pivot][pivot][-1] == 1
        for row in range(s + 1):
            if row != pivot:
                assert len(basis[row][pivot]) - 1 < pivot_degree

    capped_dimension = sum(max(0, s - degree) for degree in degrees)
    assert capped_dimension == s * s + 1 - order

    # The divide-and-conquer prefix orders exhibit the same balanced staircase.
    prefix = order
    prefix_orders = set()
    while prefix > 1:
        prefix //= 2
        prefix_orders.add(prefix)
    for prefix_order in sorted(prefix_orders):
        prefix_basis = approximant_basis(s, prefix_order)
        prefix_degrees = [
            shifted_row_degree(row, shift) for row in prefix_basis
        ]
        assert prefix_degrees == balanced_prefix_profile(s, prefix_order)

    stats = [primitive_row_stats(row) for row in basis]
    max_denominator = max(item[0] for item in stats)
    max_height = max(item[1] for item in stats)
    anchor_grade, anchor_row_height, _ = stats[-1]
    assert (anchor_grade, anchor_row_height) == EXPECTED_ARITHMETIC[s]
    return degrees, max_denominator, max_height, anchor_grade, anchor_row_height


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "RATIONAL_SHIFTED_DEGREE_STAIRCASE_S4_TO_S10:       VERIFIED",
        "RATIONAL_POPOV_DEGREE_CONTROLS_INTEGER_HEIGHT:      FALSE",
        "INTEGRAL_GRADE_ONE_FROM_STANDARD_POPOV_THEORY:      NOT_PROVED",
        "DIVIDE_AND_CONQUER_MARKED_CONTENT_RECURRENCE:       OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    for s in range(4, 11):
        degrees, denominator, height, anchor_grade, anchor_height = verify_case(s)
        print(
            f"s={s} N={s*s//2} degrees={degrees} "
            f"max_row_den={denominator} max_primitive_height={height} "
            f"popov_anchor_grade={anchor_grade} "
            f"anchor_row_height={anchor_height}"
        )
    check_report()
    print("NEWTON_LOG_SHIFTED_POPOV_CHECK: PASS")


if __name__ == "__main__":
    main()
