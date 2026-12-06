"""Compute one corrected 16-column source minor for the degree-five fan."""

from __future__ import annotations

import argparse

try:
    from .derive_reciprocal_ferrers_lambda5_prefix18 import load_or_compute
    from .explore_reciprocal_ferrers_lambda3 import PAIRS
except ImportError:
    from derive_reciprocal_ferrers_lambda5_prefix18 import load_or_compute
    from explore_reciprocal_ferrers_lambda3 import PAIRS


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("index", type=int, choices=range(6))
    args = parser.parse_args()
    base = tuple(PAIRS[:15])
    column = PAIRS[15 + args.index]
    pairs = base + (column,)
    polynomial = load_or_compute(
        f"corrected_degree5_source_{column[0]}_{column[1]}", pairs
    )
    print(
        f"corrected degree-five source {column}: {len(polynomial.terms())} terms",
        flush=True,
    )


if __name__ == "__main__":
    main()
