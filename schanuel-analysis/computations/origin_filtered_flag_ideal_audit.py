"""Audit the proposed square-flag ideal in the A=1 origin kernel."""

from itertools import combinations

import numpy as np

from adjacent_ideal_modular_a2_scan import MODULUS, exponent_vectors
from growing_node_p_only_span import determinant_vector
from origin_filtered_minor_span import filtered_pieces


def audit(spectral_degree: int, nodes: list[tuple[int, int]]):
    additive_degree = 1
    origin_order = 2
    jet_count = 4
    # First the B+1 normal coordinates b_0,...,b_B, then the B-1
    # tangent coordinates W^r(W-1)^2 spanning the bad Mahler subspace.
    coefficient_basis = np.zeros((2 * (spectral_degree + 1), 2 * spectral_degree), dtype=np.int64)
    for spectral in range(spectral_degree + 1):
        coefficient_basis[0, spectral] = 1
        coefficient_basis[2, spectral] = -1
        coefficient_basis[2 * spectral + 1, spectral] = 1
    for power in range(spectral_degree - 1):
        column = spectral_degree + 1 + power
        coefficient_basis[2 * power, column] = 1
        coefficient_basis[2 * (power + 1), column] = -2
        coefficient_basis[2 * (power + 2), column] = 1
    linear, kernel = filtered_pieces(
        additive_degree,
        spectral_degree,
        origin_order,
        nodes,
        jet_count,
        MODULUS,
        coefficient_basis=coefficient_basis,
    )
    row_count, width, variable_count = linear.shape
    levels = [exponent_vectors(variable_count, degree) for degree in range(row_count + 1)]
    indices = [{value: index for index, value in enumerate(level)} for level in levels]
    max_states = max(map(len, levels))
    transitions = np.zeros((row_count, max_states, variable_count), dtype=np.int64)
    for degree in range(row_count):
        for state, exponents in enumerate(levels[degree]):
            for variable in range(variable_count):
                target = list(exponents)
                target[variable] += 1
                transitions[degree, state, variable] = indices[degree + 1][tuple(target)]
    level_sizes = np.array(list(map(len, levels)), dtype=np.int64)
    all_indices = np.arange(len(levels[row_count]), dtype=np.int64)
    good = set(range(spectral_degree + 1))
    allowed_local = [
        local
        for local, exponents in enumerate(levels[row_count])
        if sum(exponents[index] for index in good) >= 2
    ]
    forbidden_local = sorted(set(range(len(levels[row_count]))) - set(allowed_local))
    pivots: dict[int, np.ndarray] = {}

    def add(vector: np.ndarray):
        vector = vector[allowed_local].copy() % MODULUS
        for pivot, basis in pivots.items():
            if vector[pivot]:
                vector = (vector - int(vector[pivot]) * basis) % MODULUS
        support = np.flatnonzero(vector)
        if len(support) == 0:
            return
        pivot = int(support[0])
        vector = vector * pow(int(vector[pivot]), -1, MODULUS) % MODULUS
        pivots[pivot] = vector

    checked = 0
    for checked, columns in enumerate(combinations(range(width), row_count), start=1):
        vector = determinant_vector(
            linear,
            np.array(columns, dtype=np.int64),
            transitions,
            level_sizes,
            all_indices,
            MODULUS,
        )
        forbidden = np.flatnonzero(vector[forbidden_local])
        if len(forbidden):
            local = forbidden_local[int(forbidden[0])]
            raise AssertionError(
                {
                    "columns": columns,
                    "forbidden_exponents": levels[row_count][local],
                    "coefficient": int(vector[local]),
                }
            )
        add(vector)
    result = {
        "B": spectral_degree,
        "nodes": nodes,
        "kernel_dimension": kernel.shape[1],
        "charts": checked,
        "predicted_ideal_dimension": len(allowed_local),
        "span_rank_inside_ideal": len(pivots),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    audit(1, [(1, 1), (1, 2)])
    audit(2, [(1, 1), (2, 1)])
    audit(3, [(1, 1), (2, 1)])
    audit(4, [(1, 1), (2, 1), (1, 2), (2, 2)])
