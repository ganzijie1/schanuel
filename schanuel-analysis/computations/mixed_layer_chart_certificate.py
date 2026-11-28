"""Modular certificate that a mixed Roy layer escapes the fixed-layer defect."""

import numpy as np

from adjacent_ideal_modular_a2_scan import exponent_vectors
from growing_node_p_only_span import determinant_vector
from principal_borel_root_chart import additive_matrices_with_affine_nodes


N = 4
NODES = [(m, t) for t in (1, 2) for m in range(4)]
CHART = (8, 16, 24, 25, 32, 41, 43, 49)
DEFECT = {
    (1, 3, 2, 2): 18,
    (2, 1, 3, 2): 9,
    (2, 2, 1, 3): 2,
}


def certificate(modulus: int) -> dict[str, int]:
    row_count = 2 * N
    matrices = additive_matrices_with_affine_nodes(N, NODES)
    linear = np.array(
        [
            [
                [int(matrices[level][row, column]) % modulus for level in range(N)]
                for column in range(2 * N * len(NODES))
            ]
            for row in range(row_count)
        ],
        dtype=np.int64,
    )
    levels = [exponent_vectors(N, degree) for degree in range(row_count + 1)]
    indices = [{value: index for index, value in enumerate(level)} for level in levels]
    max_states = max(map(len, levels))
    transitions = np.zeros((row_count, max_states, N), dtype=np.int64)
    for degree in range(row_count):
        for state, exponents in enumerate(levels[degree]):
            for level in range(N):
                target = list(exponents)
                target[level] += 1
                transitions[degree, state, level] = indices[degree + 1][tuple(target)]
    level_sizes = np.array(list(map(len, levels)), dtype=np.int64)
    allowed_indices = np.array(
        [
            index
            for index, exponents in enumerate(levels[row_count])
            if all(
                sum(exponents[degree + 1 :]) >= 2 * (N - 1 - degree)
                for degree in range(N - 1)
            )
        ],
        dtype=np.int64,
    )
    vector = determinant_vector(
        linear,
        np.array(CHART, dtype=np.int64),
        transitions,
        level_sizes,
        allowed_indices,
        modulus,
    )
    coordinates = {
        levels[row_count][int(ambient)]: int(vector[local])
        for local, ambient in enumerate(allowed_indices)
    }
    defect_value = sum(
        coefficient * coordinates.get(exponents, 0)
        for exponents, coefficient in DEFECT.items()
    ) % modulus
    return {
        "modulus": modulus,
        "target_dimension": len(allowed_indices),
        "nonzero_coordinates": sum(int(value) != 0 for value in vector),
        "fixed_layer_defect_value": defect_value,
    }


if __name__ == "__main__":
    for prime in (1_000_003, 1_000_033):
        print(certificate(prime), flush=True)
