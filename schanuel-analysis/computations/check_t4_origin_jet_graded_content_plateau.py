"""Exact checks for the origin-jet graded-content plateau theorem."""

from __future__ import annotations

from math import prod
from pathlib import Path

from check_t4_growing_level_top_smith_rankone import (
    origin_matrix,
    smith_factors,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-GRADED-CONTENT-PLATEAU-THEOREM.md"


def delta(A: int, B: int, rows: int) -> int:
    if rows == 0:
        return 1
    return prod(smith_factors(origin_matrix(A, B, rows)))


def contents(A: int, B: int, stop: int) -> list[int]:
    values = []
    previous = 1
    for rows in range(1, stop + 1):
        current = delta(A, B, rows)
        assert current % previous == 0
        values.append(current // previous)
        previous = current
    return values


def plateaux(values: list[int], start: int, width: int) -> list[tuple[int, int, int]]:
    result = []
    left = start
    stop = start + width
    while left < stop:
        right = left
        while right + 1 < stop and values[right + 1] == values[left]:
            right += 1
        result.append((left, right, values[left]))
        left = right + 1
    return result


def check_packet(A: int, B: int, T: int, q: int) -> None:
    values = contents(A, B, T + q)
    for old, new in zip(values, values[1:]):
        assert new % old == 0

    adjacent_index = delta(A, B, T + q) // delta(A, B, T)
    assert adjacent_index == prod(values[T : T + q])

    orbit_index = 1
    orbit_columns = 0
    for left, right, value in plateaux(values, T, q):
        length = right - left + 1
        orbit_index *= value**length
        orbit_columns += length
    assert orbit_columns == q
    assert orbit_index == adjacent_index


def check_examples() -> None:
    for parameters in (
        (2, 2, 4, 2),
        (3, 4, 8, 3),
        (4, 4, 9, 4),
        (5, 3, 8, 5),
    ):
        check_packet(*parameters)

    values = contents(3, 4, 11)
    assert values[8:11] == [16, 48, 48]
    blocks = plateaux(values, 8, 3)
    assert blocks == [(8, 8, 16), (9, 10, 48)]
    assert 16 * 48**2 == delta(3, 4, 11) // delta(3, 4, 8)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "GRADED_CONTENT_DIVISIBILITY_CHAIN:                  PROVED",
        "ONE_SEED_PER_CONSTANT_CONTENT_PLATEAU:              PROVED",
        "PLATEAU_ORBITS_GENERATE_FULL_ADJACENT_IMAGE:        PROVED",
        "BLOCK_CYCLIC_SPLITTING_IS_SMITH_NORMALIZED:         PROVED",
        "ACTIVE_SHORT_PLATEAU_END_SEEDS:                     OPEN",
        "ACTIVE_ADJACENT_PRIMITIVE_SMALL_SPLITTING:          OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_examples()
    check_report_contract()
    print("T4_ORIGIN_JET_GRADED_CONTENT_PLATEAU=PASS")
    print("SHORT_GRADED_CONTENT_GENERATORS=OPEN")
    print("SCHANUEL_PROVED=FALSE")
