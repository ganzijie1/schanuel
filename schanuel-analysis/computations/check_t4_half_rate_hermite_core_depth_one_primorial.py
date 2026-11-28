"""Exact checks for the depth-one half-rate Hermite primorial theorem."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, prod
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HALF-RATE-HERMITE-CORE-DEPTH-ONE-PRIMORIAL-AUDIT.md"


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


def primes_through(limit: int) -> list[int]:
    primes: list[int] = []
    for candidate in range(2, limit + 1):
        if all(candidate % p for p in primes if p * p <= candidate):
            primes.append(candidate)
    return primes


def check_depth_one_certificate() -> None:
    for B in range(1, 13):
        for d in range(1, B + 1):
            full_g = graded_content(1, B, d)
            assert graded_content(0, B, d) == factorial(d)
            assert graded_content(0, B, d - 1) == factorial(d - 1)
            assert factorial(d) % full_g == 0
            window_index = factorial(d) // full_g

            rhs = window_index**2 * (
                multiplier(0, B, d) + multiplier(0, B, d - 1)
            )
            assert multiplier(1, B, d) >= rhs
            assert multiplier(1, B, d) >= 1

            for prime in primes_through(d):
                assert window_index % prime == 0


def check_primorial_hahn_domination() -> None:
    primorial = 1
    primes = set(primes_through(35))
    exact_values: list[Fraction] = []
    for d in range(1, 36):
        if d in primes:
            primorial *= d
        endpoint = Fraction(2 * d, comb(2 * d - 2, d - 1))
        value = primorial**2 * endpoint
        exact_values.append(value)
        assert value >= 1
        assert endpoint == hahn_multiplier(d, d - 1)
    assert min(exact_values) == 2

    # The published theta(d)>.75d bound handles d>=36.  This rational
    # check records that the elementary final comparison is strict there:
    # exp(1.5d)>4^(d-1), already because exp(3/2)>4.
    # A positive Taylor truncation proves exp(3/2)>4 entirely rationally.
    exp_lower = sum(Fraction(3, 2) ** k / factorial(k) for k in range(7))
    assert exp_lower > 4


def check_memory_bounded_half_rate_packets() -> None:
    packets = (
        (0, 8),
        (1, 6),
        (2, 5),
        (3, 5),
        (4, 4),
        (5, 4),
        (6, 3),
        (8, 3),
        (10, 2),
        (12, 2),
    )
    for A, B in packets:
        n = (A + 1) * (B + 1)
        boundary = (n - 2) // 2
        for d in sorted({max(0, boundary - 2), max(0, boundary - 1), boundary}):
            assert 2 * (d + 1) <= n
            assert multiplier(A, B, d) >= 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "DEPTH_ONE_HALF_RATE_HERMITE_MONOTONICITY:           PROVED",
        "TWO_SINGLE_LAYER_INTEGER_SQUARE_CERTIFICATE:        PROVED",
        "PRIMORIAL_DIVIDES_DEPTH_ONE_WINDOW_INDEX:           PROVED",
        "PRIMORIAL_DOMINATES_TERMINAL_HAHN_LOSS:             PROVED",
        "HALF_RATE_COUNTEREXAMPLE_IN_AUDITED_PACKETS:         NONE_FOUND",
        "GENERAL_HALF_RATE_HERMITE_CORE_MONOTONICITY:         OPEN",
        "ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_depth_one_certificate()
    check_primorial_hahn_domination()
    check_memory_bounded_half_rate_packets()
    check_report_contract()
    print("T4_HALF_RATE_HERMITE_CORE_DEPTH_ONE_PRIMORIAL=PASS")
    print("DEPTH_ONE_HALF_RATE_HERMITE_MONOTONICITY=PROVED")
    print("GENERAL_HALF_RATE_HERMITE_CORE_MONOTONICITY=OPEN")
    print("HALF_RATE_COUNTEREXAMPLE_IN_AUDITED_PACKETS=NONE_FOUND")
    print("SCHANUEL_PROVED=FALSE")
