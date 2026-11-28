"""Memory-bounded search for a principal-Borel root chart at n=4."""

from __future__ import annotations

from itertools import combinations, product

import numpy as np
from numba import njit

from adjacent_ideal_modular_a2_scan import MODULUS
from common_spectral_pascal_operator import additive_matrices
@njit(cache=True)
def root_coefficient(linear, selected, modulus):
    row_count = linear.shape[0]
    level_count = linear.shape[2]
    state_count = 3**level_count
    powers = np.empty(level_count, dtype=np.int64)
    power = 1
    target = 0
    for level in range(level_count):
        powers[level] = power
        target += 2 * power
        power *= 3

    dp = np.zeros((1 << row_count, state_count), dtype=np.int64)
    popcounts = np.zeros(1 << row_count, dtype=np.int64)
    for mask in range(1, 1 << row_count):
        popcounts[mask] = popcounts[mask >> 1] + (mask & 1)
    dp[0, 0] = 1
    for row in range(row_count):
        following = np.zeros_like(dp)
        for mask in range(1 << row_count):
            if popcounts[mask] != row:
                continue
            for position in range(row_count):
                if (mask >> position) & 1:
                    continue
                column = selected[position]
                sign = -1 if (popcounts[mask >> (position + 1)] & 1) else 1
                new_mask = mask | (1 << position)
                for code in range(state_count):
                    value = dp[mask, code]
                    if value == 0:
                        continue
                    for level in range(level_count):
                        coefficient = linear[row, column, level]
                        if coefficient == 0 or (code // powers[level]) % 3 == 2:
                            continue
                        new_code = code + powers[level]
                        following[new_mask, new_code] = (
                            following[new_mask, new_code]
                            + sign * value * coefficient
                        ) % modulus
        dp = following
    return int(dp[(1 << row_count) - 1, target] % modulus)


def six_blocks(n: int):
    return [
        [(node * n + jet) * 2 + epsilon for jet in range(n)]
        for node in range(3)
        for epsilon in range(2)
    ]


def search_n4():
    n = 4
    matrices = additive_matrices(n)
    linear = np.array(
        [
            [
                [int(matrices[level][row, column]) % MODULUS for level in range(n)]
                for column in range(6 * n)
            ]
            for row in range(2 * n)
        ],
        dtype=np.int64,
    )
    blocks = six_blocks(n)
    checked = 0
    # Trigger compilation.
    root_coefficient(linear, np.arange(2 * n, dtype=np.int64), MODULUS)
    for doubled in combinations(range(6), 2):
        choices = [
            list(combinations(blocks[block], 2))
            if block in doubled
            else [(column,) for column in blocks[block]]
            for block in range(6)
        ]
        for parts in product(*choices):
            selected = np.array(sorted(sum((tuple(part) for part in parts), ())), dtype=np.int64)
            checked += 1
            coefficient = root_coefficient(linear, selected, MODULUS)
            if coefficient:
                return {
                    "checked": checked,
                    "doubled_blocks": doubled,
                    "columns": tuple(map(int, selected)),
                    "coefficient_mod_prime": coefficient,
                }
    return {"checked": checked, "found": False}


def search_all_n4():
    n = 4
    matrices = additive_matrices(n)
    linear = np.array(
        [
            [
                [int(matrices[level][row, column]) % MODULUS for level in range(n)]
                for column in range(6 * n)
            ]
            for row in range(2 * n)
        ],
        dtype=np.int64,
    )
    blocks = six_blocks(n)
    root_coefficient(linear, np.arange(2 * n, dtype=np.int64), MODULUS)
    for checked, columns in enumerate(combinations(range(6 * n), 2 * n), start=1):
        selected = np.array(columns, dtype=np.int64)
        coefficient = root_coefficient(linear, selected, MODULUS)
        if coefficient:
            occupancy = tuple(
                sum(column in block for column in columns) for block in blocks
            )
            return {
                "checked": checked,
                "columns": columns,
                "block_occupancy": occupancy,
                "coefficient_mod_prime": coefficient,
            }
    return {"checked": checked, "found": False}


if __name__ == "__main__":
    print(search_n4(), flush=True)
