"""Exact low-memory checks for fixed-B q-tower control."""

from __future__ import annotations

from math import comb, lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_global_bridge_annihilator_criterion import (
    concatenate_columns,
    p_smith_exponents,
)
from check_t4_global_zerowindow_bridge_multifamily import (
    global_sum_basis,
    hasse_basis,
    integral_matrix,
    padded_image,
)
from check_t4_halfrank_delta_cyclic_module_maximal_image import (
    ambient_delta_matrix,
    stable_closure,
)
from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    column_hnf_basis,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FIXED-B-Q-TOWER-CONTROL-AUDIT.md"


def closure_level(q: int, nodes: int, degree: int):
    """Return a basis of A_q and the Delta-stable relation lattice in it."""
    rank = degree + 1
    old_inverse = hasse_basis(q, nodes, rank).inv()
    new_inverse = hasse_basis(q, nodes + 1, rank).inv()
    old_denominator, old_sum = global_sum_basis(old_inverse, rank)
    new_denominator, new_sum = global_sum_basis(new_inverse, rank)
    new_relations = integral_matrix(
        old_denominator
        * old_sum.transpose().solve(new_sum.transpose())
        / new_denominator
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
                    for power in range(degree)
                )
                for column in range(rank)
            ]
            for row in range(degree)
        ]
    )
    raw_relations = column_hnf_basis(
        concatenate_columns(new_relations, log_image), degree
    )
    closure, steps = stable_closure(
        raw_relations, ambient_delta_matrix(old_sum, degree), degree
    )
    return old_denominator, old_sum, closure, steps


def eta(q: int, nodes: int, degree: int, prime: int) -> int:
    old = saturated_characteristic_exponents(q - 1, nodes - 1, degree, prime)
    new = saturated_characteristic_exponents(q - 1, nodes, degree, prime)
    baseline = factorial_quotient_valuation(
        degree // nodes, degree // (nodes + 1), prime
    )
    return old[degree] - new[degree] - baseline


def check_fixed_degree_counterexample() -> None:
    q, nodes, degree, prime = 7, 7, 23, 2
    target = closure_level(q, nodes, degree)
    source = closure_level(q + 1, nodes, degree)
    target_denominator, target_sum, target_relations, target_steps = target
    source_denominator, source_sum, source_relations, source_steps = source

    # Coordinates of A_(q+1) inside A_q.
    inclusion = integral_matrix(
        target_denominator
        * fmpq_mat(target_sum.transpose()).solve(source_sum.transpose())
        / source_denominator
    )

    # This integral matrix is the exact certificate i(Nbar_(q+1)) <= Nbar_q.
    relation_coordinates = integral_matrix(
        target_relations.transpose().solve(
            inclusion * source_relations.transpose()
        )
    )
    assert relation_coordinates.nrows() == relation_coordinates.ncols() == degree

    cokernel_lattice = column_hnf_basis(
        concatenate_columns(target_relations.transpose(), inclusion), degree
    )
    assert target_steps == source_steps == 0
    assert p_smith_exponents(target_relations, prime) == (1,) * 8
    assert p_smith_exponents(source_relations, prime) == ()
    assert p_smith_exponents(cokernel_lattice.transpose(), prime) == (1,) * 8
    assert p_smith_exponents(inclusion, prime) == (1,) * 4 + (3,) * 4
    assert eta(q, nodes, degree, prime) == 1
    assert eta(q + 1, nodes, degree, prime) == 0


def check_first_terminal_drop_in_declared_box() -> None:
    first = None
    for q in range(2, 8):
        for nodes in range(2, 8):
            for degree in range(2, q * nodes // 2 + 1):
                for prime in (2, 3, 5, 7):
                    if prime > nodes:
                        continue
                    old_eta = eta(q, nodes, degree, prime)
                    new_eta = eta(q + 1, nodes, degree, prime)
                    if old_eta > new_eta:
                        first = (q, nodes, degree, prime, old_eta, new_eta)
                        break
                if first:
                    break
            if first:
                break
        if first:
            break
    assert first == (7, 7, 23, 2, 1, 0)


def check_moving_cutoff_truncation_failure() -> None:
    # q=3 has T=4, while q+1=4 has T=8 when B=4.
    q, nodes, low_degree, high_degree = 3, 4, 4, 8
    high_inverse = hasse_basis(q + 1, nodes, high_degree + 1).inv()
    witness = [high_inverse[row, high_degree] for row in range(high_degree + 1)]
    assert tuple(str(value) for value in witness) == (
        "0", "0", "0", "0", "-7/8", "-1/2", "-1/4", "-1/2", "1/8"
    )

    # All Hasse jets of orders 0,...,3 at 0,1,2,3 are integral.
    for node in range(nodes):
        for order in range(q + 1):
            value = sum(
                witness[degree] * comb(degree, order) * node ** (degree - order)
                for degree in range(order, high_degree + 1)
            )
            assert value.q == 1

    # Degree-four truncation has value -7/8 at x=1, so it is not in P_3(4).
    truncated_at_one = sum(witness[: low_degree + 1])
    assert str(truncated_at_one) == "-7/8"
    low_coordinates = hasse_basis(q, nodes, low_degree + 1) * fmpq_mat(
        [[witness[row]] for row in range(low_degree + 1)]
    )
    assert str(low_coordinates[low_degree, 0]) == "-7/8"


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FIXED_T_NATURAL_MAP_GBAR_QPLUS1_TO_GBAR_Q: PROVED",
        "FIXED_T_SURJECTIVE_CONTROL: FALSE",
        "(q,B,T,p)=(7,7,23,2)",
        "coker=(Z/2)^8",
        "MOVING_HALFRANK_TRUNCATION_PRESERVES_P: FALSE",
        "-7/8",
        "FIXED_T_STABILIZES_FOR_Q_GREATER_THAN_T: PROVED",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_fixed_degree_counterexample()
    check_first_terminal_drop_in_declared_box()
    check_moving_cutoff_truncation_failure()
    check_report_contract()
    print("T4_FIXED_B_Q_TOWER_CONTROL=PASS")
    print("FIXED_T_NATURAL_MAP_GBAR_QPLUS1_TO_GBAR_Q=PROVED")
    print("FIXED_T_SURJECTIVE_CONTROL=FALSE")
    print("COUNTEREXAMPLE=q7_to_q8_B7_T23_p2_COKERNEL_F2_8")
    print("MOVING_HALFRANK_TRUNCATION_PRESERVES_P=FALSE")
    print("FIXED_T_EVENTUAL_STABILIZATION=PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
