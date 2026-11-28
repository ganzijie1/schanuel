"""Exact terminal-map checks for positive REMBT diagonal residual pairs."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from check_t4_global_bridge_annihilator_criterion import (
    concatenate_columns,
    p_smith_exponents,
)
from check_t4_global_zerowindow_bridge_multifamily import (
    congruence_solution,
    global_sum_basis,
    hasse_basis,
    integral_matrix,
    padded_image,
    rational_mod,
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
    primes_through,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-DIAGONAL-POSITIVE-PAIR-TERMINAL-MAP-AUDIT.md"


@dataclass
class TerminalLevel:
    q: int
    nodes: int
    degree: int
    prime: int
    denominator: int
    ambient_basis: fmpz_mat
    closure: fmpz_mat
    distinguished: fmpz_mat
    relations: fmpz_mat
    h_exponents: tuple[int, ...]
    eta: int
    character: list[int]
    closure_steps: int


def eta_value(q: int, nodes: int, degree: int, prime: int) -> int:
    old = saturated_characteristic_exponents(q - 1, nodes - 1, degree, prime)
    new = saturated_characteristic_exponents(q - 1, nodes, degree, prime)
    baseline = factorial_quotient_valuation(
        degree // nodes, degree // (nodes + 1), prime
    )
    return old[degree] - new[degree] - baseline


def terminal_level(q: int, nodes: int, degree: int, prime: int) -> TerminalLevel:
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
    raw = column_hnf_basis(
        concatenate_columns(new_relations, log_image), degree
    )
    closure, closure_steps = stable_closure(
        raw, ambient_delta_matrix(old_sum, degree), degree
    )
    distinguished = column_hnf_basis(
        concatenate_columns(closure.transpose(), coordinate_maps[0]), degree
    )
    relations = integral_matrix(
        distinguished.transpose().solve(closure.transpose())
    )

    old_alpha = saturated_characteristic_exponents(
        q - 1, nodes - 1, degree, prime
    )[degree]
    new_alpha = saturated_characteristic_exponents(
        q - 1, nodes, degree, prime
    )[degree]
    baseline = factorial_quotient_valuation(
        degree // nodes, degree // (nodes + 1), prime
    )
    eta = old_alpha - new_alpha - baseline
    assert eta > 0
    modulus = prime**eta
    d_coordinates = integral_matrix(
        distinguished.transpose().solve(coordinate_maps[0])
    )
    endpoint = [
        rational_mod(prime**old_alpha * old_inverse[degree, column], modulus)
        for column in range(rank)
    ]
    equations = fmpz_mat(
        [
            [int(relations[column, row]) for column in range(degree)]
            for row in range(degree)
        ]
        + [
            [int(d_coordinates[column, row]) for column in range(degree)]
            for row in range(rank)
        ]
    )
    character = congruence_solution(
        equations, [0] * degree + endpoint, modulus
    )
    return TerminalLevel(
        q,
        nodes,
        degree,
        prime,
        old_denominator,
        old_sum,
        closure,
        distinguished,
        relations,
        p_smith_exponents(relations, prime),
        eta,
        character,
        closure_steps,
    )


def falling(value: int, power: int) -> int:
    result = 1
    for offset in range(power):
        result *= value - offset
    return result


def derivative_matrix(target_degree: int, source_degree: int) -> fmpz_mat:
    power = source_degree - target_degree
    return fmpz_mat(
        [
            [falling(column, power) if column == row + power else 0
             for column in range(source_degree)]
            for row in range(target_degree)
        ]
    )


def diagonal_map_data(target: TerminalLevel, source: TerminalLevel) -> dict[str, object]:
    assert target.nodes == source.nodes and target.prime == source.prime
    assert source.q - target.q == source.degree - target.degree > 0
    derivative = derivative_matrix(target.degree, source.degree)
    ambient_map = integral_matrix(
        target.denominator
        * fmpq_mat(target.ambient_basis.transpose()).solve(
            derivative * fmpq_mat(source.ambient_basis.transpose())
        )
        / source.denominator
    )
    # Exact chain-map certificates for relations and distinguished images.
    integral_matrix(
        target.closure.transpose().solve(
            ambient_map * source.closure.transpose()
        )
    )
    distinguished_map = integral_matrix(
        target.distinguished.transpose().solve(
            ambient_map * source.distinguished.transpose()
        )
    )
    cokernel_lattice = column_hnf_basis(
        concatenate_columns(target.relations, distinguished_map), target.degree
    )
    cokernel_exponents = p_smith_exponents(cokernel_lattice.transpose(), target.prime)

    modulus = target.prime ** min(target.eta, source.eta)
    pullback = [
        sum(
            target.character[row] * int(distinguished_map[row, column])
            for row in range(target.degree)
        )
        % modulus
        for column in range(source.degree)
    ]
    source_character = [value % modulus for value in source.character]
    unit_multipliers = tuple(
        unit
        for unit in range(modulus)
        if unit % target.prime
        and all(
            pullback[index] == unit * source_character[index] % modulus
            for index in range(source.degree)
        )
    )
    target_length = sum(target.h_exponents)
    source_length = sum(source.h_exponents)
    cokernel_length = sum(cokernel_exponents)
    image_length = target_length - cokernel_length
    kernel_length = source_length - image_length
    return {
        "ambient_map": ambient_map,
        "distinguished_map": distinguished_map,
        "cokernel_exponents": cokernel_exponents,
        "kernel_length": kernel_length,
        "pullback": tuple(pullback),
        "unit_multipliers": unit_multipliers,
        "top_falling_multiplier": falling(
            source.degree, source.degree - target.degree
        ),
    }


def check_gap_four_candidate() -> None:
    target = terminal_level(7, 9, 29, 2)
    source = terminal_level(11, 9, 33, 2)
    data = diagonal_map_data(target, source)
    assert target.eta == source.eta == 1
    assert target.h_exponents == source.h_exponents == (1,)
    assert target.closure_steps == source.closure_steps == 0
    assert data["cokernel_exponents"] == (1,)
    assert data["kernel_length"] == 1
    assert not any(value % 2 for value in data["pullback"])
    assert data["unit_multipliers"] == ()
    assert data["top_falling_multiplier"] == 982080
    assert data["top_falling_multiplier"] % 64 == 0
    assert data["top_falling_multiplier"] % 128 != 0


def check_adjacent_active_candidate() -> None:
    target = terminal_level(14, 7, 46, 2)
    source = terminal_level(15, 7, 47, 2)
    data = diagonal_map_data(target, source)
    assert (target.eta, source.eta) == (1, 2)
    assert target.h_exponents == source.h_exponents == (4,)
    assert data["cokernel_exponents"] == ()
    assert data["kernel_length"] == 0
    assert any(value % 2 for value in data["pullback"])
    assert data["unit_multipliers"] == (1,)
    assert data["top_falling_multiplier"] == 47


def scan_active_balance_curve() -> tuple[int, int, int, int, int, int]:
    for q in range(11, 15):
        center = max(2, round(q**0.8))
        for nodes in range(max(2, center - 2), center + 3):
            maximum = q * nodes // 2
            for prime in primes_through(nodes):
                old = saturated_characteristic_exponents(
                    q - 1, nodes - 1, maximum + 1, prime
                )
                new = saturated_characteristic_exponents(
                    q - 1, nodes, maximum + 1, prime
                )
                source_old = saturated_characteristic_exponents(
                    q, nodes - 1, maximum + 1, prime
                )
                source_new = saturated_characteristic_exponents(
                    q, nodes, maximum + 1, prime
                )
                for delta in range(min(16, maximum - 1)):
                    degree = maximum - delta
                    target_eta = old[degree] - new[degree] - factorial_quotient_valuation(
                        degree // nodes, degree // (nodes + 1), prime
                    )
                    source_eta = (
                        source_old[degree + 1]
                        - source_new[degree + 1]
                        - factorial_quotient_valuation(
                            (degree + 1) // nodes,
                            (degree + 1) // (nodes + 1),
                            prime,
                        )
                    )
                    if target_eta > 0 and source_eta > 0:
                        return q, nodes, degree, prime, target_eta, source_eta
    raise AssertionError("no active-balance positive pair found")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GAP_FOUR_POSITIVE_RESIDUALS_IMPLY_STRICT_TRANSPORT: FALSE",
        "(q,B,T,p)=(7,9,29,2) to (11,9,33,2)",
        "D^4 on Hbar[2-infinity] is zero",
        "coker(D^4)=(Z/2)",
        "TOR1_MARKED_MAP_MOD_2: ZERO",
        "INDIVIDUAL_MARKED_FITTING_CRITERIA: TRUE",
        "ADJACENT_ACTIVE_PAIR: (14,7,46,2) to (15,7,47,2)",
        "ADJACENT_ACTUAL_H_GROUPS: BOTH_Z_OVER_16",
        "ADJACENT_DERIVATIVE_MAP: ISOMORPHISM",
        "ADJACENT_TERMINAL_UNIT_MULTIPLIER_MOD_2: 1",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", action="store_true")
    arguments = parser.parse_args()
    check_gap_four_candidate()
    check_adjacent_active_candidate()
    if arguments.scan:
        assert scan_active_balance_curve() == (14, 7, 46, 2, 1, 2)
    check_report_contract()
    print("REMBT_DIAGONAL_POSITIVE_PAIR_TERMINAL_MAP=PASS")
    print("GAP4_BOTH_ETA_POSITIVE=TRUE")
    print("GAP4_DERIVATIVE_TERMINAL_MAP=ZERO")
    print("GAP4_STRICT_UNIT_MULTIPLIER=NONE")
    print("ADJACENT_ACTIVE_POSITIVE_PAIR=FOUND")
    print(f"ACTIVE_BALANCE_SCAN={'PASS' if arguments.scan else 'SKIPPED'}")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
