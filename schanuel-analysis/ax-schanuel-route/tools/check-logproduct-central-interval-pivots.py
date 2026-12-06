"""Check the predicted central angular pivot interval before saturation."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-stirling-hilbert.py")
    spec = importlib.util.spec_from_file_location("stirling_hilbert", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ANALYZER = load_analyzer()


def boundary_depth(block: int) -> int:
    return (3 * block + 1) // 2


def check(degree: int, jets: int, prime: int):
    block_size = 2 * degree + 1
    basis, labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    pivots = _ANALYZER.column_rank_profile(rows, len(basis), prime)
    actual = {labels[index] for index in pivots}
    predicted = set()
    profile = []
    for order in range(jets):
        block = order // block_size
        depth = boundary_depth(block)
        lower = -degree - order + depth
        upper = degree + order - depth
        order_labels = {(order, exponent) for exponent in range(lower, upper + 1)}
        predicted.update(order_labels)
        profile.append(
            {
                "order": order,
                "block": block,
                "boundary_depth": depth,
                "predicted_increment": len(order_labels),
            }
        )
    assert len(predicted) <= len(basis), "test range has crossed source saturation"
    assert actual == predicted, {
        "missing": sorted(predicted - actual)[:20],
        "unexpected": sorted(actual - predicted)[:20],
    }
    return {
        "degree": degree,
        "jets": jets,
        "prime": prime,
        "columns": len(basis),
        "pivot_count": len(actual),
        "central_interval_match": True,
        "last_profile": profile[-1],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument(
        "--primes", type=int, nargs="+", default=[1_000_003, 1_000_033]
    )
    args = parser.parse_args()
    for prime in args.primes:
        print(check(args.degree, args.jets, prime), flush=True)
    print("central interval pivot checks passed", flush=True)


if __name__ == "__main__":
    main()
