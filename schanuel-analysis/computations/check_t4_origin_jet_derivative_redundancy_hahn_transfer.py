"""Exact checks for derivative redundancy and the Hahn base case."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, floor, prod
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-DERIVATIVE-REDUNDANCY-HAHN-TRANSFER-AUDIT.md"


def origin_matrix(A: int, B: int, rows: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0
                if i > k
                else factorial(k) // factorial(k - i) * j ** (k - i)
                for j in range(B + 1)
                for i in range(A + 1)
            ]
            for k in range(rows)
        ]
    )


def delta(A: int, B: int, rows: int) -> int:
    if rows == 0:
        return 1
    matrix = origin_matrix(A, B, rows)
    smith = matrix.snf()
    assert rows <= matrix.ncols()
    return prod(abs(int(smith[i, i])) for i in range(rows) if smith[i, i])


def gram_det(A: int, B: int, rows: int) -> int:
    if rows == 0:
        return 1
    matrix = origin_matrix(A, B, rows)
    return int((matrix * matrix.transpose()).det())


def energy(A: int, B: int, rows: int) -> int:
    divisor = delta(A, B, rows)
    determinant = gram_det(A, B, rows)
    assert determinant % divisor**2 == 0
    return determinant // divisor**2


def graded_content(A: int, B: int, degree: int) -> int:
    return delta(A, B, degree + 1) // delta(A, B, degree)


def multiplier(A: int, B: int, degree: int) -> Fraction:
    return Fraction(energy(A, B, degree + 1), energy(A, B, degree))


def hahn_multiplier(B: int, degree: int) -> Fraction:
    s = degree
    return Fraction(
        factorial(B + s + 1) * factorial(s) ** 2,
        (2 * s + 1) * factorial(B - s) * factorial(2 * s) ** 2,
    )


def falling(value: int, length: int) -> int:
    return prod(value - r for r in range(length))


def gram_polynomial_value(B: int, degree: int, x: int) -> Fraction:
    s = degree
    difference = sum(
        (-1) ** (s - k)
        * comb(s, k)
        * falling(x + k, s)
        * falling(x + k - B - 1, s)
        for k in range(s + 1)
    )
    return Fraction(factorial(s) * difference, factorial(2 * s))


def check_hahn_formula() -> None:
    for B in range(1, 10):
        for s in range(B + 1):
            assert graded_content(0, B, s) == factorial(s)
            assert multiplier(0, B, s) == hahn_multiplier(B, s)
            values = [gram_polynomial_value(B, s, x) for x in range(B + 1)]
            for degree in range(s):
                assert sum(values[x] * x**degree for x in range(B + 1)) == 0
            norm = sum(value * value for value in values)
            assert norm == hahn_multiplier(B, s) * factorial(s) ** 2
            if 2 * s <= B:
                assert hahn_multiplier(B, s) >= 1


def check_derivative_transfer() -> None:
    for A, B in ((2, 3), (4, 3), (6, 2), (8, 1)):
        n = (A + 1) * (B + 1)
        reduced_n = A * (B + 1)
        for s in range(1, min(n - 1, 12)):
            if s > reduced_n - 1:
                continue
            g = graded_content(A, B, s)
            reduced_g = graded_content(A - 1, B, s - 1)
            assert (s * reduced_g) % g == 0
            assert multiplier(A, B, s) >= multiplier(A - 1, B, s - 1)


def check_disjoint_derivative_windows() -> None:
    packets = (
        (5, 2, 5, ((0, 1), (2, 1), (4, 1))),
        (6, 3, 7, ((0, 2), (3, 2))),
        (8, 2, 8, ((0, 2), (3, 2), (6, 2))),
    )
    for A, B, s, windows in packets:
        occupied: set[int] = set()
        full_g = graded_content(A, B, s)
        weighted_sum = Fraction(0)
        unweighted_sum = Fraction(0)
        for r, a in windows:
            cells = set(range(r, r + a + 1))
            assert cells <= set(range(A + 1))
            assert not (occupied & cells)
            occupied |= cells
            assert 0 <= r <= s
            degree = s - r
            assert degree + 1 <= (a + 1) * (B + 1)

            core_g = graded_content(a, B, degree)
            numerator = falling(s, r) * core_g
            assert numerator % full_g == 0
            integer_coefficient = numerator // full_g
            assert integer_coefficient != 0
            core_q = multiplier(a, B, degree)
            weighted_sum += integer_coefficient**2 * core_q
            unweighted_sum += core_q

        full_q = multiplier(A, B, s)
        assert full_q >= weighted_sum
        assert weighted_sum >= unweighted_sum


def check_half_rate_reduction_arithmetic() -> None:
    # Finite exact packets check only the proved reduction, not the open
    # assertion that every half-rate core multiplier is at least one.
    for A, B, s in ((8, 2, 5), (10, 3, 7), (12, 4, 9)):
        a_star = (2 * (s + 1) + B) // (B + 1) - 1
        assert 0 <= a_star <= A
        assert 2 * (s + 1) <= (a_star + 1) * (B + 1)
        assert multiplier(A, B, s) >= multiplier(a_star, B, s)

        window_size = a_star + 1
        window_count = (A + 1) // window_size
        windows = [
            (h * window_size, a_star)
            for h in range(window_count)
            if h * window_size <= s
        ]
        full_g = graded_content(A, B, s)
        rhs = Fraction(0)
        for r, a in windows:
            degree = s - r
            assert 2 * (degree + 1) <= (a + 1) * (B + 1)
            core_g = graded_content(a, B, degree)
            numerator = falling(s, r) * core_g
            assert numerator % full_g == 0
            coefficient = numerator // full_g
            rhs += coefficient**2 * multiplier(a, B, degree)
        assert multiplier(A, B, s) >= rhs


def check_proved_region_and_late_scope() -> None:
    for A, B in ((2, 5), (4, 4), (8, 3), (12, 2)):
        n = (A + 1) * (B + 1)
        cutoff = A + floor(B / 2)
        assert cutoff < n
        for s in range(cutoff + 1):
            assert multiplier(A, B, s) >= 1

    # The theorem deliberately makes no claim in the late part of a packet.
    assert multiplier(2, 3, 8) < 1
    assert multiplier(4, 1, 7) < 1


def shift_and_multiplication(A: int, B: int) -> tuple[fmpz_mat, fmpz_mat, fmpz_mat]:
    n = (A + 1) * (B + 1)
    S = fmpz_mat(n, n)
    X = fmpz_mat(n, n)
    P = fmpz_mat(n, n)
    for j in range(B + 1):
        base = j * (A + 1)
        for i in range(A + 1):
            X[base + i, base + i] = j
            if i < A:
                X[base + i, base + i + 1] = i + 1
                S[base + i + 1, base + i] = 1
            if i == A:
                P[base + i, base + i] = 1
    return S, X, P


def check_truncated_weyl_relation() -> None:
    for A, B in ((2, 3), (4, 2)):
        S, X, P = shift_and_multiplication(A, B)
        n = (A + 1) * (B + 1)
        identity = fmpz_mat(n, n)
        for i in range(n):
            identity[i, i] = 1
        assert X * S - S * X == identity - (A + 1) * P

        rows = origin_matrix(A, B, A + 4)
        for k in range(1, A + 4):
            row_k = fmpz_mat([[rows[k, c] for c in range(n)]])
            row_previous = fmpz_mat([[rows[k - 1, c] for c in range(n)]])
            lhs = row_k * S
            rhs = k * row_previous * (identity - P)
            assert lhs == rhs


def check_active_exponents() -> None:
    # Powers are stored over 20.
    a, b, t, n = 24, 12, 27, 36
    assert max(a, b) == 24
    assert t > max(a, b)
    assert t - a == 3
    assert t - b == 15  # a_* ~ T/B
    assert a - (t - b) == 9  # number of disjoint half-rate windows
    assert n - t == 9  # the same exponent is n/T


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "DERIVATIVE_REDUNDANCY_TRANSFER_Q:                   PROVED",
        "DISJOINT_DERIVATIVE_WINDOW_INTEGER_SQUARE_BOUND:    PROVED",
        "CHARACTERISTIC_IDEAL_DIVISIBILITY:                  PROVED",
        "ORDINARY_VALUE_HAHN_MULTIPLIER_FORMULA:              PROVED",
        "MONOTONICITY_FOR_S_LE_A_PLUS_FLOOR_B_OVER_2:         PROVED",
        "HALF_RATE_HERMITE_CORE_MONOTONICITY:                 OPEN",
        "ACTIVE_T_INSIDE_PROVED_MONOTONICITY_REGION:          FALSE",
        "LOW_RATE_HERMITE_PLUECKER_MONOTONICITY:              OPEN",
        "ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_hahn_formula()
    check_derivative_transfer()
    check_disjoint_derivative_windows()
    check_half_rate_reduction_arithmetic()
    check_proved_region_and_late_scope()
    check_truncated_weyl_relation()
    check_active_exponents()
    check_report_contract()
    print("T4_ORIGIN_JET_DERIVATIVE_REDUNDANCY_HAHN_TRANSFER=PASS")
    print("MONOTONICITY_FOR_S_LE_A_PLUS_FLOOR_B_OVER_2=PROVED")
    print("DISJOINT_DERIVATIVE_WINDOW_INTEGER_SQUARE_BOUND=PROVED")
    print("HALF_RATE_HERMITE_CORE_MONOTONICITY=OPEN")
    print("LOW_RATE_HERMITE_PLUECKER_MONOTONICITY=OPEN")
    print("ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")
