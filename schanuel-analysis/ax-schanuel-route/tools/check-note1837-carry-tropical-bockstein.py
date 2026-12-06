#!/usr/bin/env python3
"""Exact counterexamples and local audits for Note 1837."""

import importlib.util
from itertools import permutations
from math import comb, factorial
from pathlib import Path

from flint import fmpz_mat, nmod_mat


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


def carry_count(a: int, b: int, prime: int) -> int:
    carry = 0
    answer = 0
    while a or b or carry:
        total = a % prime + b % prime + carry
        carry = int(total >= prime)
        answer += carry
        a //= prime
        b //= prime
    return answer


def normalized_matrix(columns: tuple[tuple[int, int], ...], length: int):
    return [
        [
            NOTE1828.endpoint_entry(n, a, j)
            // (factorial(a) * factorial(j))
            for a, j in columns
        ]
        for n in range(length)
    ]


def tropical_determinant(matrix: list[list[int]], prime: int) -> int:
    size = len(matrix)
    return min(
        sum(valuation(matrix[row][sigma[row]], prime) for row in range(size))
        for sigma in permutations(range(size))
    )


def audit_kummer() -> None:
    for prime in (3, 5, 7, 11):
        for a in range(3 * prime):
            for b in range(3 * prime):
                assert valuation(comb(a + b, a), prime) == carry_count(a, b, prime)


def audit_matching_cancellation() -> None:
    prime = 5
    unit_columns = ((0, 0), (0, 1), (0, 2), (1, 0))
    cancelling_columns = ((0, 0), (0, 1), (1, 0), (1, 1))
    unit_matrix = normalized_matrix(unit_columns, 4)
    cancelling_matrix = normalized_matrix(cancelling_columns, 4)

    assert int(fmpz_mat(unit_matrix).det()) == -2
    assert int(fmpz_mat(cancelling_matrix).det()) == 20
    assert tropical_determinant(unit_matrix, prime) == 0
    assert tropical_determinant(cancelling_matrix, prime) == 0
    assert valuation(int(fmpz_mat(unit_matrix).det()), prime) == 0
    assert valuation(int(fmpz_mat(cancelling_matrix).det()), prime) == 1

    # Both column sets have identical (all-zero) leading carry data.
    assert [carry_count(a, j, prime) for a, j in unit_columns] == [0] * 4
    assert [carry_count(a, j, prime) for a, j in cancelling_columns] == [0] * 4


def audit_affine_carry_free_failure() -> None:
    # At d=2 every i+j addition is carry-free for both large primes, but
    # adjoining q raises rank at T=9 and the first Bockstein lift fails.
    rows = NOTE1828.rectangle_rows(2, 9)
    target = NOTE1828.target_q(9)
    for prime in (73, 5807):
        assert max(carry_count(i, j, prime) for i in range(3) for j in range(3)) == 0
        assert nmod_mat(rows[:8], prime).rank() == nmod_mat(
            [rows[n] + [target[n]] for n in range(8)], prime
        ).rank()
        assert nmod_mat(rows, prime).rank() == 8
        assert nmod_mat(
            [rows[n] + [target[n]] for n in range(9)], prime
        ).rank() == 9
        report = NOTE1831.local_report(2, 9, prime, 3)
        assert report["target_order_exponent"] == 1
        assert report["first_failure_layer"] == 1


def audit_deep_layer_counterexample() -> None:
    # The tempting rule k_fail=1+max(column carries) fits the shallow first
    # obstructions, but fails dramatically at the first 3-primary
    # obstruction for d=9.
    shallow = [
        (4, 21, 3, 8),
        (5, 28, 3, 8),
        (6, 37, 3, 8),
        (7, 46, 3, 8),
        (8, 66, 5, 6),
        (9, 92, 7, 6),
    ]
    for d, length, prime, precision in shallow:
        maximum = max(
            carry_count(i, j, prime)
            for i in range(d + 1)
            for j in range(d + 1)
        )
        report = NOTE1831.local_report(d, length, prime, precision)
        assert report["first_failure_layer"] == maximum + 1

    maximum = max(
        carry_count(i, j, 3)
        for i in range(10)
        for j in range(10)
    )
    assert maximum == 2
    report = NOTE1831.local_report(9, 97, 3, 20)
    assert report["first_failure_layer"] == 14
    assert report["first_failure_layer"] != maximum + 1


def main() -> None:
    audit_kummer()
    audit_matching_cancellation()
    audit_affine_carry_free_failure()
    audit_deep_layer_counterexample()
    print(
        "PASS: carries give exact leading valuations and a tropical floor, "
        "but cancellation and deep Bocksteins defeat carry-only predictions"
    )


if __name__ == "__main__":
    main()
