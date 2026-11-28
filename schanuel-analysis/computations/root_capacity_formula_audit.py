"""Exhaustive finite-field audit of the two-Vandermonde root formula."""

from itertools import combinations
from math import comb

import numpy as np
from flint import nmod_mat

from adjacent_ideal_modular_a2_scan import MODULUS
from principal_borel_root_chart import additive_matrices_with_affine_nodes
from principal_root_chart_search import root_coefficient


def vandermonde(values: list[int], modulus: int) -> int:
    result = 1
    for left in range(len(values)):
        for right in range(left + 1, len(values)):
            result = result * (values[right] - values[left]) % modulus
    return result


def audit(
    n: int,
    nodes: list[tuple[int, int]],
    modulus: int = MODULUS,
    curve_linear: int = 0,
):
    matrices = additive_matrices_with_affine_nodes(
        n, nodes, curve_linear=curve_linear
    )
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
    predicted_nonzero = 0
    actual_nonzero = 0
    for columns in combinations(range(width), 2 * n):
        coefficient = root_coefficient(
            linear, np.array(columns, dtype=np.int64), modulus
        )
        data = [
            (column // (2 * n), (column % (2 * n)) // 2, column % 2)
            for column in columns
        ]
        expected = 0
        if all(jet == 0 for _, jet, _ in data):
            confluent = np.zeros((2 * n, 2 * n), dtype=np.int64)
            for column, (node, _, epsilon) in enumerate(data):
                m_value, t_value = nodes[node]
                for level in range(n):
                    if epsilon == 0:
                        confluent[2 * level, column] = pow(m_value, level, modulus)
                    else:
                        if level:
                            confluent[2 * level, column] = (
                                level
                                * pow(m_value, level - 1, modulus)
                                * (m_value * curve_linear + t_value)
                            ) % modulus
                        confluent[2 * level + 1, column] = pow(
                            m_value, level, modulus
                        )
            expected = int(nmod_mat(confluent.tolist(), modulus).det())
        if expected:
            predicted_nonzero += 1
        if coefficient:
            actual_nonzero += 1
        if (coefficient == 0) != (expected == 0):
            raise AssertionError(
                {
                    "columns": columns,
                    "data": data,
                    "coefficient": coefficient,
                    "expected": expected,
                }
            )
        if coefficient:
            assert coefficient in (expected, (-expected) % modulus)
    result = {
        "n": n,
        "nodes": nodes,
        "curve_linear": curve_linear,
        "charts": comb(width, 2 * n),
        "predicted_nonzero": predicted_nonzero,
        "actual_nonzero": actual_nonzero,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    audit(2, [(0, 1), (1, 2), (2, 1), (3, 3)])
    audit(3, [(0, 1), (1, 2), (2, 1), (3, 3)])
    audit(2, [(0, 1), (1, 2), (2, 1), (3, 3)], curve_linear=1)
    audit(3, [(0, 1), (1, 2), (2, 1), (3, 3)], curve_linear=1)
