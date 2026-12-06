#!/usr/bin/env python3
"""Canonical Fitting/exterior-power target tower for Note 1843."""

import argparse
import importlib.util
from itertools import combinations
from pathlib import Path

from flint import fmpz_mat


TOOLS = Path(__file__).resolve().parent


def load_module(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, TOOLS / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


NOTE1828 = load_module("check-note1828-smith-stirling-affine.py", "note1828")
NOTE1831 = load_module("check-note1831-local-bockstein-affine.py", "note1831")


def valuation(value: int, prime: int) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def fitting_valuation(rows: list[list[int]], prime: int) -> int:
    """Valuation of the ideal of full-row-size minors."""
    smith = fmpz_mat(rows).snf()
    return sum(valuation(int(smith[i, i]), prime) for i in range(len(rows)))


def regularized_matrix(
    rows: list[list[int]], prime: int, level: int, target: list[int] | None = None
) -> list[list[int]]:
    row_count = len(rows)
    power = prime**level
    return [
        rows[i]
        + [power if i == j else 0 for j in range(row_count)]
        + ([] if target is None else [target[i]])
        for i in range(row_count)
    ]


def fitting_gap_tower(
    rows: list[list[int]], target: list[int], prime: int, top: int
) -> tuple[list[int], list[int], list[int]]:
    base_values = []
    target_values = []
    gaps = []
    for level in range(1, top + 1):
        base = fitting_valuation(
            regularized_matrix(rows, prime, level), prime
        )
        augmented = fitting_valuation(
            regularized_matrix(rows, prime, level, target), prime
        )
        base_values.append(base)
        target_values.append(augmented)
        gaps.append(base - augmented)
    return base_values, target_values, gaps


def coordinate_tower(
    exponents: list[int], target_valuations: list[int], top: int
) -> tuple[list[int], list[int]]:
    base_values = []
    gaps = []
    for level in range(1, top + 1):
        truncated = [min(exponent, level) for exponent in exponents]
        base_values.append(sum(truncated))
        gaps.append(
            max(
                (
                    height - min(height, target_valuations[i])
                    for i, height in enumerate(truncated)
                ),
                default=0,
            )
        )
    return base_values, gaps


def minimum_minor_valuation(rows: list[list[int]], prime: int) -> int:
    row_count = len(rows)
    return min(
        valuation(
            int(fmpz_mat([[row[j] for j in columns] for row in rows]).det()),
            prime,
        )
        for columns in combinations(range(len(rows[0])), row_count)
    )


def audit_exterior_equals_fitting() -> None:
    rows = [[3, 0, 2], [0, 9, 3]]
    target = [3, 3]
    for level in (1, 2, 3):
        base = regularized_matrix(rows, 3, level)
        augmented = regularized_matrix(rows, 3, level, target)
        assert minimum_minor_valuation(base, 3) == fitting_valuation(base, 3)
        assert minimum_minor_valuation(augmented, 3) == fitting_valuation(
            augmented, 3
        )


def audit_minimal_graded_counterexample() -> None:
    # Same A, same first associated-graded target pR^2/p^2R^2, and the
    # same first failed layer, but different terminal target orders.
    prime = 3
    rows = [[prime**2, 0], [0, prime**4]]
    first = [prime, 0]
    second = [prime, prime**2]
    _, _, first_gaps = fitting_gap_tower(rows, first, prime, 4)
    _, _, second_gaps = fitting_gap_tower(rows, second, prime, 4)
    assert first_gaps == [0, 1, 1, 1]
    assert second_gaps == [0, 1, 1, 2]
    assert [entry % prime**2 for entry in first] == [
        entry % prime**2 for entry in second
    ]
    assert next(i + 1 for i, gap in enumerate(first_gaps) if gap) == 2
    assert next(i + 1 for i, gap in enumerate(second_gaps) if gap) == 2


def audit_endpoint_exact_fitting_tower() -> None:
    rows = NOTE1828.rectangle_rows(4, 21)
    target = NOTE1828.target_q(21)
    base, augmented, gaps = fitting_gap_tower(rows, target, 3, 3)
    assert base == [12, 13, 13]
    assert augmented == [12, 12, 12]
    assert gaps == [0, 1, 1]
    assert next(i + 1 for i, gap in enumerate(gaps) if gap) == 2


def local_coordinate_data(
    d: int, length: int, prime: int, precision: int
) -> tuple[list[int], list[int]]:
    rows, target, modulus = NOTE1831.endpoint_system(
        d, length, prime, precision
    )
    return NOTE1831.local_diagonalize(
        rows, target, prime, precision, modulus
    )


def audit_prime_five_tower() -> None:
    exponents, target_values = local_coordinate_data(8, 66, 5, 6)
    top = max(exponents)
    base, gaps = coordinate_tower(exponents, target_values, top)
    assert top == 2
    assert base[-1] >= base[0]
    assert gaps == [0, 1]


def audit_extended_deep_tower() -> None:
    exponents, target_values = local_coordinate_data(9, 97, 3, 20)
    top = max(exponents)
    _, gaps = coordinate_tower(exponents, target_values, top)
    assert top == 15
    assert gaps[:13] == [0] * 13
    assert gaps[13:] == [1, 2]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    audit_exterior_equals_fitting()
    audit_minimal_graded_counterexample()
    audit_endpoint_exact_fitting_tower()
    audit_prime_five_tower()
    if args.extended:
        audit_extended_deep_tower()
    print(
        "PASS: canonical Fitting gaps detect every target lift without "
        "choosing a residual matrix; one graded target page is insufficient"
    )


if __name__ == "__main__":
    main()
