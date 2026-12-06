#!/usr/bin/env python3
"""Show the lifted b=3 top symbols are new modulo all b=1 relations."""

from __future__ import annotations

import importlib.util
from pathlib import Path

from flint import nmod_mat


def load_module(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_LIFT = load_module(
    "logproduct_b3_symbol_lift", "check-logproduct-b3-symbol-lift.py"
)
_BLOCK5 = _LIFT._BLOCK5
_ANNIHILATOR = _LIFT._ANNIHILATOR
_BLOCK3 = _LIFT._BLOCK3


def known_relation_basis(
    degree: int,
    maximum_order: int,
    labels,
    prime: int,
):
    label_indices = {label: index for index, label in enumerate(labels)}
    first_operator = _ANNIHILATOR.annihilator_coefficients(degree, prime)
    relations = []
    block = 2 * degree + 1
    for upper in (False, True):
        for layer in range(6):
            onset = max(1, layer) * block
            for base_order in range(maximum_order - onset + 1):
                relations.append(
                    _BLOCK3.chart_relation(
                        degree,
                        layer,
                        base_order,
                        upper,
                        first_operator,
                        label_indices,
                        prime,
                    )
                )
        for coupling_layer in (3, 4, 5):
            onset = coupling_layer * block
            for base_order in range(maximum_order - onset + 1):
                relations.append(
                    _BLOCK5.coupling_relation(
                        degree,
                        coupling_layer,
                        base_order,
                        upper,
                        first_operator,
                        label_indices,
                        prime,
                    )
                )

    matrix = _BLOCK3.matrix_from_columns(relations, len(labels), prime)
    rank = matrix.rank()
    pivots = _BLOCK3.pivot_columns(matrix, rank)
    assert rank == 366, rank
    return [relations[index] for index in pivots]


def check_boundary(
    degree: int,
    labels,
    kernel,
    nullity: int,
    known_relations,
    upper: bool,
    prime: int,
):
    top_layer = 7
    prescribed = _LIFT.symbol_relation(
        degree, top_layer, 5, upper, labels, prime
    )
    constraints = [
        row
        for row, label in enumerate(labels)
        if _LIFT.boundary_layer(degree, label, upper) >= top_layer
    ]
    target = [
        prescribed.get(row, 0)
        if _LIFT.boundary_layer(degree, labels[row], upper) == top_layer
        else 0
        for row in constraints
    ]

    restricted_kernel = [
        [int(kernel[row, column]) for column in range(nullity)]
        for row in constraints
    ]
    kernel_rank = nmod_mat(restricted_kernel, prime).rank()
    kernel_augmented_rank = nmod_mat(
        [
            restricted_kernel[row] + [target[row]]
            for row in range(len(constraints))
        ],
        prime,
    ).rank()

    restricted_known = [
        [relation.get(row, 0) for relation in known_relations]
        for row in constraints
    ]
    known_rank = nmod_mat(restricted_known, prime).rank()
    known_augmented_rank = nmod_mat(
        [
            restricted_known[row] + [target[row]]
            for row in range(len(constraints))
        ],
        prime,
    ).rank()

    result = {
        "boundary": "upper" if upper else "lower",
        "kernel_constraint_rank": kernel_rank,
        "kernel_augmented_rank": kernel_augmented_rank,
        "known_constraint_rank": known_rank,
        "known_augmented_rank": known_augmented_rank,
        "symbol_lifts": kernel_augmented_rank == kernel_rank,
        "new_mod_known": known_augmented_rank == known_rank + 1,
    }
    assert result["symbol_lifts"], result
    assert result["new_mod_known"], result
    return result


def main() -> None:
    degree = 5
    prime = 1_000_003
    maximum_order = 5 * (2 * degree + 1)
    labels, kernel, nullity = _LIFT.source_kernel(
        degree, maximum_order, prime
    )
    known_relations = known_relation_basis(
        degree, maximum_order, labels, prime
    )
    print(
        {
            "row_count": len(labels),
            "full_relation_dimension": nullity,
            "known_relation_dimension": len(known_relations),
            "quotient_dimension": nullity - len(known_relations),
        },
        flush=True,
    )
    for upper in (False, True):
        print(
            check_boundary(
                degree,
                labels,
                kernel,
                nullity,
                known_relations,
                upper,
                prime,
            ),
            flush=True,
        )


if __name__ == "__main__":
    main()
