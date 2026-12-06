#!/usr/bin/env python3
"""Exact primitive-content search for nonconsecutive Laguerre index sets."""

import argparse
import importlib.util
from itertools import product
from math import gcd
from pathlib import Path

import mpmath as mp
import sympy as sp


S = sp.symbols("s")
helper_path = Path(__file__).resolve().parent / "explore-proportional-laguerre-overlap.py"
spec = importlib.util.spec_from_file_location("overlap_helper", helper_path)
helper = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(helper)


def two_block(n: int, cut: int, gap: int, shift: int = 0) -> tuple[int, ...]:
    """shift+({0,...,cut-1} union {cut+gap,...,n+gap-1})."""
    if not 1 <= cut < n or gap < 0 or shift < 0:
        raise ValueError("need 1 <= cut < n and nonnegative gap, shift")
    return tuple(shift+i for i in range(cut)) + tuple(
        shift+i+gap for i in range(cut, n)
    )


def partition_of(indices: tuple[int, ...]) -> tuple[int, ...]:
    """Partition lambda with d_i=i+lambda_(n-i), for increasing d_i."""
    if tuple(sorted(indices)) != indices or len(set(indices)) != len(indices):
        raise ValueError("indices must be strictly increasing")
    n = len(indices)
    return tuple(indices[n-1-k]-(n-1-k) for k in range(n))


def endpoint_cache(max_index: int):
    c = helper.connection_exact(max_index+1)
    d = sp.diag(*[sp.factorial(a)**2 for a in range(max_index+1)])
    return c*d*c.T, d


def reduced_polynomial(i_set, j_set, a_full=None, b_full=None):
    i_set, j_set = tuple(i_set), tuple(j_set)
    if len(i_set) != len(j_set):
        raise ValueError("sets must have equal cardinality")
    maximum = max(i_set+j_set)
    if a_full is None:
        a_full, b_full = endpoint_cache(maximum)
    a = a_full.extract(i_set, j_set)
    b = b_full.extract(i_set, j_set)
    overlap = len(set(i_set).intersection(j_set))
    raw = sp.Poly((S*a-b).det(method="domain-ge"), S)
    forced = len(i_set)-overlap
    assert all(raw.nth(k) == 0 for k in range(forced))
    reduced = sp.Poly(sp.cancel(raw.as_expr()/S**forced), S)
    assert reduced.degree() == overlap
    values = [abs(int(value)) for value in reduced.all_coeffs() if value]
    content = 0
    for value in values:
        content = gcd(content, value)
    return reduced, content, overlap


def primitive_log(reduced: sp.Poly, content: int, point) -> mp.mpf:
    value = mp.mpf(0)
    for coefficient in reduced.all_coeffs():
        value = value*point + mp.mpf(int(coefficient))
    return mp.log(abs(value))-mp.log(content)


def canonical_sign(sequence) -> int:
    inversions = sum(sequence[a] > sequence[b]
                     for a in range(len(sequence))
                     for b in range(a+1, len(sequence)))
    return -1 if inversions % 2 else 1


def shape_pool(n: int, gap_max: int, shift_max: int, allow_shift: bool):
    shifts = range(shift_max+1) if allow_shift else (0,)
    return sorted(set(two_block(n, cut, gap, shift)
                      for shift, cut, gap in product(
                          shifts, range(1, n), range(gap_max+1))))


def search(n: int, gap_max: int, shift_max: int, top: int, min_overlap: int):
    rows = shape_pool(n, gap_max, 0, False)
    columns = shape_pool(n, gap_max, shift_max, True)
    maximum = max(max(shape) for shape in rows+columns)
    a_full, b_full = endpoint_cache(maximum)
    point = mp.e+mp.pi
    records = []
    zero_count = 0
    for i_set in rows:
        for j_set in columns:
            if len(set(i_set).intersection(j_set)) < min_overlap:
                continue
            reduced, content, overlap = reduced_polynomial(
                i_set, j_set, a_full, b_full
            )
            try:
                log_primitive = primitive_log(reduced, content, point)
            except ValueError:
                zero_count += 1
                continue
            records.append((log_primitive/(n*n), log_primitive,
                            i_set, j_set, overlap, content,
                            partition_of(i_set), partition_of(j_set)))
    records.sort(key=lambda row: row[0])
    print("# n energy logprimitive I J overlap content lambda mu")
    for row in records[:top]:
        print(n, mp.nstr(row[0], 14), mp.nstr(row[1], 14), *row[2:])
    print("# searched", len(records), "zero_at_point", zero_count)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--nmin", type=int, default=3)
    parser.add_argument("--nmax", type=int, default=7)
    parser.add_argument("--gap-max", type=int, default=3)
    parser.add_argument("--shift-max", type=int, default=4)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--min-overlap", type=int, default=1)
    parser.add_argument("--precision", type=int, default=160)
    args = parser.parse_args()
    mp.mp.dps = args.precision
    for n in range(args.nmin, args.nmax+1):
        search(n, args.gap_max, args.shift_max, args.top, args.min_overlap)


if __name__ == "__main__":
    main()
