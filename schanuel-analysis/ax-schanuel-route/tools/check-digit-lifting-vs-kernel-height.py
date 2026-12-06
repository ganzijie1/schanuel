#!/usr/bin/env python3
"""Exact audit for Note 1836: odd-prime digits versus Archimedean height."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path

from flint import fmpz_mat, nmod_mat


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "factorial_transfer",
    ROOT / "tools" / "check-factorial-popov-kernel-transfer.py",
)
TRANSFER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(TRANSFER)


def carries_base_p(a: int, b: int, prime: int) -> int:
    carries = 0
    carry = 0
    while a or b or carry:
        total = a % prime + b % prime + carry
        carry = 1 if total >= prime else 0
        carries += carry
        a //= prime
        b //= prime
    return carries


def valuation(value: int, prime: int) -> int:
    if value == 0:
        return 10**9
    answer = 0
    while value % prime == 0:
        answer += 1
        value //= prime
    return answer


def initial_block(side: int, prime: int) -> tuple[fmpz_mat, list[tuple[int, int]]]:
    """One column for every possible initial order 0,...,2D-2."""
    columns = []
    for total in range(2 * side - 1):
        i = max(0, total - (side - 1))
        j = total - i
        columns.append((i, j))
    raw = TRANSFER.endpoint_matrix(side, 2 * side - 1)
    normalized = TRANSFER.normalized_matrix(raw, side)
    indices = [i * side + j for i, j in columns]
    block = fmpz_mat(
        2 * side - 1,
        2 * side - 1,
        [normalized[r, c] for r in range(2 * side - 1) for c in indices],
    )
    return block, columns


def main() -> None:
    # Leading normalized jet: zero below i+j, then 2^i binom(i+j,i).
    side = 8
    raw = TRANSFER.endpoint_matrix(side, 2 * side)
    normalized = TRANSFER.normalized_matrix(raw, side)
    for i in range(side):
        for j in range(side):
            column = i * side + j
            assert all(int(normalized[n, column]) == 0 for n in range(i + j))
            assert int(normalized[i + j, column]) == 2**i * math.comb(i + j, i)

    # Kummer: for odd p, the leading pivot valuation is the number of carries.
    for prime in (3, 5, 7, 11):
        for i in range(20):
            for j in range(20):
                leading = 2**i * math.comb(i + j, i)
                assert valuation(leading, prime) == carries_base_p(i, j, prime)

    # If p>2D-2, all first pivots are units, but there are only 2D-1 of them.
    # The determinant is exactly the product of the leading entries.
    for side, prime in ((3, 7), (4, 11), (5, 11), (6, 13)):
        block, columns = initial_block(side, prime)
        expected = math.prod(
            2**i * math.comb(i + j, i) for i, j in columns
        )
        assert int(block.det()) == expected
        modular = nmod_mat(
            block.nrows(),
            block.ncols(),
            [int(x) % prime for x in block.entries()],
            prime,
        )
        assert modular.rank() == 2 * side - 1

    # Decisive endpoint example: the normalized D=5,T=24 cokernel is purely
    # 2-primary, hence it is saturated over Z_p for every odd prime and at
    # every p-adic depth.  Nevertheless its rank-one kernel is enormous.
    side, truncation = 5, 24
    normalized = TRANSFER.normalized_matrix(
        TRANSFER.endpoint_matrix(side, truncation), side
    )
    smith = normalized.snf()
    diagonal = [abs(int(smith[i, i])) for i in range(truncation)]
    assert diagonal == [
        1, 1, 1, 1, 1,
        2, 2, 2, 2, 2,
        4, 8, 16, 32, 64, 64, 256, 512,
        1024, 1024, 1024, 16384, 16384, 1048576,
    ]
    assert math.prod(diagonal) == 2**126
    for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        modular = nmod_mat(
            truncation,
            side * side,
            [int(x) % prime for x in normalized.entries()],
            prime,
        )
        assert modular.rank() == truncation

    height = TRANSFER.primitive_rank_one_height(
        TRANSFER.saturated_kernel(normalized)
    )
    assert height == (
        1469714316882154244979714997665656093461593878909680639360202180027710305602081759069724821984042038473600
    )
    assert math.log(height) / truncation > 10
    assert math.log(height) / truncation > 2 * math.log(1 + math.sqrt(2))

    print(
        "PASS: carry-free initial blocks, their 2D-1 ceiling, pure 2-primary "
        "Smith cokernel, and exact huge rank-one normalized kernel"
    )


if __name__ == "__main__":
    main()
