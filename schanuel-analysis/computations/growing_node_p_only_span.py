"""P-only flag-span test for four additive levels and four nodes."""

from __future__ import annotations

from itertools import combinations

import numpy as np
from numba import njit
from flint import nmod_mat

from adjacent_ideal_modular_a2_scan import MODULUS, exponent_vectors
from principal_borel_root_chart import (
    additive_matrices_with_affine_nodes,
    additive_matrices_with_nodes,
)


@njit(cache=True)
def determinant_vector(
    linear, selected, transitions, level_sizes, allowed_indices, modulus
):
    row_count = linear.shape[0]
    level_count = linear.shape[2]
    max_states = transitions.shape[1]
    mask_count = 1 << row_count
    popcounts = np.zeros(mask_count, dtype=np.int64)
    for mask in range(1, mask_count):
        popcounts[mask] = popcounts[mask >> 1] + (mask & 1)

    current = np.zeros((mask_count, max_states), dtype=np.int64)
    current[0, 0] = 1
    for degree in range(row_count):
        following = np.zeros_like(current)
        for mask in range(mask_count):
            if popcounts[mask] != degree:
                continue
            for state in range(level_sizes[degree]):
                value = current[mask, state]
                if value == 0:
                    continue
                for position in range(row_count):
                    if (mask >> position) & 1:
                        continue
                    column = selected[position]
                    sign = -1 if (popcounts[mask >> (position + 1)] & 1) else 1
                    new_mask = mask | (1 << position)
                    for level in range(level_count):
                        coefficient = linear[degree, column, level]
                        if coefficient == 0:
                            continue
                        target = transitions[degree, state, level]
                        following[new_mask, target] = (
                            following[new_mask, target]
                            + sign * value * coefficient
                        ) % modulus
        current = following
    full_mask = mask_count - 1
    result = np.empty(len(allowed_indices), dtype=np.int64)
    for index in range(len(allowed_indices)):
        result[index] = current[full_mask, allowed_indices[index]]
    return result


def run(
    n: int = 4,
    node_count: int = 4,
    modulus: int = MODULUS,
    curve_constant: int = 1,
    curve_linear: int = 0,
    base_v_coefficient: int = 1,
    affine_nodes: list[tuple[int, int]] | None = None,
):
    row_count = 2 * n
    if affine_nodes is None:
        matrices = additive_matrices_with_nodes(
            n,
            node_count,
            curve_constant,
            curve_linear,
            base_v_coefficient,
        )
    else:
        node_count = len(affine_nodes)
        matrices = additive_matrices_with_affine_nodes(
            n, affine_nodes, curve_constant, curve_linear
        )
    linear = np.array(
        [
            [
                [int(matrices[level][row, column]) % modulus for level in range(n)]
                for column in range(2 * n * node_count)
            ]
            for row in range(row_count)
        ],
        dtype=np.int64,
    )

    levels = [exponent_vectors(n, degree) for degree in range(row_count + 1)]
    indices = [{value: index for index, value in enumerate(level)} for level in levels]
    max_states = max(map(len, levels))
    transitions = np.zeros((row_count, max_states, n), dtype=np.int64)
    for degree in range(row_count):
        for state, exponents in enumerate(levels[degree]):
            for level in range(n):
                target = list(exponents)
                target[level] += 1
                transitions[degree, state, level] = indices[degree + 1][tuple(target)]
    level_sizes = np.array(list(map(len, levels)), dtype=np.int64)
    allowed_indices = np.array(
        [
            index
            for index, exponents in enumerate(levels[row_count])
            if all(
                sum(exponents[degree + 1 :]) >= 2 * (n - 1 - degree)
                for degree in range(n - 1)
            )
        ],
        dtype=np.int64,
    )

    pivots: dict[int, np.ndarray] = {}

    def add(row: np.ndarray) -> bool:
        row = row.copy() % modulus
        for pivot, basis in pivots.items():
            if row[pivot]:
                row = (row - int(row[pivot]) * basis) % modulus
        nonzero = np.flatnonzero(row)
        if len(nonzero) == 0:
            return False
        pivot = int(nonzero[0])
        row = row * pow(int(row[pivot]), -1, modulus) % modulus
        pivots[pivot] = row
        return True

    width = linear.shape[1]
    determinant_vector(
        linear,
        np.arange(row_count, dtype=np.int64),
        transitions,
        level_sizes,
        allowed_indices,
        modulus,
    )
    root_node_start = 1 if affine_nodes is None and base_v_coefficient == 0 else 0
    if node_count >= n + root_node_start:
        root_columns = tuple(
            (node * n) * 2 + epsilon
            for node in range(root_node_start, root_node_start + n)
            for epsilon in range(2)
        )
        add(
            determinant_vector(
                linear,
                np.array(root_columns, dtype=np.int64),
                transitions,
                level_sizes,
                allowed_indices,
                modulus,
            )
        )
    selected = []
    checked = 0
    if affine_nodes is not None:
        layers: dict[int, list[int]] = {}
        for node, (_, t_coefficient) in enumerate(affine_nodes):
            layers.setdefault(t_coefficient, []).extend(
                range(node * 2 * n, (node + 1) * 2 * n)
            )
        layer_rng = np.random.default_rng(20261125)
        for pool in layers.values():
            if len(pool) < row_count:
                continue
            for local_checked, columns in enumerate(
                combinations(pool, row_count), start=1
            ):
                checked += 1
                row = determinant_vector(
                    linear,
                    np.array(columns, dtype=np.int64),
                    transitions,
                    level_sizes,
                    allowed_indices,
                    modulus,
                )
                add(row)
                if local_checked >= 200_000:
                    break
            for _ in range(50_000):
                columns = tuple(
                    sorted(map(int, layer_rng.choice(pool, row_count, replace=False)))
                )
                checked += 1
                row = determinant_vector(
                    linear,
                    np.array(columns, dtype=np.int64),
                    transitions,
                    level_sizes,
                    allowed_indices,
                    modulus,
                )
                add(row)
            break
    for checked, columns in enumerate(combinations(range(width), row_count), start=1):
        row = determinant_vector(
            linear,
            np.array(columns, dtype=np.int64),
            transitions,
            level_sizes,
            allowed_indices,
            modulus,
        )
        if add(row):
            selected.append(columns)
            if len(pivots) == len(allowed_indices):
                return {
                    "n": n,
                    "nodes": node_count,
                    "curve_constant": curve_constant,
                    "curve_linear": curve_linear,
                    "base_v_coefficient": base_v_coefficient,
                    "affine_nodes": affine_nodes,
                    "target_rank": len(allowed_indices),
                    "rank": len(pivots),
                    "checked": checked,
                    "last_chart": columns,
                }
        if checked >= 200_000:
            break
    rng = np.random.default_rng(20261125)
    for _ in range(50_000):
        columns = tuple(sorted(map(int, rng.choice(width, row_count, replace=False))))
        checked += 1
        row = determinant_vector(
            linear,
            np.array(columns, dtype=np.int64),
            transitions,
            level_sizes,
            allowed_indices,
            modulus,
        )
        if add(row) and len(pivots) == len(allowed_indices):
            return {
                "n": n,
                "nodes": node_count,
                "curve_constant": curve_constant,
                "curve_linear": curve_linear,
                "base_v_coefficient": base_v_coefficient,
                "affine_nodes": affine_nodes,
                "target_rank": len(allowed_indices),
                "rank": len(pivots),
                "checked": checked,
                "last_chart": columns,
                "random_completion": True,
            }
    basis_matrix = nmod_mat(
        [list(map(int, row)) for row in pivots.values()], modulus
    )
    nullspace, nullity = basis_matrix.nullspace()
    relations = []
    for relation in range(nullity):
        support = []
        for local_index, ambient_index in enumerate(allowed_indices):
            coefficient = int(nullspace[local_index, relation])
            if coefficient:
                signed = coefficient if coefficient <= modulus // 2 else coefficient - modulus
                support.append((levels[row_count][int(ambient_index)], signed))
        relations.append(support)
    return {
        "n": n,
        "nodes": node_count,
        "curve_constant": curve_constant,
        "curve_linear": curve_linear,
        "base_v_coefficient": base_v_coefficient,
        "affine_nodes": affine_nodes,
        "target_rank": len(allowed_indices),
        "rank": len(pivots),
        "checked": checked,
        "nullity": nullity,
        "null_relations": relations,
    }


if __name__ == "__main__":
    print(run(), flush=True)
