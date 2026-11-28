"""Low-memory exact checks for CS-2 Roy/Wronskian/conormal alternatives."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-CS2-ROY-WRONSKIAN-CONORMAL-SUPPLIER-AUDIT.md"


def falling(value: int, order: int) -> int:
    if order > value:
        return 0
    return factorial(value) // factorial(value - order)


def roy_row_entry(A: int, B: int, m: int, h: int, i: int, j: int, U: Fraction) -> Fraction:
    del A, B
    return (2 ** (m * j)) * sum(
        comb(h, derivative)
        * falling(i, derivative)
        * ((m * U) ** (i - derivative))
        * (j ** (h - derivative))
        for derivative in range(min(h, i) + 1)
    )


def roy_matrix(A: int, B: int, K: int, U: Fraction = Fraction(1)) -> list[list[Fraction]]:
    return [
        [
            roy_row_entry(A, B, m, h, i, j, U)
            for j in range(B + 1)
            for i in range(A + 1)
        ]
        for m in range(B + 1)
        for h in range(K + 1)
    ]


def rank(matrix: list[list[Fraction]]) -> int:
    rows = [row[:] for row in matrix]
    if not rows:
        return 0
    result = 0
    for column in range(len(rows[0])):
        pivot = next(
            (index for index in range(result, len(rows)) if rows[index][column]),
            None,
        )
        if pivot is None:
            continue
        rows[result], rows[pivot] = rows[pivot], rows[result]
        pivot_value = rows[result][column]
        rows[result] = [entry / pivot_value for entry in rows[result]]
        for index in range(len(rows)):
            if index == result or not rows[index][column]:
                continue
            multiple = rows[index][column]
            rows[index] = [
                entry - multiple * pivot_entry
                for entry, pivot_entry in zip(rows[index], rows[result])
            ]
        result += 1
        if result == len(rows):
            break
    return result


def check_raw_rank_theorem() -> None:
    for A in range(1, 6):
        for B in range(1, 5):
            dimension = (A + 1) * (B + 1)
            for K in range(A + 1):
                actual = rank(roy_matrix(A, B, K))
                expected = min(dimension, (B + 1) * (K + 1))
                assert actual == expected, (A, B, K, actual, expected)

    exceptional = roy_matrix(1, 2, 1, Fraction(3, 4))
    assert len(exceptional) == len(exceptional[0]) == 6
    assert rank(exceptional) == 5


def poly_mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def poly_derivative(coefficients, order):
    result = coefficients[:]
    for _ in range(order):
        result = [(index + 1) * result[index + 1] for index in range(len(result) - 1)]
    return result


def evaluate(coefficients, point):
    value = 0
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value


def check_wronskian_identity_and_data_rank() -> None:
    q = [3, -2, 5, 1, 4, -1, 2]
    point = 2
    for r in range(1, 6):
        table = []
        for derivative in range(r):
            row = []
            for power in range(r):
                column = poly_mul(([0] * power) + [1], q)
                divided = poly_derivative(column, derivative)
                row.append(Fraction(evaluate(divided, point), factorial(derivative)))
            table.append(row)
        q0 = evaluate(q, point)
        # Fraction-free determinant, tiny matrices only.
        determinant = Fraction(1)
        work = [row[:] for row in table]
        sign = 1
        for column in range(r):
            pivot = next(index for index in range(column, r) if work[index][column])
            if pivot != column:
                work[column], work[pivot] = work[pivot], work[column]
                sign *= -1
            pivot_value = work[column][column]
            determinant *= pivot_value
            for j in range(column, r):
                work[column][j] /= pivot_value
            for i in range(column + 1, r):
                multiple = work[i][column]
                for j in range(column, r):
                    work[i][j] -= multiple * work[column][j]
        determinant *= sign
        assert determinant == q0**r

        # The vectorized table is a linear image of only r input Hasse jets.
        # Its coefficient matrix contains the original jet vector as j=0.
        coefficient_map = []
        for derivative in range(r):
            for power in range(r):
                row = [Fraction(0)] * r
                for a in range(derivative + 1):
                    if a <= power:
                        row[derivative - a] += Fraction(comb(power, a) * point ** (power - a))
                coefficient_map.append(row)
        assert rank(coefficient_map) == r


def check_height_bound_numerically() -> None:
    for A, B in ((3, 3), (4, 3), (5, 4)):
        matrix = roy_matrix(A, B, A)
        maximum_bits = max(abs(int(entry)).bit_length() for row in matrix for entry in row)
        # A deliberately coarse explicit version of (2.1), in base-2 bits.
        bound = (
            B * B
            + 2 * A
            + A * max(1, (A + B + 2).bit_length())
            + A * max(1, (B + 2).bit_length())
            + (A + 1).bit_length()
        )
        assert maximum_bits <= bound


def check_active_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    rho = Fraction(33, 50)
    assert s0 > t0
    assert s1 > t1
    assert t0 + t1 == Fraction(9, 5)
    assert max(2 * t1, t0) == Fraction(6, 5) < u
    assert t0 + 2 * t1 == Fraction(12, 5) > u
    assert rho + t1 == Fraction(63, 50) < t0 + t1
    assert Fraction(1, 10) + t1 == Fraction(7, 10) < t0 + t1
    assert t0 + u == Fraction(51, 20) > u


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "RAW_ROY_LJET_CONFLUENT_OBSERVATION_RANK:              FULL_IF_NONRESONANT",
        "RAW_ROY_LJET_HEIGHT_EXPONENT:                         6/5",
        "RAW_ROY_RECTANGLE_FITS_CURRENT_WINDOWS:               TRUE",
        "UNIFORM_ALL_NONZERO_U_RAW_RANK:                       FALSE",
        "EXCEPTIONAL_STEP_COUNTEREXAMPLE:                      (A,B,K,U)=(1,2,1,3/4)",
        "FLOW_COMPATIBLE_U_LOG2_RAW_FULL_RANK:                 TRUE",
        "RAW_MIXED_OBSERVATIONS_EQUAL_SPECTRAL_BLOCK_JETS:     FALSE",
        "WRONSKIAN_TABLE_LINEAR_DATA_RANK:                     r",
        "COORDINATE_MULTIPLES_GIVE_FREE_NEW_SMALLNESS:         FALSE",
        "K_BELOW_A_FULL_CONFLUENT_SUPPLY:                      IMPOSSIBLE",
        "SELECTED_GRAPH_CONORMAL_ROY_SMALLNESS:                OPEN",
        "CS2_RAW_OBSERVATION_SUPPLIER:                         CONDITIONAL",
        "CS2_LABELLED_GENERALIZED_EIGENJET_SUPPLIER:           OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_raw_rank_theorem()
    check_wronskian_identity_and_data_rank()
    check_height_bound_numerically()
    check_active_exponents()
    check_report_contract()
    print("REMBT_CS2_ROY_WRONSKIAN_CONORMAL_SUPPLIER=PASS")
    print("RAW_ROY_CONFLUENT_RANK=FULL_FOR_U1_TESTS")
    print("UNIFORM_ALL_NONZERO_U_RAW_RANK=FALSE")
    print("EXCEPTIONAL_U_3_OVER_4_RANK=5_OF_6")
    print("RAW_ROY_ROW_HEIGHT_EXPONENT=6/5")
    print("WRONSKIAN_LINEAR_DATA_RANK=r_NOT_r2")
    print("CS2_RAW_OBSERVATION_SUPPLIER=CONDITIONAL")
    print("CS2_LABELLED_GENERALIZED_EIGENJET_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
