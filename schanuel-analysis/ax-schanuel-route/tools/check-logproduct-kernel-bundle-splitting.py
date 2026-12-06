"""Check O/O(-1) balancedness of the angular kernel bundle modulo primes."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-stirling-hilbert.py")
    spec = importlib.util.spec_from_file_location("stirling_hilbert", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ANALYZER = load_analyzer()


def twisted_matrix(degree: int, jets: int, twist: int, prime: int):
    basis, labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    source_columns = len(basis)
    target_labels = []
    target_index = {}
    for order in range(jets):
        target_degree = 2 * (degree + order) + twist
        for exponent in range(target_degree + 1):
            target_index[(order, exponent)] = len(target_labels)
            target_labels.append((order, exponent))

    dense = [
        [0] * (source_columns * (twist + 1)) for _ in target_labels
    ]
    for label, row in zip(labels, rows):
        order, angular_exponent = label
        base_exponent = angular_exponent + degree + order
        for shift in range(twist + 1):
            target_row = target_index[(order, base_exponent + shift)]
            source_offset = shift * source_columns
            for column, value in row.items():
                dense[target_row][source_offset + column] = value
    return basis, nmod_mat(dense, prime)


def fibre_rank(degree: int, jets: int, prime: int, point: int):
    basis, labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    dense = [[0] * len(basis) for _ in range(jets)]
    for label, row in zip(labels, rows):
        order, angular_exponent = label
        exponent = angular_exponent + degree + order
        scale = pow(point, exponent, prime)
        for column, value in row.items():
            dense[order][column] = (
                dense[order][column] + scale * value
            ) % prime
    return nmod_mat(dense, prime).rank()


def check(degree: int, jets: int, prime: int):
    basis, untwisted = twisted_matrix(degree, jets, 0, prime)
    _, twisted = twisted_matrix(degree, jets, 1, prime)
    source_dimension = len(basis)
    rank_zero = untwisted.rank()
    rank_one = twisted.rank()
    h0_kernel = source_dimension - rank_zero
    h0_kernel_twist = 2 * source_dimension - rank_one
    generic_fibre_ranks = [
        fibre_rank(degree, jets, prime, point) for point in (1, 2, 3)
    ]
    bundle_image_rank = max(generic_fibre_ranks)
    kernel_bundle_rank = source_dimension - bundle_image_rank
    expected_twist = kernel_bundle_rank + h0_kernel
    return {
        "degree": degree,
        "jets": jets,
        "prime": prime,
        "source_dimension": source_dimension,
        "global_rank": rank_zero,
        "h0_kernel": h0_kernel,
        "fibre_ranks": generic_fibre_ranks,
        "kernel_bundle_rank": kernel_bundle_rank,
        "h0_kernel_twist_1": h0_kernel_twist,
        "balanced_expected_twist_1": expected_twist,
        "balanced_O_Ominus1": h0_kernel_twist == expected_twist,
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
        result = check(args.degree, args.jets, prime)
        print(result, flush=True)
        assert result["balanced_O_Ominus1"], result
    print("kernel bundle splitting checks passed", flush=True)


if __name__ == "__main__":
    main()
