#!/usr/bin/env python3
"""Check that the b=3 Veronese symbol lifts to exact row relations at L=5."""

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


_BLOCK5 = load_module(
    "logproduct_block5_coupling", "analyze-logproduct-block5-coupling.py"
)
_ANALYZER = _BLOCK5._ANALYZER
_ANNIHILATOR = _BLOCK5._ANNIHILATOR
_BLOCK3 = _BLOCK5._BLOCK3


def source_kernel(degree: int, maximum_order: int, prime: int):
    basis, labels, rows = _ANALYZER.labeled_rows(
        degree, maximum_order + 1, prime
    )
    source_transpose = [[0] * len(rows) for _ in basis]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            source_transpose[column][row_index] = value
    kernel, nullity = nmod_mat(source_transpose, prime).nullspace()
    return labels, kernel, nullity


def symbol_relation(
    degree: int,
    layer: int,
    power: int,
    upper: bool,
    labels,
    prime: int,
):
    label_indices = {label: index for index, label in enumerate(labels)}
    first_operator = _ANNIHILATOR.annihilator_coefficients(degree, prime)
    operator = _BLOCK3.operator_power(first_operator, power, prime)
    relation = {}
    _BLOCK5.add_normalized_layer_relation(
        relation,
        degree,
        layer,
        operator,
        1,
        0,
        upper,
        label_indices,
        prime,
    )
    return relation


def boundary_layer(degree: int, label, upper: bool) -> int:
    order, exponent = label
    return degree + order - exponent if upper else degree + order + exponent


def check_boundary(
    degree: int,
    labels,
    kernel,
    nullity: int,
    upper: bool,
    prime: int,
):
    # The b=3 associated-graded relation begins at h=2b+1=7 and uses P^(b+2).
    top_layer = 7
    prescribed = symbol_relation(
        degree, top_layer, 5, upper, labels, prime
    )
    constraints = [
        row
        for row, label in enumerate(labels)
        if boundary_layer(degree, label, upper) >= top_layer
    ]
    target = []
    nonzero_top = 0
    for row in constraints:
        layer = boundary_layer(degree, labels[row], upper)
        value = prescribed.get(row, 0) if layer == top_layer else 0
        target.append(value)
        nonzero_top += bool(value)
    assert nonzero_top

    restricted = [
        [int(kernel[row, column]) for column in range(nullity)]
        for row in constraints
    ]
    matrix = nmod_mat(restricted, prime)
    rank = matrix.rank()
    augmented = nmod_mat(
        [restricted[row] + [target[row]] for row in range(len(constraints))],
        prime,
    )
    augmented_rank = augmented.rank()
    result = {
        "boundary": "upper" if upper else "lower",
        "constraint_rows": len(constraints),
        "kernel_dimension": nullity,
        "constraint_rank": rank,
        "augmented_rank": augmented_rank,
        "zero_top_kernel_dimension": nullity - rank,
        "prescribed_top_support": nonzero_top,
        "symbol_lifts": augmented_rank == rank,
    }
    assert result["symbol_lifts"], result
    return result


def main() -> None:
    degree = 5
    prime = 1_000_003
    maximum_order = 5 * (2 * degree + 1)
    labels, kernel, nullity = source_kernel(degree, maximum_order, prime)
    print({"row_count": len(labels), "nullity": nullity}, flush=True)
    for upper in (False, True):
        print(
            check_boundary(
                degree, labels, kernel, nullity, upper, prime
            ),
            flush=True,
        )


if __name__ == "__main__":
    main()
