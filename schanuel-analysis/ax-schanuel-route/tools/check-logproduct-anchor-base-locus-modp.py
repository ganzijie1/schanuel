"""Test lowest-weight terminal base-point freeness over finite fields."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp
from flint import nmod_mat


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-stirling-hilbert.py")
    spec = importlib.util.spec_from_file_location("stirling_hilbert", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_ANALYZER = load_analyzer()


def dense_rows(rows, columns: int):
    dense = [[0] * columns for _ in rows]
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            dense[row_index][column] = value
    return dense


def check(degree: int, jets: int, prime: int):
    basis, _labels, rows = _ANALYZER.labeled_rows(degree, jets, prime)
    matrix = nmod_mat(dense_rows(rows, len(basis)), prime)
    kernel, nullity = matrix.nullspace()
    frequency_columns = [
        column
        for column, (i, j, _u, _v) in enumerate(basis)
        if i == 0 and j == 0
    ]
    projection = [
        [int(kernel[column, vector]) for column in frequency_columns]
        for vector in range(nullity)
    ]
    reduced, projection_rank = nmod_mat(projection, prime).rref()
    x, y = sp.symbols("x y")
    frequency_degree = 2 * degree
    generators = []
    for row in range(projection_rank):
        polynomial = 0
        for index in range(len(frequency_columns)):
            coefficient = int(reduced[row, index])
            if coefficient:
                u, v = divmod(index, frequency_degree + 1)
                polynomial += coefficient * x**u * y**v
        generators.append(polynomial)
    groebner = sp.groebner(generators, x, y, modulus=prime, order="lex")
    unit_ideal = len(groebner.polys) == 1 and groebner.polys[0].as_expr() == 1
    return {
        "degree": degree,
        "jets": jets,
        "prime": prime,
        "columns": len(basis),
        "rank": matrix.rank(),
        "kernel_dimension": nullity,
        "lowest_weight_projection_rank": projection_rank,
        "unit_ideal": unit_ideal,
        "groebner_basis_size": len(groebner.polys),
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
        assert result["unit_ideal"], result
    print("modular base-locus checks passed", flush=True)


if __name__ == "__main__":
    main()
