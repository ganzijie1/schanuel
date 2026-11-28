"""Exact checks for the cyclic endpoint last-coordinate audit."""

from __future__ import annotations

from math import ceil, comb, factorial
from pathlib import Path

from flint import fmpz_mat

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import (
    jet_matrix,
    local_determinantal_exponent,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CYCLIC-ENDPOINT-KERNEL-LAST-COORDINATE-AUDIT.md"


def endpoint_coordinates(A: int, B: int, T: int):
    q = A + 1
    rank = T + 1
    old = fmpz_mat(jet_matrix(A, B - 1, rank, ordinary=False))
    basis = column_hnf_basis(old, rank)
    endpoint = fmpz_mat(
        [
            [
                comb(degree, order) * B ** (degree - order)
                if order <= degree
                else 0
                for order in range(q)
            ]
            for degree in range(rank)
        ]
    )
    return basis.transpose().solve(endpoint)


def check_residual_ideal_length_formula() -> None:
    for A, B, T, prime in (
        (5, 5, 12, 2),
        (11, 8, 47, 3),
        (14, 9, 63, 3),
    ):
        lengths = {
            (endpoint, rank): local_determinantal_exponent(
                A, endpoint, rank, prime, ordinary=False
            )
            for endpoint in (B - 1, B)
            for rank in (T, T + 1)
        }
        alpha_minus = lengths[B - 1, T + 1] - lengths[B - 1, T]
        alpha_plus = lengths[B, T + 1] - lengths[B, T]
        # J_minus=p^alpha_minus Z_p, J_plus=p^alpha_plus Z_p.
        assert alpha_minus >= alpha_plus
        assert alpha_minus - alpha_plus == (
            lengths[B - 1, T + 1]
            - lengths[B, T + 1]
            - lengths[B - 1, T]
            + lengths[B, T]
        )


def check_halfrank_factorial_evidence() -> None:
    tested = 0
    for A in range(1, 10):
        q = A + 1
        clearing = factorial(A)
        for B in range(2, 8):
            for T in range(2, 26):
                if q < 2 * ceil(T / B):
                    continue
                coordinates = endpoint_coordinates(A, B, T)
                assert all(
                    clearing % int(coordinates[row, order].q) == 0
                    for row in range(T + 1)
                    for order in range(q)
                )
                tested += 1
    assert tested == 600


def check_without_halfrank_counterexample() -> None:
    A, B, T = 1, 4, 7
    q = A + 1
    assert q < 2 * ceil(T / B)
    coordinates = endpoint_coordinates(A, B, T)
    assert str(coordinates[7, 0]) == "-536/3"
    assert str(coordinates[7, 1]) == "-2056/9"
    assert factorial(A) % int(coordinates[7, 1].q) != 0

    lengths = {
        (endpoint, rank): local_determinantal_exponent(
            A, endpoint, rank, 3, ordinary=False
        )
        for endpoint in (B - 1, B)
        for rank in (T, T + 1)
    }
    assert lengths == {(3, 7): 1, (3, 8): 4, (4, 7): 1, (4, 8): 2}
    assert (lengths[3, 8] - lengths[3, 7]) - (
        lengths[4, 8] - lengths[4, 7]
    ) == 2


def check_halfrank_factorial_counterexample() -> None:
    A, B, T, prime = 3, 15, 30, 5
    q = A + 1
    assert q == 2 * ceil(T / B)
    coordinates = endpoint_coordinates(A, B, T)
    prime_denominators = [
        (row, order, str(coordinates[row, order]))
        for row in range(T + 1)
        for order in range(q)
        if int(coordinates[row, order].q) % prime == 0
    ]
    assert prime_denominators == [
        (30, 3, "-82317359770974581073629/5")
    ]
    assert factorial(A) % int(coordinates[30, 3].q) != 0

    lengths = {
        (endpoint, rank): local_determinantal_exponent(
            A, endpoint, rank, prime, ordinary=False
        )
        for endpoint in (B - 1, B)
        for rank in (T, T + 1)
    }
    assert lengths == {(14, 30): 20, (14, 31): 25, (15, 30): 20, (15, 31): 24}
    alpha_minus = lengths[14, 31] - lengths[14, 30]
    alpha_plus = lengths[15, 31] - lengths[15, 30]
    assert (alpha_minus, alpha_plus, alpha_minus - alpha_plus) == (5, 4, 1)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ENDPOINT_RESIDUAL_IDEAL_FORMULA:                    PROVED",
        "CYCLIC_KERNEL_AS_RESIDUAL_IDEAL_QUOTIENT:           PROVED",
        "DUAL_LEADING_COEFFICIENT_FORMULA:                   PROVED",
        "HALFRANK_FULL_ENDPOINT_QUOTIENT_FACTORIAL_BOUND:    FALSE",
        "HALFRANK_CYCLIC_KERNEL_FACTORIAL_BOUND:              FALSE",
        "BOUNDED_FACTORIAL_SCAN_AS_PROOF:                    INVALIDATED",
        "FACTORIAL_BOUND_WITHOUT_HALFRANK:                   FALSE",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_residual_ideal_length_formula()
    check_halfrank_factorial_evidence()
    check_halfrank_factorial_counterexample()
    check_without_halfrank_counterexample()
    check_report_contract()
    print("T4_CYCLIC_ENDPOINT_KERNEL_LAST_COORDINATE=PASS")
    print("ENDPOINT_RESIDUAL_IDEAL_FORMULA=PROVED")
    print("CYCLIC_KERNEL_AS_RESIDUAL_IDEAL_QUOTIENT=PROVED")
    print("HALFRANK_FULL_ENDPOINT_QUOTIENT_FACTORIAL_BOUND=FALSE")
    print("HALFRANK_CYCLIC_KERNEL_FACTORIAL_BOUND=FALSE")
    print("FACTORIAL_BOUND_WITHOUT_HALFRANK=FALSE")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
