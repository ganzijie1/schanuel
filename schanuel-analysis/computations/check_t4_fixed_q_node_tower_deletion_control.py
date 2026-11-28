"""Exact checks for fixed-q node-tower deletion control."""

from __future__ import annotations

from math import ceil, comb, lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_global_bridge_annihilator_criterion import concatenate_columns
from check_t4_global_zerowindow_bridge_multifamily import (
    difference_matrix,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
    padded_image,
)
from check_t4_halfrank_delta_cyclic_module_maximal_image import (
    ambient_delta_matrix,
    family_closure_data,
    stable_closure,
)
from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from check_t4_smallprime_hasse_residual_reduction import (
    local_determinantal_exponent,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FIXED-Q-NODE-TOWER-DELETION-CONTROL-AUDIT.md"


def hasse_column(node: int, order: int, rank: int) -> list[int]:
    return [
        0 if degree < order else comb(degree, order) * node ** (degree - order)
        for degree in range(rank)
    ]


def check_pascal_tail_identity() -> None:
    for rank in range(2, 12):
        for node in range(4):
            for order in range(rank):
                translated = hasse_column(node + 1, order, rank)
                pascal = [0] * rank
                for higher in range(order, rank):
                    column = hasse_column(node, higher, rank)
                    for degree in range(rank):
                        pascal[degree] += comb(higher, order) * column[degree]
                assert pascal == translated


def repaired_layer_data(q: int, B: int, T: int):
    rank = T + 1
    old_basis = hasse_basis(q, B, rank)
    next_basis = hasse_basis(q, B + 1, rank)
    old_inverse = old_basis.inv()
    next_inverse = next_basis.inv()
    old_denominator, old_sum = global_sum_basis(old_inverse, rank)
    next_denominator, next_sum = global_sum_basis(next_inverse, rank)

    next_in_old = integral_matrix(
        old_denominator
        * old_sum.transpose().solve(next_sum.transpose())
        / next_denominator
    )
    coordinate_maps = [
        integral_matrix(
            old_denominator
            * fmpq_mat(old_sum.transpose()).solve(
                padded_image(old_inverse, rank, power)
            )
        )
        for power in range(1, rank)
    ]
    clearing = 1
    for value in range(1, rank):
        clearing = lcm(clearing, value)
    log_image = fmpz_mat(
        [
            [
                sum(
                    (-1) ** power
                    * (clearing // (power + 1))
                    * int(coordinate_maps[power][row, column])
                    for power in range(T)
                )
                for column in range(rank)
            ]
            for row in range(T)
        ]
    )
    relation_basis = column_hnf_basis(
        concatenate_columns(next_in_old, log_image), T
    )
    delta = ambient_delta_matrix(old_sum, T)
    closure, _ = stable_closure(relation_basis, delta, T)
    return next_in_old, closure, delta


def integral_coordinates(basis: fmpz_mat, generators: fmpz_mat) -> fmpz_mat:
    coordinates = basis.transpose().solve(generators)
    return integral_matrix(coordinates)


def check_natural_deletions_are_zero() -> None:
    q, B, T, prime = 8, 7, 27, 2
    next_in_old, closure, delta = repaired_layer_data(q, B, T)

    # Right deletion is inclusion.  Left deletion plus relabelling is
    # translation 1+Delta.  Both images lie in Nbar_B.
    right_coordinates = integral_coordinates(closure, next_in_old)
    identity = fmpz_mat(T, T)
    for index in range(T):
        identity[index, index] = 1
    left_in_old = (identity + delta) * next_in_old
    left_coordinates = integral_coordinates(closure, left_in_old)
    assert right_coordinates.nrows() == left_coordinates.nrows() == T

    # Delta-stability also checks the whole Z[Delta]-span of these maps.
    closure_delta_coordinates = integral_coordinates(
        closure, delta * closure.transpose()
    )
    assert closure_delta_coordinates.nrows() == T

    raw_stable, _, _, g_exponents, h_exponents, generators = family_closure_data(
        q, B, T, prime
    )
    assert raw_stable
    assert generators == 1
    assert g_exponents == (1,) * 8
    assert h_exponents == (1,)


def check_exact_halfrank_witness() -> None:
    q, B, T, prime = 8, 7, 27, 2
    assert q == 2 * ceil(T / B) == 2 * ceil(T / (B + 1))
    values = (
        local_determinantal_exponent(q - 1, B - 1, T, prime, False),
        local_determinantal_exponent(q - 1, B - 1, T + 1, prime, False),
        local_determinantal_exponent(q - 1, B, T, prime, False),
        local_determinantal_exponent(q - 1, B, T + 1, prime, False),
    )
    assert values == (65, 75, 65, 74)
    old_alpha = values[1] - values[0]
    new_alpha = values[3] - values[2]
    gain = old_alpha - new_alpha
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    assert (old_alpha, new_alpha, gain, baseline, gain - baseline) == (
        10,
        9,
        1,
        0,
        1,
    )


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "W_(B+1) subset Nbar_B",
        "i_L(W_(B+1))=(1+Delta)W_(B+1) subset Nbar_B",
        "PASCAL_TAIL_GIVES_SURJECTIVE_TOWER_CONTROL: FALSE",
        "HALFRANK_COUNTEREXAMPLE: (q8,B7_to_B8,T27,p2)",
        "ARBITRARY_NONCANONICAL_TOWER_MAPS: NOT_RULED_OUT",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_pascal_tail_identity()
    check_natural_deletions_are_zero()
    check_exact_halfrank_witness()
    check_report_contract()
    print("T4_FIXED_Q_NODE_TOWER_DELETION_CONTROL=PASS")
    print("RIGHT_DELETION_ON_REPAIRED_QUOTIENT=ZERO")
    print("LEFT_TRANSLATED_DELETION_ON_REPAIRED_QUOTIENT=ZERO")
    print("PASCAL_TAIL_SURJECTIVE_TOWER_CONTROL=FALSE")
    print("HALFRANK_WITNESS=q8_B7_to_B8_T27_p2")
    print("ARBITRARY_NONCANONICAL_TOWER_MAPS=NOT_RULED_OUT")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
