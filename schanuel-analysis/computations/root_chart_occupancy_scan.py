"""Exact modular occupancy scan for principal-root charts."""

from collections import Counter
from itertools import combinations
from math import comb

import numpy as np

from adjacent_ideal_modular_a2_scan import MODULUS
from principal_borel_root_chart import additive_matrices_with_affine_nodes
from principal_root_chart_search import root_coefficient


def scan(n: int, nodes: list[tuple[int, int]], modulus: int = MODULUS):
    matrices = additive_matrices_with_affine_nodes(n, nodes)
    width = matrices[0].cols
    linear = np.array(
        [
            [
                [int(matrices[level][row, column]) % modulus for level in range(n)]
                for column in range(width)
            ]
            for row in range(2 * n)
        ],
        dtype=np.int64,
    )
    root_coefficient(linear, np.arange(2 * n, dtype=np.int64), modulus)
    occupancy = Counter()
    examples = {}
    nonzero = 0
    for columns in combinations(range(width), 2 * n):
        coefficient = root_coefficient(
            linear, np.array(columns, dtype=np.int64), modulus
        )
        if coefficient == 0:
            continue
        nonzero += 1
        counts = tuple(
            sum(column // (2 * n) == node for column in columns)
            for node in range(len(nodes))
        )
        occupancy[counts] += 1
        examples.setdefault(counts, (columns, coefficient))
    result = {
        "n": n,
        "nodes": nodes,
        "charts": comb(width, 2 * n),
        "nonzero": nonzero,
        "occupancy": dict(occupancy),
        "examples": examples,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    scan(3, [(0, 1), (1, 2), (2, 1)])
