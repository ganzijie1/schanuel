"""Exact checks for the compatible p-ordering minor and Monge audit."""

from __future__ import annotations

from itertools import combinations
from math import ceil, comb, factorial
from pathlib import Path

from flint import fmpz_mat

from check_t4_smallprime_hasse_residual_reduction import (
    jet_matrix,
    local_determinantal_exponent,
    valuation,
)
from search_t4_saturated_exchange_counterexample_dvr import primes_through


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-COMPATIBLE-P-ORDERING-MINOR-MONGE-AUDIT.md"


def minor_determinant(q: int, B: int, rank: int, columns: tuple[int, ...]) -> int:
    matrix = jet_matrix(q - 1, B - 1, rank, ordinary=False)
    square = fmpz_mat(
        [[matrix[row][column] for column in columns] for row in range(rank)]
    )
    return abs(int(square.det()))


def balanced_columns(q: int, rank: int) -> tuple[int, ...]:
    d, k = divmod(rank, q)
    return tuple(range(d * q + k))


def balanced_valuation_formula(q: int, rank: int, prime: int) -> int:
    d, k = divmod(rank, q)
    return q * q * sum(
        valuation(factorial(index), prime) for index in range(1, d)
    ) + q * k * valuation(factorial(d), prime)


def four_determinantal_values(
    q: int, B: int, T: int, prime: int
) -> tuple[int, int, int, int]:
    return (
        local_determinantal_exponent(q - 1, B - 1, T, prime, False),
        local_determinantal_exponent(q - 1, B, T, prime, False),
        local_determinantal_exponent(q - 1, B - 1, T + 1, prime, False),
        local_determinantal_exponent(q - 1, B, T + 1, prime, False),
    )


def check_balanced_minor_is_not_p_minimal() -> None:
    q, B, rank, prime = 2, 7, 7, 3
    assert q == 2 * ceil(rank / B)
    balanced = balanced_columns(q, rank)
    alternative = (0, 1, 2, 3, 4, 5, 7)
    balanced_det = minor_determinant(q, B, rank, balanced)
    alternative_det = minor_determinant(q, B, rank, alternative)
    divisor = local_determinantal_exponent(q - 1, B - 1, rank, prime, False)
    assert (balanced_det, valuation(balanced_det, prime)) == (576, 2)
    assert balanced_valuation_formula(q, rank, prime) == 2
    assert (alternative_det, valuation(alternative_det, prime)) == (2112, 1)
    assert divisor == 1
    assert balanced_det > 0 and alternative_det > 0

    # Exhaust all 7-column minors to certify the displayed minimum directly.
    minimum = min(
        valuation(determinant, prime)
        for columns in combinations(range(B * q), rank)
        if (determinant := minor_determinant(q, B, rank, columns))
    )
    assert minimum == divisor


def check_lexicographically_first_common_minor_failure() -> None:
    first = None
    for q in range(2, 9):
        for B in range(2, 8):
            for T in range(2, B * (q // 2) + 1):
                if q < 2 * ceil(T / B):
                    continue
                for prime in primes_through(B):
                    old = local_determinantal_exponent(
                        q - 1, B - 1, T, prime, False
                    )
                    new = local_determinantal_exponent(
                        q - 1, B, T, prime, False
                    )
                    if old != new:
                        first = (q, B, T, prime, old, new)
                        break
                if first:
                    break
            if first:
                break
        if first:
            break
    assert first == (8, 7, 28, 2, 75, 74)

    values = four_determinantal_values(8, 7, 28, 2)
    assert values == (75, 74, 86, 85)
    delta_T = values[0] - values[1]
    delta_successor = values[2] - values[3]
    assert (delta_T, delta_successor, delta_successor - delta_T) == (1, 1, 0)


def check_positive_gain_incompatible_instance() -> None:
    q, B, T, prime = 9, 7, 27, 2
    assert q >= 2 * ceil(T / B)
    values = four_determinantal_values(q, B, T, prime)
    assert values == (38, 37, 46, 44)
    delta_T = values[0] - values[1]
    delta_successor = values[2] - values[3]
    gain = delta_successor - delta_T
    baseline = sum(
        valuation(number, prime)
        for number in range(T // (B + 1) + 1, T // B + 1)
    )
    logarithmic = 0
    power = 1
    while power < T:
        logarithmic += 1
        power *= prime
    assert (delta_T, delta_successor, gain, baseline, logarithmic) == (1, 2, 1, 0, 5)
    assert gain <= baseline + logarithmic


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "delta_B(T+1)-delta_B(T)",
        "(q,B,T,p)=(8,7,28,2)",
        "determinant `576`",
        "determinant `2112`",
        "deletion-coupled valuated-exchange lemma",
        "four Smith forms",
        "not evidence promoted",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_balanced_minor_is_not_p_minimal()
    check_lexicographically_first_common_minor_failure()
    check_positive_gain_incompatible_instance()
    check_report_contract()
    print("T4_COMPATIBLE_PORDERING_MINOR_MONGE=PASS")
    print("LITERAL_COMMON_MINIMIZING_MINOR=FALSE")
    print("LEX_FIRST_HALFRANK_FAILURE=(q8,B7,T28,p2,Dold75,Dnew74)")
    print("BALANCED_PADE_MINOR_P_MINIMAL=FALSE")
    print("TOTAL_POSITIVITY_IMPLIES_P_MINIMALITY=FALSE")
    print("DELETION_COUPLED_VALUATED_EXCHANGE_LEMMA=OPEN")
    print("HALFRANK_MIXED_MONGE_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
