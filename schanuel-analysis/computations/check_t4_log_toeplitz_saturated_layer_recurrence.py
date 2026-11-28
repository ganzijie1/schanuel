"""Exact checks for the log-Toeplitz saturated-layer recurrence audit."""

from __future__ import annotations

import sys
from math import comb, factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "computations"))

from check_t4_hasse_finite_difference_log_toeplitz_normal_form import (  # noqa: E402
    adjacent_exponent,
)


REPORT = ROOT / "T4-LOG-TOEPLITZ-SATURATED-LAYER-RECURRENCE-AUDIT.md"


def stirling_second(n: int, k: int) -> int:
    if n == k == 0:
        return 1
    if n == 0 or k < 0 or k > n:
        return 0
    table = [[0] * (k + 1) for _ in range(n + 1)]
    table[0][0] = 1
    for row in range(1, n + 1):
        for column in range(1, min(row, k) + 1):
            table[row][column] = (
                table[row - 1][column - 1]
                + column * table[row - 1][column]
            )
    return table[n][k]


def vp(number: int, prime: int) -> int:
    result = 0
    while number and number % prime == 0:
        result += 1
        number //= prime
    return result


def check_stirling_pascal_tail_recurrence() -> None:
    L = sp.symbols("L")
    cutoff = 14
    z_as_L = sp.exp(L).series(L, 0, cutoff).removeO() - 1
    for r in range(1, 5):
        for i in range(4):
            left = (z_as_L**r * L**i / factorial(i)).series(
                L, 0, cutoff
            ).removeO()
            right = sum(
                factorial(r)
                * stirling_second(h, r)
                * comb(i + h, i)
                * L ** (i + h)
                / factorial(i + h)
                for h in range(r, cutoff - i)
            )
            right = sp.series(right, L, 0, cutoff).removeO()
            assert sp.expand(left - right) == 0

    # First strict tail coefficient from (1.2).
    q, i, r = 7, 2, 3
    assert factorial(r) * stirling_second(q - i, r) * comb(q, i) == 3150


def check_consecutive_pascal_windows_are_unimodular() -> None:
    for q in range(1, 10):
        for layer in range(0, 8):
            matrix = sp.Matrix(
                [[comb(layer * q + row, column) for column in range(q)] for row in range(q)]
            )
            assert matrix.det() == 1
            assert all(entry.q == 1 for entry in matrix.inv())


def exponent_column(a: int, i: int, rank: int) -> sp.Matrix:
    z = sp.symbols("z")
    series = ((1 + z) ** a * sp.log(1 + z) ** i / factorial(i)).series(
        z, 0, rank
    ).removeO()
    return sp.Matrix([factorial(n) * sp.expand(series).coeff(z, n) for n in range(rank)])


def theta_sequence_step(sequence: sp.Matrix, a: int) -> sp.Matrix:
    return sp.Matrix(
        [sequence[n + 1] + (n - a) * sequence[n] for n in range(sequence.rows - 1)]
    )


def check_theta_cascade() -> None:
    rank = 20
    B, q = 4, 3
    factors = [a for a in range(B) for _ in range(q)]

    # Every old generalized eigenspace block is killed by its q-fold factor,
    # hence by the full commuting cascade.
    for a in range(B):
        for i in range(q):
            sequence = exponent_column(a, i, rank)
            for factor in factors:
                sequence = theta_sequence_step(sequence, factor)
            assert sequence == sp.zeros(sequence.rows, 1)

    # On the endpoint divided-log basis the multiplier is
    # product_(r=1)^B (r+N)^q, triangular with diagonal (B!)^q.
    N = sp.zeros(q)
    for i in range(1, q):
        N[i - 1, i] = 1
    multiplier = sp.eye(q)
    for r in range(1, B + 1):
        multiplier *= (r * sp.eye(q) + N) ** q
    assert multiplier.is_upper
    assert [multiplier[i, i] for i in range(q)] == [factorial(B) ** q] * q


def check_independent_scale_charge_is_false() -> None:
    n, B, q, prime = 4, 3, 2, 2
    factors = [n - a for a in range(B) for _ in range(q)]
    positive = [vp(value, prime) for value in factors if vp(value, prime) > 0]
    assert factors == [4, 4, 3, 3, 2, 2]
    assert positive == [2, 2, 1, 1]
    assert len(positive) > 1


def check_critical_layer_consistency() -> None:
    tested = 0
    for B in range(2, 7):
        for q in range(2, 6):
            T = B + q - 1
            scalar = factorial(T) // factorial(q)
            for prime in (2, 3):
                alpha = adjacent_exponent(B, q, T, prime)
                assert alpha <= vp(scalar, prime)
                tested += 1
    assert tested == 40


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "STIRLING_PASCAL_TAIL_RECURRENCE:                    PROVED",
        "CONSECUTIVE_PASCAL_WINDOW_UNIMODULARITY:            PROVED",
        "THETA_CASCADE_INTEGRAL_RECURRENCE:                  PROVED",
        "ENDPOINT_CASCADE_DIAGONAL:                          (B!)^q",
        "INDEPENDENT_FACTOR_ONE_SCALE_CHARGE:                FALSE",
        "CRITICAL_LAYER_ZERO_GAIN:                           PROVED_BY_DELTA_INDUCTION",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_stirling_pascal_tail_recurrence()
    check_consecutive_pascal_windows_are_unimodular()
    check_theta_cascade()
    check_independent_scale_charge_is_false()
    check_critical_layer_consistency()
    check_report_contract()
    print("T4_LOG_TOEPLITZ_SATURATED_LAYER_RECURRENCE=PASS")
    print("STIRLING_PASCAL_TAIL_RECURRENCE=PROVED")
    print("CONSECUTIVE_PASCAL_WINDOW_UNIMODULARITY=PROVED")
    print("THETA_CASCADE_INTEGRAL_RECURRENCE=PROVED")
    print("INDEPENDENT_FACTOR_ONE_SCALE_CHARGE=FALSE")
    print("CRITICAL_LAYER_ZERO_GAIN=PROVED_BY_DELTA_INDUCTION")
    print("SATURATED_LAYER_EXCHANGE_LOG_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
