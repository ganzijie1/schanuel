#!/usr/bin/env python3
"""Deterministic randomized layer-order audit for missing-edge band packing."""

from __future__ import annotations

import argparse
import importlib.util
import random
from collections import defaultdict
from pathlib import Path

from flint import nmod_mat


def load_base():
    path = Path(__file__).with_name("analyze-missing-edge-greedy-allocation.py")
    spec = importlib.util.spec_from_file_location("greedy", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def trial(base, degree: int, prime: int, seed: int):
    order = base.cutoff(degree)
    powers = base.phi_powers(2 * degree, order, prime)
    rows = [
        (radial, exponent)
        for radial in range(order)
        for exponent in range(2 * (degree + radial) + 1)
    ]
    groups = list(base.columns_by_collision_fibre(degree).items())
    layers = defaultdict(list)
    for item in groups:
        layers[(sum(item[0]) - 2 * degree) // 2].append(item)

    rng = random.Random(seed)
    used = set()
    selected = []
    for layer in sorted(layers):
        layer_groups = layers[layer][:]
        rng.shuffle(layer_groups)
        for _label, columns in layer_groups:
            available = [row for row in rows if row not in used]
            pivots = base.pivot_columns(
                base.local_matrix(columns, available, degree, powers, prime)
            )
            if len(pivots) != len(columns):
                return {"local_failure": True, "layer": layer}
            chosen = [available[index] for index in pivots]
            used.update(chosen)
            selected.extend(chosen)

    columns = [column for _label, fibre in groups for column in fibre]
    matrix = nmod_mat(
        [
            [base.coefficient(column, row, degree, powers, prime) for column in columns]
            for row in selected
        ],
        prime,
    )
    return {
        "local_failure": False,
        "columns": len(columns),
        "rank": matrix.rank(),
        "max_radial": max(row[0] for row in selected),
        "cutoff": order,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--prime", type=int, default=1_000_003)
    parser.add_argument("--seed", type=int, default=19)
    args = parser.parse_args()
    base = load_base()
    for degree in args.degrees:
        result = trial(base, degree, args.prime, args.seed)
        print(f"L={degree}: {result}", flush=True)
        if result.get("local_failure") or result["rank"] != result["columns"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
