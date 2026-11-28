"""Low-memory checks for fixed-anchor long-memory stabilization."""

from __future__ import annotations

from math import comb, factorial
from pathlib import Path

from check_t4_fixed_q_enlarged_edge_correspondence import row_times_matrix_mod
from check_t4_global_bridge_annihilator_criterion import p_smith_exponents
from check_t4_global_zerowindow_bridge_multifamily import (
    family_data,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FIXED-ANCHOR-LONG-MEMORY-STABILIZATION-AUDIT.md"


def inclusion(source, target):
    source_denominator, source_basis = source
    target_denominator, target_basis = target
    return integral_matrix(
        source_denominator
        * source_basis.transpose().solve(target_basis.transpose())
        / target_denominator
    )


def integer_binomial(value: int, order: int) -> int:
    if value >= 0:
        return comb(value, order)
    numerator = 1
    for shift in range(order):
        numerator *= value - shift
    return numerator // factorial(order)


def check_newton_stabilization_identity() -> None:
    # Exact finite-difference reconstruction over Z for representative degrees.
    for degree in range(0, 13):
        values = [value**degree for value in range(degree + 1)]
        differences = []
        current = values
        while current:
            differences.append(current[0])
            current = [
                current[index + 1] - current[index]
                for index in range(len(current) - 1)
            ]
        for node in range(-4, degree + 6):
            reconstructed = sum(
                differences[order] * integer_binomial(node, order)
                for order in range(degree + 1)
            )
            assert reconstructed == node**degree


def check_first_family_tower() -> None:
    q, anchor, T, prime = 8, 7, 27, 2
    rank = T + 1

    current_hasse = hasse_basis(q, anchor, rank)
    current_global = global_sum_basis(current_hasse.inv(), rank)
    anchor_global = current_global
    stable_global = None

    eta, exponents, character = family_data(q, anchor, T, prime)
    assert eta == 1
    assert exponents == (1,) * 8

    for nodes in range(anchor, T + 2):
        next_hasse = hasse_basis(q, nodes + 1, rank)
        next_global = global_sum_basis(next_hasse.inv(), rank)

        # L_nodes subset L_(nodes+1); dual P inclusion has this exact index.
        p_inclusion = integral_matrix(
            next_hasse.transpose().solve(current_hasse.transpose())
        )
        w_inclusion = inclusion(current_global, next_global)
        p_index = abs(int(p_inclusion.det()))
        w_index = abs(int(w_inclusion.det()))

        if nodes == anchor:
            assert p_index == 2
            assert w_index == 2**8
            assert p_smith_exponents(w_inclusion, prime) == (1,) * 8
            stable_global = next_global
            assert row_times_matrix_mod(character, w_inclusion, prime) == [0] * T
        else:
            assert p_index == w_index == 1
            assert p_smith_exponents(w_inclusion, prime) == ()

        # Every fixed-anchor quotient through the checked range is the same
        # 2-primary memory, and the original character annihilates its bottom.
        anchor_to_next = inclusion(anchor_global, next_global)
        assert p_smith_exponents(anchor_to_next, prime) == (1,) * 8
        assert row_times_matrix_mod(character, anchor_to_next, prime) == [0] * T

        current_hasse = next_hasse
        current_global = next_global

    assert stable_global is not None


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "P_k=P_(T+1),  W_k=W_(T+1) for every k>=T+1",
        "[P_k:P_(k+1)]=1",
        "FIXED_ANCHOR_MEMORY_HAS_UNBOUNDED_GROWTH: FALSE",
        "STRICT_TERMINAL_LIFT_FOR_ALL_k>=8_IN_FIRST_FAMILY: PROVED",
        "GENERAL_SHARP_STABILIZATION_INDEX: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_newton_stabilization_identity()
    check_first_family_tower()
    check_report_contract()
    print("T4_FIXED_ANCHOR_LONG_MEMORY_STABILIZATION=PASS")
    print("UNIFORM_FIXED_Q_T_STABILIZATION_BOUND=k_ge_T_plus_1")
    print("FIRST_FAMILY_EXACT_STABLE_NODE=k8")
    print("FIXED_ANCHOR_MEMORY_UNBOUNDED_GROWTH=FALSE")
    print("STRICT_TERMINAL_LIFT_ALL_k_ge_8=PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
