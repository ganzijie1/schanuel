"""Random exterior projections for the principal p-root capacity law."""

from __future__ import annotations

import numpy as np
from numba import njit

from principal_borel_root_chart import additive_matrices_with_affine_nodes


@njit(cache=True)
def root_coefficient(pieces: np.ndarray, modulus: int) -> int:
    level_count, row_count, _ = pieces.shape
    state_count = 3**level_count
    powers = np.empty(level_count, dtype=np.int64)
    power = 1
    for level in range(level_count):
        powers[level] = power
        power *= 3
    popcounts = np.zeros(1 << row_count, dtype=np.int64)
    for mask in range(1, 1 << row_count):
        popcounts[mask] = popcounts[mask >> 1] + (mask & 1)
    current = np.zeros((1 << row_count, state_count), dtype=np.int64)
    current[0, 0] = 1
    for row in range(row_count):
        following = np.zeros_like(current)
        for mask in range(1 << row_count):
            if popcounts[mask] != row:
                continue
            for state in range(state_count):
                value = current[mask, state]
                if value == 0:
                    continue
                for column in range(row_count):
                    if (mask >> column) & 1:
                        continue
                    sign = -1 if (popcounts[mask >> (column + 1)] & 1) else 1
                    new_mask = mask | (1 << column)
                    for level in range(level_count):
                        if (state // powers[level]) % 3 == 2:
                            continue
                        coefficient = pieces[level, row, column]
                        if coefficient:
                            target = state + powers[level]
                            following[new_mask, target] = (
                                following[new_mask, target]
                                + sign * value * coefficient
                            ) % modulus
        current = following
    target = state_count - 1
    return int(current[(1 << row_count) - 1, target] % modulus)


def trial(
    n: int,
    m_count: int,
    t_count: int,
    modulus: int,
    seed: int,
) -> int:
    nodes = [(m, t + 1) for t in range(t_count) for m in range(m_count)]
    matrices = additive_matrices_with_affine_nodes(n, nodes)
    row_count = 2 * n
    width = matrices[0].cols
    original = np.array(
        [
            [
                [int(matrix[row, column]) % modulus for column in range(width)]
                for row in range(row_count)
            ]
            for matrix in matrices
        ],
        dtype=np.int64,
    )
    rng = np.random.default_rng(seed)
    projection = rng.integers(0, modulus, size=(width, row_count), dtype=np.int64)
    pieces = original @ projection % modulus
    return root_coefficient(pieces, modulus)


def scan(max_n: int = 6, trials: int = 3, modulus: int = 1_000_003):
    rows = []
    for n in range(2, max_n + 1):
        for m_count in range(1, n + 1):
            values = [
                trial(n, m_count, 2, modulus, 1000 * n + 10 * m_count + index)
                for index in range(trials)
            ]
            row = {
                "n": n,
                "m_count": m_count,
                "t_count": 2,
                "nonzero_trials": sum(value != 0 for value in values),
                "values": values,
            }
            rows.append(row)
            print(row, flush=True)
    return rows


if __name__ == "__main__":
    scan()
