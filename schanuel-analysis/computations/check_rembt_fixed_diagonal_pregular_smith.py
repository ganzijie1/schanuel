"""Finite fixed-diagonal Hasse/Smith and unit-edge audit."""

from __future__ import annotations

import argparse
from pathlib import Path

from check_rembt_diagonal_positive_pair_terminal_map import (
    diagonal_map_data,
    terminal_level,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-FIXED-DIAGONAL-P-REGULAR-SMITH-AUDIT.md"

EXPECTED = (
    (6, 38, 28, 24, 4, 4, 3),
    (7, 39, 25, 20, 5, 5, 7),
    (8, 40, 21, 21, 0, 0, 2),
    (9, 41, 19, 19, 0, 0, 1),
    (10, 42, 19, 18, 1, 0, 2),
    (11, 43, 17, 16, 1, 0, 2),
    (12, 44, 17, 17, 0, -1, 1),
    (13, 45, 16, 16, 0, -1, 1),
    (14, 46, 16, 14, 2, 1, 0),
    (15, 47, 16, 13, 3, 2, 5),
    (16, 48, 15, 15, 0, 0, 0),
    (17, 49, 15, 15, 0, 0, 3),
    (18, 50, 13, 12, 1, 1, 0),
    (19, 51, 13, 12, 1, 1, 4),
    (20, 52, 11, 11, 0, 0, 2),
    (21, 53, 9, 9, 0, 0, 2),
    (22, 54, 8, 8, 0, 0, 0),
    (23, 55, 8, 7, 1, 1, 3),
    (24, 56, 8, 8, 0, -3, 1),
    (25, 57, 7, 7, 0, -3, None),
)


def valuation_two(value: int) -> int:
    result = 0
    while value % 2 == 0:
        result += 1
        value //= 2
    return result


def determinant_sequence() -> tuple[tuple[int, ...], ...]:
    preliminary: list[tuple[int, int, int, int, int, int]] = []
    for q in range(6, 26):
        degree = q + 32
        old = saturated_characteristic_exponents(q - 1, 6, degree, 2)[degree]
        augmented = saturated_characteristic_exponents(q - 1, 7, degree, 2)[degree]
        gain = old - augmented
        residual = gain - factorial_quotient_valuation(
            degree // 7, degree // 8, 2
        )
        preliminary.append((q, degree, old, augmented, gain, residual))

    records = []
    for index, record in enumerate(preliminary):
        scalar = None
        if index + 1 < len(preliminary):
            scalar = (
                valuation_two(record[1] + 1)
                + record[2]
                - preliminary[index + 1][2]
            )
        records.append((*record, scalar))
    return tuple(records)


def check_exact_maps() -> None:
    expected = {
        6: ((3, 6, 8), (3, 5, 8), (1, 3, 6), 9, ()),
        14: ((4,), (4,), (), 0, (1,)),
        18: ((3,), (3,), (), 0, (1,)),
    }
    for q, wanted in expected.items():
        target = terminal_level(q, 7, q + 32, 2)
        source = terminal_level(q + 1, 7, q + 33, 2)
        data = diagonal_map_data(target, source)
        obtained = (
            target.h_exponents,
            source.h_exponents,
            data["cokernel_exponents"],
            data["kernel_length"],
            data["unit_multipliers"],
        )
        assert obtained == wanted
        del target, source, data

    isolated = terminal_level(23, 7, 55, 2)
    assert isolated.eta == 1 and isolated.h_exponents == (1,)


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "DECLARED_FIXED_DIAGONAL_RANGE: 6<=q<=25",
        "COMPLETE_UNIT_EDGES: q=14->15 AND q=18->19",
        "LENGTH_AT_LEAST_TWO_SUCCESS_CHAIN: FALSE",
        "FINITE_STATE_2_ADIC_SMITH_TRANSITION: OPEN",
        "P_REGULAR_OR_P_AUTOMATIC_SMITH_SEQUENCE: NOT_PROVED",
        "INFINITE_CONTINUOUS_UNIT_EDGE_FAMILY: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert marker in text


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exact-maps", action="store_true")
    arguments = parser.parse_args()
    assert determinant_sequence() == EXPECTED
    if arguments.exact_maps:
        check_exact_maps()
    check_report()
    print("REMBT_FIXED_DIAGONAL_PREGULAR_SMITH=PASS")
    print("DECLARED_RANGE=q6..25")
    print("COMPLETE_UNIT_EDGES=q14_to_15,q18_to_19")
    print("LENGTH_AT_LEAST_TWO_SUCCESS_CHAIN=FALSE")
    print(f"EXACT_MAPS={'PASS' if arguments.exact_maps else 'SKIPPED'}")
    print("P_REGULAR_SMITH_SEQUENCE=NOT_PROVED")
    print("INFINITE_UNIT_EDGE_FAMILY=NOT_PROVED")


if __name__ == "__main__":
    main()
