#!/usr/bin/env python3
"""Test prescribed odd-tail symbols across several rectangle sizes."""

from __future__ import annotations

import argparse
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


def check(degree: int, boundary_degree: int, prime: int = 1_000_003):
    assert boundary_degree % 2 == 1
    assert boundary_degree <= degree
    block = 2 * degree + 1
    top_layer = 2 * boundary_degree + 1
    power = boundary_degree + 2
    maximum_order = power * block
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
            "constraints": len(constraints),
            "constraint_rank": rank,
            "augmented_rank": augmented_rank,
            "symbol_lifts": augmented_rank == rank,
        }
        assert result["symbol_lifts"], result
        results.append(result)

    return {
        "L": degree,
        "b": boundary_degree,
        "block": block,
        "top_layer": top_layer,
        "annihilator_power": power,
        "maximum_order": maximum_order,
        "row_count": len(labels),
        "relation_dimension": nullity,
        "boundaries": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--boundary-degree", type=int, required=True)
    args = parser.parse_args()
    print(check(args.degree, args.boundary_degree), flush=True)


if __name__ == "__main__":
    main()
