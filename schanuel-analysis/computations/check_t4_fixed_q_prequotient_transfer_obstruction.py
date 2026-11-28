"""Checks arbitrary integral prequotient-transfer obstructions."""

from __future__ import annotations

import argparse
from math import ceil
from pathlib import Path

from flint import fmpq_mat

from check_t4_fixed_q_node_tower_deletion_control import repaired_layer_data
from check_t4_global_bridge_annihilator_criterion import (
    concatenate_columns,
    p_smith_exponents,
)
from check_t4_global_zerowindow_bridge_multifamily import (
    RECORDS,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
    padded_image,
)
from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FIXED-Q-PREQUOTIENT-TRANSFER-OBSTRUCTION-AUDIT.md"


def rank_mod_prime(matrix, prime: int) -> int:
    rows = matrix.nrows()
    columns = matrix.ncols()
    data = [
        [int(matrix[row, column]) % prime for column in range(columns)]
        for row in range(rows)
    ]
    rank = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(rank, rows) if data[row][column]), None
        )
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [value * inverse % prime for value in data[rank]]
        for row in range(rows):
            if row != rank and data[row][column]:
                multiple = data[row][column]
                data[row] = [
                    (left - multiple * right) % prime
                    for left, right in zip(data[row], data[rank])
                ]
        rank += 1
    return rank


def repaired_p_data(q: int, B: int, T: int, prime: int):
    rank = T + 1
    old_basis = hasse_basis(q, B, rank)
    old_inverse = old_basis.inv()
    denominator, old_sum = global_sum_basis(old_inverse, rank)
    delta_image = integral_matrix(
        denominator
        * fmpq_mat(old_sum.transpose()).solve(
            padded_image(old_inverse, rank, 1)
        )
    )
    _, closure, _ = repaired_layer_data(q, B, T)
    distinguished = column_hnf_basis(
        concatenate_columns(closure.transpose(), delta_image), T
    )
    h_relations = integral_matrix(
        distinguished.transpose().solve(closure.transpose())
    )
    return (
        p_smith_exponents(closure, prime),
        p_smith_exponents(h_relations, prime),
        closure,
    )


def check_first_obstruction() -> None:
    q, B, T, prime = 8, 7, 27, 2
    assert q == 2 * ceil(T / B) == 2 * ceil(T / (B + 1))

    old_g, old_h, _ = repaired_p_data(q, B, T, prime)
    next_g, next_h, next_relations = repaired_p_data(q, B + 1, T, prime)
    assert old_g == (1,) * 8
    assert old_h == (1,)
    assert next_g == next_h == ()

    # A character w on the next prequotient descends mod p only if
    # w R_next^t=0.  Full rank of R_next mod p makes w=0 the only solution.
    assert rank_mod_prime(next_relations, prime) == T
    left_nullity = T - rank_mod_prime(next_relations.transpose(), prime)
    assert left_nullity == 0
    target_marked_dimension = len(old_h)
    assert target_marked_dimension == 1 > left_nullity


def check_full_audited_table() -> None:
    for q, B, T, prime in RECORDS:
        next_g, next_h, next_relations = repaired_p_data(
            q, B + 1, T, prime
        )
        assert next_g == next_h == ()
        assert rank_mod_prime(next_relations, prime) == T
        print(f"NEXT_LAYER_P_PRIMARY_ZERO=q{q}_B{B + 1}_T{T}_p{prime}")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "w R_(B+1)^t = 0 mod p^eta",
        "left_nullity_Fp(R_(B+1)^t)>0",
        "Smith_2(Gbar_8)=empty",
        "NEXT_LAYER_P_PRIMARY_OWNER_IN_15_AUDITED_FAMILIES: ZERO",
        "MINIMAL_AUDITED_OBSTRUCTION: (q8,B7_to_B8,T27,p2)",
        "EDGE_TO_EDGE_ENLARGED_CORRESPONDENCE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--full",
        action="store_true",
        help="recompute all fifteen audited next-node layers sequentially",
    )
    arguments = parser.parse_args()
    check_first_obstruction()
    if arguments.full:
        check_full_audited_table()
    check_report_contract()
    print("T4_FIXED_Q_PREQUOTIENT_TRANSFER_OBSTRUCTION=PASS")
    print("ARBITRARY_INTEGRAL_PREQUOTIENT_MARKED_SURJECTION=IMPOSSIBLE_IN_FIRST_CASE")
    print("MINIMAL_AUDITED_OBSTRUCTION=q8_B7_to_B8_T27_p2")
    print("EDGE_TO_EDGE_ENLARGED_CORRESPONDENCE=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
