"""Compute the canonical factorial-scaled terminal maximal minor."""

from __future__ import annotations

import argparse
import importlib.util
import sys
from math import factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-anchor-base-locus.py")
    spec = importlib.util.spec_from_file_location("anchor_base_locus", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()
sys.set_int_max_str_digits(0)


def central_bounds(degree: int, order: int):
    block = 2 * degree + 1
    relation_block = order // block
    boundary_depth = (3 * relation_block + 1) // 2
    return (
        -degree - order + boundary_depth,
        degree + order - boundary_depth,
    )


def parity_quotas(degree: int, jets: int, old_rank: int):
    block = 2 * degree + 1
    source_dimension = ((degree + 1) * block) ** 2
    trace_image = 0
    for order in range(jets):
        left, right = central_bounds(degree, order)
        trace_image += sum(1 if exponent % 2 == 0 else -1 for exponent in range(left, right + 1))
    gap = source_dimension - old_rank
    trace_kernel = (1 if degree % 2 == 0 else 0) - trace_image
    return (gap + trace_kernel) // 2, (gap - trace_kernel) // 2, trace_kernel


def analyze(
    degree: int,
    jets: int,
    window_start: int | None,
    use_comb: bool,
    smooth_bound: int,
):
    basis, labels, matrix = ANALYZER.rational_matrix(degree, jets + 1)
    source_dimension = len(basis)
    old_rows = []
    for row, (order, exponent) in enumerate(labels):
        if order >= jets:
            continue
        left, right = central_bounds(degree, order)
        if left <= exponent <= right:
            old_rows.append(row)
    gap = source_dimension - len(old_rows)
    if use_comb:
        even_quota, odd_quota, trace_kernel = parity_quotas(degree, jets, len(old_rows))
        left, right = central_bounds(degree, jets)
        base = left
        if trace_kernel > 0 and base % 2 != 0:
            base += 1
        elif trace_kernel < 0 and base % 2 == 0:
            base += 1
        even_exponents = [n for n in range(base, right + 1) if n % 2 == 0][:even_quota]
        odd_exponents = [n for n in range(base, right + 1) if n % 2 != 0][:odd_quota]
        terminal_exponents = set(even_exponents + odd_exponents)
    else:
        assert window_start is not None
        terminal_exponents = set(range(window_start, window_start + gap))
    terminal_rows = [
        row
        for row, label in enumerate(labels)
        if label[0] == jets and label[1] in terminal_exponents
    ]
    selected = old_rows + terminal_rows
    assert len(terminal_rows) == gap
    assert len(selected) == source_dimension

    integer_rows = []
    for row in selected:
        scale = factorial(labels[row][0])
        integer_row = []
        for column in range(matrix.ncols()):
            value = matrix[row, column]
            numerator = scale * int(value.p)
            denominator = int(value.q)
            quotient, remainder = divmod(numerator, denominator)
            assert remainder == 0
            integer_row.append(quotient)
        integer_rows.append(integer_row)
    determinant = int(fmpz_mat(integer_rows).det())
    residual = abs(determinant)
    factors = {}
    for prime in sp.primerange(2, smooth_bound + 1):
        valuation = 0
        while residual and residual % prime == 0:
            residual //= prime
            valuation += 1
        if valuation:
            factors[prime] = valuation
    return {
        "degree": degree,
        "jets": jets,
        "source_dimension": source_dimension,
        "old_row_count": len(old_rows),
        "terminal_gap": gap,
        "terminal_exponents": sorted(terminal_exponents),
        "determinant_nonzero": determinant != 0,
        "determinant_sign": (determinant > 0) - (determinant < 0),
        "determinant_digits": len(str(abs(determinant))) if determinant else 1,
        "small_prime_factors": factors,
        "residual_nontrivial": residual not in (0, 1),
        "residual_digits": len(str(residual)) if residual else 1,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--window-start", type=int)
    selection.add_argument("--comb", action="store_true")
    parser.add_argument("--smooth-bound", type=int, default=100)
    args = parser.parse_args()
    result = analyze(args.degree, args.jets, args.window_start, args.comb, args.smooth_bound)
    for key, value in result.items():
        print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
