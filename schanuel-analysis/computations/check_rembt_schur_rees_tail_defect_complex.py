"""Exact low-memory audit of the Schur--Rees tail defect complex."""

from __future__ import annotations

from fractions import Fraction
from math import factorial, gcd
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-SCHUR-REES-TAIL-DEFECT-COMPLEX-AUDIT.md"


def superfactorial(n: int) -> int:
    out = 1
    for k in range(n):
        out *= factorial(k)
    return out


def partitions(weight: int, max_length: int, ceiling: int | None = None):
    if max_length == 0:
        if weight == 0:
            yield ()
        return
    if weight == 0:
        yield ()
        return
    top = weight if ceiling is None else min(weight, ceiling)
    for first in range(top, 0, -1):
        for tail in partitions(weight - first, max_length - 1, first):
            yield (first,) + tail


def q_lambda(partition: tuple[int, ...], n: int) -> int:
    padded = partition + (0,) * (n - len(partition))
    numerator = 1
    for i, part in enumerate(padded, start=1):
        numerator *= factorial(part + n - i)
    value, remainder = divmod(numerator, superfactorial(n))
    assert remainder == 0
    return value


def complete_homogeneous(values: tuple[int, ...], max_degree: int) -> list[int]:
    # Coefficients of product_x (1-x*t)^(-1).
    coeff = [0] * (max_degree + 1)
    coeff[0] = 1
    for value in values:
        new = [0] * (max_degree + 1)
        for total in range(max_degree + 1):
            power = 1
            for used in range(total + 1):
                new[total] += coeff[total - used] * power
                power *= value
        coeff = new
    return coeff


def determinant_integer(matrix: list[list[int]]) -> int:
    n = len(matrix)
    if n == 0:
        return 1
    work = [row[:] for row in matrix]
    sign = 1
    previous = 1
    for column in range(n - 1):
        pivot = next((row for row in range(column, n) if work[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign *= -1
        pivot_value = work[column][column]
        for row in range(column + 1, n):
            for index in range(column + 1, n):
                work[row][index] = (
                    work[row][index] * pivot_value
                    - work[row][column] * work[column][index]
                ) // previous
        previous = pivot_value
        for row in range(column + 1, n):
            work[row][column] = 0
    return sign * work[-1][-1]


def schur_value(partition: tuple[int, ...], values: tuple[int, ...]) -> int:
    if not partition:
        return 1
    length = len(partition)
    max_index = max(partition[i] - i + length - 1 for i in range(length))
    h = complete_homogeneous(values, max_index)
    matrix = []
    for i in range(length):
        row = []
        for j in range(length):
            index = partition[i] - i + j
            row.append(0 if index < 0 else h[index])
        matrix.append(row)
    return determinant_integer(matrix)


def geometry(A: int, B: int) -> tuple[int, int, int, tuple[int, ...]]:
    r, s = A + 1, B + 1
    values = tuple(node for node in range(s) for _ in range(r))
    return r, s, r * s, values


def grouped_coefficients(A: int, B: int, max_weight: int) -> list[Fraction]:
    _, _, n, values = geometry(A, B)
    out = [Fraction(1)]
    for weight in range(1, max_weight + 1):
        coefficient = Fraction(0)
        for partition in partitions(weight, n):
            value = schur_value(partition, values)
            coefficient += Fraction(value * value, q_lambda(partition, n))
        out.append(coefficient)
    return out


def vp(value: int, prime: int) -> int:
    out = 0
    while value and value % prime == 0:
        value //= prime
        out += 1
    return out


def check_cell_denominators_and_maps() -> None:
    # q_lambda is the determinant of the based one-cell comparison.
    for n in range(2, 8):
        for weight in range(1, 7):
            for partition in partitions(weight, n):
                q = q_lambda(partition, n)
                assert q >= 1
                padded = partition + (0,) * (n - len(partition))
                direct = 1
                for i, part in enumerate(padded, start=1):
                    for step in range(1, part + 1):
                        direct *= n - i + step
                assert q == direct


def check_small_geometries() -> dict[tuple[int, int], tuple[int, ...]]:
    expected = {
        (1, 1): (1, 1, 15, 5, 560, 5040, 75600, 18900, 2851200),
        (1, 2): (1, 1, 35, 35, 280, 28, 145530, 121275, 1210809600),
        (2, 1): (1, 2, 70, 280, 105, 280, 970200, 5174400, 134534400),
    }
    actual: dict[tuple[int, int], tuple[int, ...]] = {}
    for pair in expected:
        coefficients = grouped_coefficients(*pair, max_weight=8)
        denominators = tuple(value.denominator for value in coefficients)
        actual[pair] = denominators
        assert denominators == expected[pair], (pair, coefficients, denominators)
    return actual


def check_unbounded_one_row_defect() -> None:
    # For (A,B)=(1,1), values=(0,0,1,1), hence s_(d)=d+1 and
    # q_(d)=(4)_d=(d+3)!/3!.  Reduced cell denominators are unbounded.
    values = geometry(1, 1)[3]
    previous_max = 1
    for degree in range(1, 31):
        partition = (degree,)
        assert schur_value(partition, values) == degree + 1
        coefficient = Fraction((degree + 1) ** 2, q_lambda(partition, 4))
        previous_max = max(previous_max, coefficient.denominator)
    assert previous_max > 10**20

    # The same phenomenon occurs for (2,1): three zeroes and three ones.
    values = geometry(2, 1)[3]
    for degree in range(1, 15):
        assert schur_value((degree,), values) == (degree + 1) * (degree + 2) // 2


def check_local_lengths() -> None:
    # Exact p-length of one evaluated cell is v_p(q)-min(v_p(q),2v_p(s)).
    _, _, n, values = geometry(1, 1)
    degree = 10
    q = q_lambda((degree,), n)
    s = schur_value((degree,), values)
    coefficient = Fraction(s * s, q)
    for prime in (2, 3, 5, 7, 11, 13):
        expected = max(0, vp(q, prime) - 2 * vp(s, prime))
        assert vp(coefficient.denominator, prime) == expected

    # Along even one-row degrees, s_(d)=d+1 is odd and the 2-length is
    # v_2((d+3)!/6).  Its cumulative growth is quadratic in the cutoff.
    totals = []
    for cutoff in (32, 64, 128):
        total = sum(
            vp(q_lambda((degree,), 4), 2)
            for degree in range(2, cutoff + 1, 2)
        )
        totals.append(total)
        assert cutoff * cutoff // 8 < total < cutoff * cutoff
    assert totals[0] < totals[1] < totals[2]


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "SCHUR_REES_TRUNCATED_TAIL_COMPLEX:                   CONSTRUCTED",
        "LAMBDA_ZERO_LAYER_OWNER:                             C_F(n)",
        "NONZERO_CELL_LOCAL_LENGTH:                           v_p(q_lambda/gcd(q_lambda,s_lambda(a)s_lambda(b)))",
        "FULL_TAIL_PERFECT_OVER_Z:                            FALSE",
        "FULL_TAIL_TOTAL_LOCAL_LENGTH_FINITE:                 FALSE",
        "TAIL_DEFECT_O_N_27_OVER_20:                          FALSE_WITHOUT_CUTOFF_OR_NUCLEAR_COMPLETION",
        "FORMAL_GESD_POLYNOMIAL_IDENTIFIED_WITH_REES_FAMILY:  FALSE",
        "PADIC_LOG2_SAME_OBJECT_USED:                         FALSE",
        "BASED_MAP_TO_ACTUAL_FULL_GESD:                       OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_cell_denominators_and_maps()
    denominators = check_small_geometries()
    check_unbounded_one_row_defect()
    check_local_lengths()
    check_report_contract()
    print("REMBT_SCHUR_REES_TAIL_DEFECT_COMPLEX=PASS")
    for pair, values in denominators.items():
        print(f"GROUPED_DENOMINATORS_{pair}={values}")
    print("FULL_TAIL_TOTAL_LOCAL_LENGTH=INFINITE")
    print("BASED_MAP_TO_ACTUAL_FULL_GESD=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
