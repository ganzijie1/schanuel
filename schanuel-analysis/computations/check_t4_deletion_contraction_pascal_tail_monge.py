"""Checks for deletion-contraction and the Hasse Pascal-tail reduction."""

from __future__ import annotations

from math import comb
from pathlib import Path

from flint import fmpz_mat

from check_t4_smallprime_hasse_residual_reduction import (
    local_determinantal_exponent,
    valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DELETION-CONTRACTION-PASCAL-TAIL-MONGE-AUDIT.md"


def hasse_column(node: int, order: int, rank: int) -> list[int]:
    return [
        0 if degree < order else comb(degree, order) * node ** (degree - order)
        for degree in range(rank)
    ]


def check_pascal_translation_and_tail_presentation() -> None:
    tested = 0
    for rank in range(2, 13):
        for node in range(5):
            for order in range(rank):
                translated = hasse_column(node + 1, order, rank)
                reconstructed = [0] * rank
                for higher in range(order, rank):
                    column = hasse_column(node, higher, rank)
                    coefficient = comb(higher, order)
                    reconstructed = [
                        left + coefficient * right
                        for left, right in zip(reconstructed, column)
                    ]
                assert reconstructed == translated
                tested += 1

        for q in range(1, rank + 1):
            node = 3
            for order in range(q):
                new = hasse_column(node + 1, order, rank)
                low = [0] * rank
                tail = [0] * rank
                for higher in range(order, rank):
                    target = low if higher < q else tail
                    column = hasse_column(node, higher, rank)
                    coefficient = comb(higher, order)
                    for index, entry in enumerate(column):
                        target[index] += coefficient * entry
                assert new == [left + right for left, right in zip(low, tail)]
                assert tail[:-1] == (
                    [
                        sum(
                            comb(higher, order)
                            * hasse_column(node, higher, rank - 1)[degree]
                            for higher in range(q, rank - 1)
                        )
                        for degree in range(rank - 1)
                    ]
                    if q < rank - 1
                    else [0] * (rank - 1)
                )
    assert tested > 300


def two_by_two_minor(slopes: tuple[int, ...], left: int, right: int) -> int:
    matrix = fmpz_mat([[1, 1], [slopes[left], slopes[right]]])
    return int(matrix.det())


def check_general_valuated_matroid_counterfamily() -> None:
    prime = 2
    for exponent in range(2, 9):
        power = prime**exponent
        slopes = (1, 1 + power, 2 + power, 3 + power)
        minors = {
            (left, right): two_by_two_minor(slopes, left, right)
            for left in range(4)
            for right in range(left + 1, 4)
        }
        assert all(value > 0 for value in minors.values())

        old_rank_one = 0
        new_rank_one = 0
        old_rank_two = valuation(minors[(0, 1)], prime)
        new_rank_two = min(valuation(value, prime) for value in minors.values())
        assert (old_rank_one, new_rank_one, old_rank_two, new_rank_two) == (
            0,
            0,
            exponent,
            0,
        )
        assert (old_rank_two - new_rank_two) - (
            old_rank_one - new_rank_one
        ) == exponent

        tropical_terms = (
            valuation(minors[(0, 1)] * minors[(2, 3)], prime),
            valuation(minors[(0, 2)] * minors[(1, 3)], prime),
            valuation(minors[(0, 3)] * minors[(1, 2)], prime),
        )
        assert tropical_terms == (exponent, 1, 1)
        assert tropical_terms.count(min(tropical_terms)) == 2


def check_deletion_kernel_length_identity_on_hasse_data() -> None:
    # Exact determinantal-divisor data from the positive-gain half-rank case.
    q, B, T, prime = 9, 7, 27, 2
    values = (
        local_determinantal_exponent(q - 1, B - 1, T, prime, False),
        local_determinantal_exponent(q - 1, B, T, prime, False),
        local_determinantal_exponent(q - 1, B - 1, T + 1, prime, False),
        local_determinantal_exponent(q - 1, B, T + 1, prime, False),
    )
    assert values == (38, 37, 46, 44)
    alpha_old = values[2] - values[0]
    alpha_new = values[3] - values[1]
    horizontal_old = values[0] - values[1]
    horizontal_new = values[2] - values[3]
    assert (alpha_old, alpha_new) == (8, 7)
    assert alpha_old - alpha_new == horizontal_new - horizontal_old == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "J_(B+1)(n)/J_B(n)",
        "(s_1,s_2,s_3,s_4)",
        "v_2(P_12 P_34)=K",
        "v_(a+1,i)^(n)",
        "Half-rank Pascal-tail kernel-index lemma",
        "finite scan is used as a proof",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_pascal_translation_and_tail_presentation()
    check_general_valuated_matroid_counterfamily()
    check_deletion_kernel_length_identity_on_hasse_data()
    check_report_contract()
    print("T4_DELETION_CONTRACTION_PASCAL_TAIL_MONGE=PASS")
    print("CANONICAL_DELETION_KERNEL_EXACT_SEQUENCE=PROVED")
    print("GENERAL_VALUATED_MATROID_LOG_BOUND=FALSE")
    print("STRICT_TOTAL_POSITIVITY_LOG_BOUND=FALSE")
    print("TROPICAL_PLUCKER_LOG_BOUND=FALSE")
    print("HASSE_PASCAL_TAIL_PRESENTATION=PROVED")
    print("HALFRANK_PASCAL_TAIL_KERNEL_INDEX_LEMMA=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
