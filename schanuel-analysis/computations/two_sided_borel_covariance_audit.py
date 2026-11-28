"""Audit infinitesimal two-sided covariance for adjacent Borel moves.

For a linear pencil M(x)=sum_s x_s M_s and a variable derivation
X=x_target d/dx_source, first-order covariance would mean

    X M = L M + M R

with constant output/input operators L,R.  Such an identity immediately
implies that the span of maximal-minor coefficients is X-stable.
"""

from __future__ import annotations

import sympy as sp
from flint import nmod_mat

from degree_filtration_rank_scan import symbolic_matrix


def coefficient_matrices(additive_bound: int, ratio: int = 2):
    matrix, _, variables = symbolic_matrix(
        additive_bound, spectral_base=1, spectral_ratio=ratio
    )
    pieces = [
        matrix.applyfunc(lambda entry, variable=variable: sp.expand(entry).coeff(variable))
        for variable in variables
    ]
    return matrix.rows, matrix.cols, variables, pieces


def covariance_system(
    additive_bound: int, source: int, target: int, ratio: int = 2
):
    rows, columns, variables, pieces = coefficient_matrices(additive_bound, ratio)
    unknown_count = rows * rows + columns * columns
    system = []
    constant = []
    for variable_index, piece in enumerate(pieces):
        desired = pieces[source] if variable_index == target else sp.zeros(rows, columns)
        for row in range(rows):
            for column in range(columns):
                equation = [0] * unknown_count
                for middle in range(rows):
                    equation[row * rows + middle] = int(piece[middle, column])
                offset = rows * rows
                for middle in range(columns):
                    equation[offset + middle * columns + column] = int(piece[row, middle])
                system.append(equation)
                constant.append(int(desired[row, column]))

    modular_results = []
    for modulus in (1_000_003, 1_000_033):
        matrix = nmod_mat(system, modulus)
        augmented = nmod_mat(
            [row + [value] for row, value in zip(system, constant)], modulus
        )
        modular_results.append((modulus, matrix.rank(), augmented.rank()))
    solvable = all(rank == augmented_rank for _, rank, augmented_rank in modular_results)
    return {
        "source": str(variables[source]),
        "target": str(variables[target]),
        "unknowns": unknown_count,
        "equations": len(system),
        "modular_ranks": modular_results,
        "solvable_mod_both": solvable,
    }


def joint_obstruction_rank(additive_bound: int, ratio: int = 2):
    rows, columns, variables, pieces = coefficient_matrices(additive_bound, ratio)
    width = additive_bound + 1
    arrows = []
    for level in range(width):
        arrows.append((level, width + level))
        if level + 1 < width:
            arrows.append((width + level, level + 1))

    unknown_count = rows * rows + columns * columns
    system = []
    desired_columns = [[] for _ in arrows]
    for variable_index, piece in enumerate(pieces):
        for row in range(rows):
            for column in range(columns):
                equation = [0] * unknown_count
                for middle in range(rows):
                    equation[row * rows + middle] = int(piece[middle, column])
                offset = rows * rows
                for middle in range(columns):
                    equation[offset + middle * columns + column] = int(piece[row, middle])
                system.append(equation)
                for arrow_index, (source, target) in enumerate(arrows):
                    desired_columns[arrow_index].append(
                        int(pieces[source][row, column])
                        if variable_index == target
                        else 0
                    )

    results = []
    for modulus in (1_000_003, 1_000_033):
        base = nmod_mat(system, modulus).rank()
        augmented_rows = [
            row + [desired[column] for desired in desired_columns]
            for column, row in enumerate(system)
        ]
        joint = nmod_mat(augmented_rows, modulus).rank()
        results.append((modulus, base, joint, joint - base))
    return {
        "A": additive_bound,
        "arrows": [
            (str(variables[source]), str(variables[target]))
            for source, target in arrows
        ],
        "joint_modular_ranks": results,
    }


def run(max_bound: int = 2) -> None:
    for bound in range(1, max_bound + 1):
        width = bound + 1
        # Variable order is p_0,...,p_A,r_0,...,r_A.  The right-Borel
        # adjacent arrows in interleaved order are p_i -> r_i and
        # r_i -> p_(i+1).
        arrows = []
        for level in range(width):
            arrows.append((level, width + level))
            if level + 1 < width:
                arrows.append((width + level, level + 1))
        for source, target in arrows:
            result = covariance_system(bound, source, target)
            print(f"A={bound}: {result}", flush=True)


if __name__ == "__main__":
    run()
    for bound in (1, 2, 3):
        print(joint_obstruction_rank(bound), flush=True)
