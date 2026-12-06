#!/usr/bin/env python3
"""Test the block-leading, rather than whole-layer, symbol for b=5."""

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


def main() -> None:
    degree = 5
    boundary_degree = 5
    prime = 1_000_003
    block = 2 * degree + 1
    power = boundary_degree + 2
    top_layer = 2 * boundary_degree + 1
    maximum_order = power * block
    previous_block_end = (power - 1) * block

    labels, kernel, nullity = _LIFT.source_kernel(
        degree, maximum_order, prime
    )
    results = []
    for upper in (False, True):
        prescribed = _LIFT.symbol_relation(
            degree,
            top_layer,
            power,
            upper,
            labels,
            prime,
        )
        constraints = []
        target = []
        for row, label in enumerate(labels):
            order, _exponent = label
            layer = _LIFT.boundary_layer(degree, label, upper)
            if layer > top_layer:
                constraints.append(row)
                target.append(0)
            elif layer == top_layer and order > previous_block_end:
                constraints.append(row)
                target.append(prescribed.get(row, 0))

        assert any(target)
        restricted = [
            [int(kernel[row, column]) for column in range(nullity)]
            for row in constraints
        ]
        rank = nmod_mat(restricted, prime).rank()
        augmented_rank = nmod_mat(
            [
                restricted[row] + [target[row]]
                for row in range(len(constraints))
            ],
            prime,
        ).rank()
        result = {
            "boundary": "upper" if upper else "lower",
            "constraint_rows": len(constraints),
            "constraint_rank": rank,
            "augmented_rank": augmented_rank,
            "top_block_start": previous_block_end + 1,
            "top_block_end": maximum_order,
            "prescribed_support": sum(bool(value) for value in target),
            "block_symbol_lifts": rank == augmented_rank,
            "expected_coarse_symbol_failure": augmented_rank == rank + 1,
        }
        assert result["expected_coarse_symbol_failure"], result
        results.append(result)

    print(
        {
            "L": degree,
            "b": boundary_degree,
            "row_count": len(labels),
            "relation_dimension": nullity,
            "top_layer": top_layer,
            "annihilator_power": power,
            "boundaries": results,
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
