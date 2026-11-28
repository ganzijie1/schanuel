"""Tests raw-minor initial forms in the A=1 tableau weight."""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from adjacent_ideal_span_scan import homogeneous_monomials
from degree_filtration_rank_scan import symbolic_matrix
from periodic_wall_tableau_count import inversion_rank


def initial_rank(spectral_ratio: int) -> tuple[int, list[int], int]:
    matrix, _, variables = symbolic_matrix(
        1, spectral_base=1, spectral_ratio=spectral_ratio
    )
    allowed = []
    weights = []
    for monomial in homogeneous_monomials(variables, 4):
        polynomial = sp.Poly(monomial, *variables)
        exponents = tuple(polynomial.degree(variable) for variable in variables)
        if exponents[1] + exponents[3] >= 2:
            allowed.append(monomial)
            weights.append(inversion_rank(exponents))

    rows = []
    for columns in combinations(range(matrix.cols), matrix.rows):
        minor = sp.Poly(
            sp.expand(matrix[:, columns].det(method="domain-ge")), *variables
        )
        row = [minor.coeff_monomial(monomial) for monomial in allowed]
        support = [index for index, value in enumerate(row) if value]
        if not support:
            continue
        initial_weight = min(weights[index] for index in support)
        rows.append(
            [
                value if weights[index] == initial_weight else 0
                for index, value in enumerate(row)
            ]
        )

    initial = sp.Matrix(rows)
    layer_ranks = [
        initial[:, [index for index, weight in enumerate(weights) if weight == level]].rank()
        for level in range(max(weights) + 1)
    ]
    return initial.rank(), layer_ranks, len(rows)


if __name__ == "__main__":
    expected_layers = [1, 1, 2, 2, 1, 1, 0, 0, 0]
    for ratio in (-2, -1, 2, 3):
        rank, layers, nonzero = initial_rank(ratio)
        assert rank == 8
        assert layers == expected_layers
        assert nonzero == 408
        print(
            f"q={ratio} nonzero-minors={nonzero} "
            f"raw-initial-rank={rank} layer-ranks={layers}"
        )
