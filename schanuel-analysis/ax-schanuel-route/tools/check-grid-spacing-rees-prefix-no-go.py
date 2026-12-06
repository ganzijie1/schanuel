#!/usr/bin/env python3
"""Check that grid-spacing degeneration is diagonal and not prefix-Popov."""

from __future__ import annotations

from fractions import Fraction
from importlib.machinery import SourceFileLoader
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
FORNEY = SourceFileLoader(
    "compatible_forney",
    str(HERE / "analyze-compatible-jet-forney-spectrum.py"),
).load_module()


def falling(q: int, i: int) -> int:
    answer = 1
    for j in range(i):
        answer *= q - j
    return answer


def check_evaluation_scaling(D: int, spacing: int) -> None:
    labels = [
        (q, v)
        for v, width in enumerate(FORNEY._BASE.lengths(D))
        for q in range(width)
    ]
    jets = [
        (s, k, i)
        for s in range(D + 1)
        for k in range(s + 1)
        for i in range(D - s + 1)
    ]
    assert len(labels) == len(jets)
    for q, v in labels:
        for s, k, i in jets:
            unit = (
                falling(q, i) * k ** (q - i) * s ** v
                if q >= i else 0
            )
            direct = (
                falling(q, i) * (spacing * k) ** (q - i)
                * (spacing * s) ** v
                if q >= i else 0
            )
            assert direct == spacing ** (q + v - i) * unit


def row_raw_degrees(labels, matrix) -> tuple[int, ...]:
    return tuple(
        max(q + v for j, (q, v) in enumerate(labels) if matrix[i, j])
        for i in range(matrix.nrows())
    )


def select_label_columns(labels, matrix, chosen):
    indices = [labels.index(label) for label in chosen]
    return fmpq_mat([
        [matrix[i, j] for j in indices]
        for i in range(matrix.nrows())
    ])


def check_minor_scaling() -> None:
    D, R = 8, 2
    labels, all_rows = FORNEY.compatible_rows(D, None)
    rows = FORNEY.select_rows(all_rows, 1, R + 1)
    chosen = [(20, 0), (21, 0)]
    minor = select_label_columns(labels, rows, chosen)
    assert minor.det() != 0

    spacing = fmpq(2)
    scaled = fmpq_mat([
        [
            minor[i, j] * spacing ** ((i + 1) - sum(chosen[j]))
            for j in range(R)
        ]
        for i in range(R)
    ])
    exponent = sum(range(1, R + 1)) - sum(sum(label) for label in chosen)
    assert scaled.det() == minor.det() * spacing ** exponent


def check_prefix_nonstrictness() -> None:
    # Exact smallest stable 4-divisible example.
    labels, all_rows = FORNEY.compatible_rows(8, None)
    prefix = FORNEY.select_rows(all_rows, 1, 6)
    assert row_raw_degrees(labels, prefix) == (25, 24, 25, 24, 25)
    assert FORNEY.forney_spectrum(labels, prefix) == (23, 24, 24, 24, 25)

    # The same failure occurs in the prefix actually prescribed at D=20.
    labels, all_rows = FORNEY.compatible_rows(20, 1_000_003)
    prefix = FORNEY.select_rows(all_rows, 1, 6)
    assert row_raw_degrees(labels, prefix) == (121, 120, 121, 120, 121)
    assert FORNEY.forney_spectrum(labels, prefix) == (119, 120, 120, 120, 121)
    assert FORNEY._BASE.tau(20) - FORNEY.ceil_two_thirds(20) - 1 == 112


def main() -> None:
    check_evaluation_scaling(4, 2)
    check_minor_scaling()
    check_prefix_nonstrictness()
    print(
        "PASS: grid spacing is diagonal Rees scaling; raw selected prefixes",
        "are not predictable-degree bases",
    )


if __name__ == "__main__":
    main()
