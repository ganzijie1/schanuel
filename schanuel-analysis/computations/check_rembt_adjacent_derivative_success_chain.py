"""Low-memory audit of adjacent REMBT derivative successes and chains."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from check_rembt_diagonal_positive_pair_terminal_map import (
    diagonal_map_data,
    eta_value,
    terminal_level,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    primes_through,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-ADJACENT-DERIVATIVE-SUCCESS-CHAIN-AUDIT.md"


@dataclass(frozen=True)
class ExpectedMap:
    q: int
    nodes: int
    degree: int
    prime: int
    etas: tuple[int, int]
    target_h: tuple[int, ...]
    source_h: tuple[int, ...]
    cokernel_h: tuple[int, ...]
    kernel_length: int
    units: tuple[int, ...]
    complete_success: bool


EXPECTED = (
    ExpectedMap(14, 7, 46, 2, (1, 2), (4,), (4,), (), 0, (1,), True),
    ExpectedMap(15, 8, 60, 3, (1, 1), (1, 3), (2,), (1, 1), 0, (), False),
    ExpectedMap(15, 8, 58, 3, (1, 1), (2,), (1,), (1,), 0, (), False),
    ExpectedMap(16, 7, 54, 2, (2, 1), (4,), (3,), (1,), 0, (), False),
    ExpectedMap(16, 8, 61, 3, (1, 3), (2,), (1, 3), (), 2, (2,), False),
)


def scan_candidates() -> tuple[tuple[int, int, int, int, int, int], ...]:
    records: list[tuple[int, int, int, int, int, int]] = []
    for q in range(11, 17):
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
                    target_eta = (
                        old[degree]
                        - new[degree]
                        - factorial_quotient_valuation(
                            degree // nodes, degree // (nodes + 1), prime
                        )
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
                        records.append(
                            (q, nodes, degree, prime, target_eta, source_eta)
                        )
                del old, new, source_old, source_new
    return tuple(records)


def check_exact_maps() -> None:
    for expected in EXPECTED:
        target = terminal_level(
            expected.q, expected.nodes, expected.degree, expected.prime
        )
        source = terminal_level(
            expected.q + 1,
            expected.nodes,
            expected.degree + 1,
            expected.prime,
        )
        data = diagonal_map_data(target, source)
        assert (target.eta, source.eta) == expected.etas
        assert target.h_exponents == expected.target_h
        assert source.h_exponents == expected.source_h
        assert data["cokernel_exponents"] == expected.cokernel_h
        assert data["kernel_length"] == expected.kernel_length
        assert data["unit_multipliers"] == expected.units
        del target, source, data


def check_chain_and_criteria() -> None:
    diagonal = tuple(eta_value(q, 7, degree, 2) for q, degree in (
        (13, 45), (14, 46), (15, 47), (16, 48), (17, 49)
    ))
    assert diagonal == (-1, 1, 2, 0, 0)
    assert sum(item.complete_success for item in EXPECTED) == 1
    success = next(item for item in EXPECTED if item.complete_success)
    assert (success.q, success.nodes, success.degree, success.prime) == (
        14, 7, 46, 2
    )

    # Unit top multipliers do not prevent actual cokernel/character failure.
    for item in EXPECTED[1:4]:
        assert (item.degree + 1) % item.prime != 0
        assert item.cokernel_h or not item.units

    # The final edge is a unit-character surjection but fails strict marked
    # Tor because its marked cyclic lengths are 3 -> 2.
    boundary = EXPECTED[-1]
    assert not boundary.cokernel_h and boundary.units
    assert max(boundary.source_h) == 3 and max(boundary.target_h) == 2
    assert max(boundary.source_h) - max(boundary.target_h) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "DECLARED_ADJACENT_SEARCH_RANGE: q=11..16 ACTIVE-BALANCE BAND",
        "DOUBLE_POSITIVE_RESIDUAL_EDGES: 5",
        "COMPLETE_STRICT_TOR_FITTING_SUCCESSES: 1",
        "LENGTH_AT_LEAST_TWO_COMPLETE_SUCCESS_CHAIN: FALSE",
        "P_NOT_DIVIDE_T_PLUS_ONE_IS_SUFFICIENT: FALSE",
        "INFINITE_SUCCESS_FAMILY: NOT CLAIMED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert marker in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--full-maps", action="store_true")
    arguments = parser.parse_args()

    check_chain_and_criteria()
    if arguments.scan:
        expected_scan = tuple(
            (item.q, item.nodes, item.degree, item.prime, *item.etas)
            for item in EXPECTED
        )
        assert scan_candidates() == expected_scan
    if arguments.full_maps:
        check_exact_maps()
    check_report_contract()

    print("REMBT_ADJACENT_DERIVATIVE_SUCCESS_CHAIN=PASS")
    print("DOUBLE_POSITIVE_RESIDUAL_EDGES=5")
    print("COMPLETE_SUCCESSES=1")
    print("LENGTH_AT_LEAST_TWO_COMPLETE_SUCCESS_CHAIN=FALSE")
    print(f"RESIDUAL_SCAN={'PASS' if arguments.scan else 'SKIPPED'}")
    print(f"FULL_EXACT_MAPS={'PASS' if arguments.full_maps else 'SKIPPED'}")
    print("INFINITE_SUCCESS_FAMILY=NOT_CLAIMED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
