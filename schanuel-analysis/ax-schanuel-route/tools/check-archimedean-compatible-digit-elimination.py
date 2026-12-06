#!/usr/bin/env python3
"""Exact layered integer elimination for the normalized endpoint matrix.

At every jet row, active columns are ordered by their small-prime
valuation signature.  Pairwise extended-gcd column operations create the
row gcd and clear that row.  Optionally, the remaining active columns are
LLL-reduced immediately.  Every operation is unimodular, so the final
free columns are a saturated integer-kernel basis.
"""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "factorial_transfer",
    ROOT / "tools" / "check-factorial-popov-kernel-transfer.py",
)
TRANSFER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(TRANSFER)


def primes_up_to(bound: int) -> list[int]:
    answer = []
    for candidate in range(2, bound + 1):
        if all(candidate % p for p in answer if p * p <= candidate):
            answer.append(candidate)
    return answer


def valuation(value: int, prime: int) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return positive g and deterministic s,t with s*a+t*b=g."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        quotient = old_r // r
        old_r, r = r, old_r - quotient * r
        old_s, s = s, old_s - quotient * s
        old_t, t = t, old_t - quotient * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def matrix_height(matrix: list[list[int]], first_column: int = 0) -> int:
    return max(
        (abs(row[column]) for row in matrix for column in range(first_column, len(row))),
        default=0,
    )


def layered_elimination(side: int, truncation: int, reduce_active: bool):
    normalized = TRANSFER.normalized_matrix(
        TRANSFER.endpoint_matrix(side, truncation), side
    )
    number_columns = side * side
    labels = [(i, j) for i in range(side) for j in range(side)]
    order = sorted(
        range(number_columns),
        key=lambda column: (sum(labels[column]), labels[column][0], labels[column][1]),
    )

    # A=CQ.  The initial Q is the total-degree column permutation.
    active_matrix = [
        [int(normalized[row, column]) for column in order]
        for row in range(truncation)
    ]
    transform = [
        [1 if original == order[position] else 0 for position in range(number_columns)]
        for original in range(number_columns)
    ]
    primes = primes_up_to(truncation + 1)
    stages = []

    for row in range(truncation):
        def digit_key(column: int):
            entry = active_matrix[row][column]
            if entry == 0:
                return (1, (), 0, column)
            signature = tuple(valuation(entry, prime) for prime in primes)
            return (0, (sum(signature),) + signature, abs(entry), column)

        # Only active columns are permuted.  Earlier pivot columns stay fixed.
        remaining = sorted(range(row, number_columns), key=digit_key)
        permutation = list(range(row)) + remaining
        active_matrix = [[line[column] for column in permutation] for line in active_matrix]
        transform = [[line[column] for column in permutation] for line in transform]

        pivot = active_matrix[row][row]
        assert pivot != 0
        for column in range(row + 1, number_columns):
            entry = active_matrix[row][column]
            if entry == 0:
                continue
            gcd, s, t = extended_gcd(pivot, entry)
            u, v = -entry // gcd, pivot // gcd
            old_pivot = [line[row] for line in active_matrix]
            old_column = [line[column] for line in active_matrix]
            old_q_pivot = [line[row] for line in transform]
            old_q_column = [line[column] for line in transform]
            for index in range(truncation):
                active_matrix[index][row] = s * old_pivot[index] + t * old_column[index]
                active_matrix[index][column] = u * old_pivot[index] + v * old_column[index]
            for index in range(number_columns):
                transform[index][row] = s * old_q_pivot[index] + t * old_q_column[index]
                transform[index][column] = u * old_q_pivot[index] + v * old_q_column[index]
            pivot = gcd

        assert all(active_matrix[row][column] == 0 for column in range(row + 1, number_columns))
        before_reduction = matrix_height(transform, row + 1)

        # The remaining columns are already a saturated basis of the kernel
        # of the processed row prefix.  LLL applies a further unimodular basis
        # change inside precisely that active lattice.
        if reduce_active and row + 1 < number_columns:
            active_count = number_columns - row - 1
            basis = fmpz_mat(
                active_count,
                number_columns,
                [
                    transform[coordinate][column]
                    for column in range(row + 1, number_columns)
                    for coordinate in range(number_columns)
                ],
            )
            _, reduction = basis.lll(transform=True)
            old_a = [line[row + 1 :] for line in active_matrix]
            old_q = [line[row + 1 :] for line in transform]
            for index in range(truncation):
                for new_column in range(active_count):
                    active_matrix[index][row + 1 + new_column] = sum(
                        old_a[index][old_column] * int(reduction[new_column, old_column])
                        for old_column in range(active_count)
                    )
            for index in range(number_columns):
                for new_column in range(active_count):
                    transform[index][row + 1 + new_column] = sum(
                        old_q[index][old_column] * int(reduction[new_column, old_column])
                        for old_column in range(active_count)
                    )

        after_reduction = matrix_height(transform, row + 1)
        stages.append((pivot, before_reduction, after_reduction))

    c_matrix = normalized
    q_matrix = fmpz_mat(number_columns, number_columns, sum(transform, []))
    a_matrix = fmpz_mat(truncation, number_columns, sum(active_matrix, []))
    assert c_matrix * q_matrix == a_matrix
    assert abs(int(q_matrix.det())) == 1
    assert all(
        active_matrix[row][column] == 0
        for row in range(truncation)
        for column in range(truncation, number_columns)
    )
    kernel = fmpz_mat(
        number_columns - truncation,
        number_columns,
        [
            transform[coordinate][column]
            for column in range(truncation, number_columns)
            for coordinate in range(number_columns)
        ],
    )
    assert (normalized * kernel.transpose()).is_zero()
    height = max((abs(int(value)) for value in kernel.entries()), default=0)
    return height, stages, kernel


def main() -> None:
    # Exact raw digit-gcd output: saturation alone can be catastrophically
    # ill-conditioned.
    raw_expected = {
        (3, 4): 16,
        (3, 5): 372,
        (3, 6): 119_648,
        (4, 6): 435_048,
        (4, 8): 59_320_040_629_307_379_250_505_783_304,
    }
    for parameters, wanted in raw_expected.items():
        height, _, _ = layered_elimination(*parameters, reduce_active=False)
        assert height == wanted

    # Prefix-wise LLL is still entirely integral and unimodular.  These are
    # certified saturated bases and rigorous finite upper bounds, not exact
    # successive minima except when the final rank is one.
    reduced_expected = {
        (3, 4): 6,
        (3, 5): 12,
        (3, 6): 60,
        (3, 7): 7_500,
        (3, 8): 531_672,
        (4, 6): 20,
        (4, 8): 140,
        (4, 10): 380,
        (5, 8): 70,
        (5, 12): 1_540,
    }
    for parameters, wanted in reduced_expected.items():
        height, stages, _ = layered_elimination(*parameters, reduce_active=True)
        assert height == wanted
        assert all(after <= before for _, before, after in stages)

    threshold = 2 * math.log(1 + math.sqrt(2))
    assert math.log(reduced_expected[(4, 10)]) / 10 < threshold
    assert math.log(reduced_expected[(5, 12)]) / 12 < threshold
    # The smallest displayed failure of this particular raw elimination.
    assert math.log(raw_expected[(3, 6)]) / 6 > threshold

    print(
        "PASS: total-degree/digit gcd elimination, exact unimodular transforms, "
        "saturated free kernels, and prefix-wise lattice reduction"
    )


if __name__ == "__main__":
    main()
