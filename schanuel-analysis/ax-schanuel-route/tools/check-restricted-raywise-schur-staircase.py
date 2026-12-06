#!/usr/bin/env python3
"""Finite audit of the raywise Schur bridge restricted to Lambda_L.

The map audited here is

    R_Z^Lambda = (direct sum_k S_(m_k,a_k)) P_Z | <Lambda_L>,

where P_Z retains only the exterior prefix q<a_k of the *unmultiplied*
source coefficient array on the ray k=q-n.  In particular this is neither
the central restriction of the whole source column nor the central
restriction after multiplication by exp(tz).  The W map is its reflection.

All rank assertions are finite evidence.  Small characteristic-zero ranks
and ranks at two unrelated primes are compared.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat, nmod_mat


HERE = Path(__file__).resolve().parent
PRIMES = (1_000_003, 1_000_033)


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAIR = load("check-explicit-total-degree-central-staircase.py", "restricted_stair")
RAYS = load("check-toeplitz-boundary-generating-function.py", "restricted_rays")


def source_entry_mod(q: int, n: int, column, prime: int) -> int:
    """Coefficient of t^q y^n in y^(i-j)(1+t)^(i+j)e^(t(uy+v/y))."""
    i, j, u, v = column
    value = 0
    for h in range(min(i + j, q) + 1):
        remainder = q - h
        numerator = remainder + n - i + j
        if numerator & 1:
            continue
        p = numerator // 2
        s = remainder - p
        if p < 0 or s < 0:
            continue
        value += (comb(i + j, h) * pow(u, p, prime) * pow(v, s, prime)
                  * pow(factorial(p), -1, prime)
                  * pow(factorial(s), -1, prime))
    return value % prime


def source_entry_exact(q: int, n: int, column) -> Fraction:
    i, j, u, v = column
    value = Fraction(0)
    for h in range(min(i + j, q) + 1):
        remainder = q - h
        numerator = remainder + n - i + j
        if numerator & 1:
            continue
        p = numerator // 2
        s = remainder - p
        if p < 0 or s < 0:
            continue
        value += Fraction(comb(i + j, h) * u ** p * v ** s,
                          factorial(p) * factorial(s))
    return value


def schur_entry_mod(a: int, r: int, q_prefix: int, prime: int) -> int:
    """Closed form for (T_m^-1 B_(m,a))[r,q_prefix]."""
    d = a - q_prefix
    assert d >= 1
    value = pow(factorial(r), -1, prime)
    value *= pow(factorial(d - 1), -1, prime)
    value *= pow(d + r, -1, prime)
    if r & 1:
        value = -value
    return value % prime


def schur_entry_exact(a: int, r: int, q_prefix: int) -> Fraction:
    d = a - q_prefix
    return Fraction((-1) ** r, factorial(r) * factorial(d - 1) * (d + r))


def moment_tail_mod(a: int, r: int, base: int, node: int, prime: int) -> int:
    """Hilbert-moment form of the shifted exponential Schur tail."""
    A = a - base
    assert A >= 1
    value = 0
    for d in range(A):
        value += (comb(A - 1, d) * pow(node, A - 1 - d, prime)
                  * pow(r + d + 1, -1, prime))
    value *= pow(factorial(r), -1, prime)
    value *= pow(factorial(A - 1), -1, prime)
    if r & 1:
        value = -value
    return value % prime


def audit_moment_factorization(prime: int) -> None:
    """Compare convolution and Hilbert-moment formulas on a finite grid."""
    for a in range(1, 35):
        for base in range(a):
            for r in range(12):
                for node in range(10):
                    direct = 0
                    for q0 in range(base, a):
                        direct += (schur_entry_mod(a, r, q0, prime)
                                   * pow(node, q0 - base, prime)
                                   * pow(factorial(q0 - base), -1, prime))
                    assert direct % prime == moment_tail_mod(
                        a, r, base, node, prime)


def data(L: int):
    _B, _Q, size, _surplus = STAIR.ledger(L)
    columns = STAIR.staircase(L, size)
    assert len(columns) == size
    return columns


def block_rows_mod(L: int, sign: int, columns, prime: int):
    """Yield (ray, radial-output-index, row-vector) for R_sign^Lambda."""
    intervals = RAYS.ray_intervals(L, sign)
    kernel_cache = {}

    def exponential_tail(a, r, base, node):
        key = (a, r, base, node)
        if key not in kernel_cache:
            value = 0
            for q0 in range(base, a):
                value += (schur_entry_mod(a, r, q0, prime)
                          * pow(node, q0 - base, prime)
                          * pow(factorial(q0 - base), -1, prime))
            kernel_cache[key] = value % prime
        return kernel_cache[key]

    for ray in sorted(intervals):
        a, b = intervals[ray]
        m = b - a + 1
        # The first min(a,m) rows form a row basis of S_(m,a), by the
        # reciprocal-factorial minor in Note 1037.  Keeping this basis is
        # an exact compression, not a further restriction of the image.
        for r in range(min(a, m)):
            row = []
            for column in columns:
                i, j, u, v = column
                if sign == -1:
                    i, j, u, v = j, i, v, u
                e = i - j
                degree = i + j
                value = 0
                # On a Z ray, k=h+2w-e is independent of the exponent p
                # of the u exponential.  Thus the prefix is a sum of
                # shifted one-node exponential sequences.
                for h in range(degree + 1):
                    numerator = ray + e - h
                    if numerator < 0 or numerator & 1:
                        continue
                    w = numerator // 2
                    base = h + w
                    if base >= a:
                        continue
                    value += (comb(degree, h) * pow(v, w, prime)
                              * pow(factorial(w), -1, prime)
                              * exponential_tail(a, r, base, u))
                row.append(value % prime)
            yield ray, r, row


def block_rows_exact(L: int, sign: int, columns):
    intervals = RAYS.ray_intervals(L, sign)
    kernel_cache = {}

    def exponential_tail(a, r, base, node):
        key = (a, r, base, node)
        if key not in kernel_cache:
            value = Fraction(0)
            for q0 in range(base, a):
                value += (schur_entry_exact(a, r, q0)
                          * Fraction(node ** (q0 - base), factorial(q0 - base)))
            kernel_cache[key] = value
        return kernel_cache[key]

    for ray in sorted(intervals):
        a, b = intervals[ray]
        for r in range(min(a, b - a + 1)):
            row = []
            for column in columns:
                i, j, u, v = column
                if sign == -1:
                    i, j, u, v = j, i, v, u
                e = i - j
                degree = i + j
                value = Fraction(0)
                for h in range(degree + 1):
                    numerator = ray + e - h
                    if numerator < 0 or numerator & 1:
                        continue
                    w = numerator // 2
                    base = h + w
                    if base >= a:
                        continue
                    value += (Fraction(comb(degree, h) * v ** w, factorial(w))
                              * exponential_tail(a, r, base, u))
                row.append(value)
            yield ray, r, row


def modular_matrix(L: int, sign: int, columns, prime: int):
    rows = list(block_rows_mod(L, sign, columns, prime))
    matrix = nmod_mat(len(rows), len(columns), prime)
    for i, (_ray, _r, row) in enumerate(rows):
        for j, value in enumerate(row):
            if value:
                matrix[i, j] = value
    return rows, matrix


def prefix_matrix(L: int, sign: int, columns, prime: int):
    """The uncompressed prefix map P_sign, for comparison with Schur."""
    labels = []
    for ray, (a, _b) in sorted(RAYS.ray_intervals(L, sign).items()):
        labels.extend((q, sign * (q - ray)) for q in range(a))
    matrix = nmod_mat(len(labels), len(columns), prime)
    for r, (q, n) in enumerate(labels):
        for c, column in enumerate(columns):
            value = source_entry_mod(q, n, column, prime)
            if value:
                matrix[r, c] = value
    return labels, matrix


def exact_matrix(L: int, sign: int, columns):
    rows = list(block_rows_exact(L, sign, columns))
    matrix = fmpq_mat(len(rows), len(columns))
    for i, (_ray, _r, row) in enumerate(rows):
        for j, value in enumerate(row):
            if value:
                matrix[i, j] = fmpq(value.numerator, value.denominator)
    return rows, matrix


def selected_column_rank(matrix, indices, prime: int) -> int:
    if not indices:
        return 0
    sub = nmod_mat(matrix.nrows(), len(indices), prime)
    for r in range(matrix.nrows()):
        for out, c in enumerate(indices):
            value = matrix[r, c]
            if value:
                sub[r, out] = value
    return sub.rank()


def row_block_rank(rows, matrix, ray, prime: int) -> int:
    indices = [i for i, (value, _r, _row) in enumerate(rows) if value == ray]
    block = nmod_mat(len(indices), matrix.ncols(), prime)
    for out, r in enumerate(indices):
        for c in range(matrix.ncols()):
            value = matrix[r, c]
            if value:
                block[out, c] = value
    return block.rank()


def profiles(L: int, columns, rows, matrix, prime: int):
    u_groups = defaultdict(list)
    v_groups = defaultdict(list)
    degree_groups = defaultdict(list)
    for index, column in enumerate(columns):
        i, j, u, v = column
        u_groups[u].append(index)
        v_groups[v].append(index)
        degree_groups[sum(column)].append(index)

    ray_profile = []
    for ray in sorted({value for value, _r, _row in rows}):
        rank = row_block_rank(rows, matrix, ray, prime)
        if rank:
            ray_profile.append((ray, rank))

    cumulative = []
    active = []
    for degree in sorted(degree_groups):
        active.extend(degree_groups[degree])
        cumulative.append((degree, len(active), selected_column_rank(matrix, active, prime)))

    transposed_rref, transposed_rank = matrix.transpose().rref()
    pivot_row_indices = []
    for r in range(transposed_rank):
        pivot = next(c for c in range(transposed_rref.ncols())
                     if transposed_rref[r, c])
        pivot_row_indices.append(pivot)

    return {
        "by_u_node": [(u, len(ids), selected_column_rank(matrix, ids, prime))
                      for u, ids in sorted(u_groups.items())],
        "by_v_node": [(v, len(ids), selected_column_rank(matrix, ids, prime))
                      for v, ids in sorted(v_groups.items())],
        "by_total_degree": [(d, len(ids), selected_column_rank(matrix, ids, prime))
                            for d, ids in sorted(degree_groups.items())],
        "cumulative_total_degree": cumulative,
        "nonzero_ray_ranks": ray_profile,
        "sum_individual_ray_ranks": sum(rank for _ray, rank in ray_profile),
        "lexicographic_pivot_rows": [rows[index][:2] for index in pivot_row_indices],
    }


def audit(L: int, primes=PRIMES):
    columns = data(L)
    modular = {}
    first = None
    for prime in primes:
        rows, matrix = modular_matrix(L, 1, columns, prime)
        rank = matrix.rank()
        modular[prime] = rank
        if first is None:
            first = profiles(L, columns, rows, matrix, prime)
    assert len(set(modular.values())) == 1

    exact = None
    if L <= 2:
        _rows_exact, matrix_exact = exact_matrix(L, 1, columns)
        exact = matrix_exact.rank()
        assert exact == next(iter(modular.values()))

    # Reflection exchanges i<->j and u<->v.  Lambda_L is invariant under
    # that exchange, so the W rank must agree; audit it at the first prime.
    _wrows, wmatrix = modular_matrix(L, -1, columns, primes[0])
    w_rank = wmatrix.rank()
    assert w_rank == next(iter(modular.values()))

    prefix_labels, prefix = prefix_matrix(L, 1, columns, primes[0])
    prefix_rank = prefix.rank()

    return {
        "L": L,
        "columns": len(columns),
        "restricted_Z_rank_exact": exact,
        "restricted_Z_ranks_mod_p": modular,
        "restricted_W_rank": w_rank,
        "prefix_rows": len(prefix_labels),
        "uncompressed_prefix_rank": prefix_rank,
        "schur_kernel_on_prefix_image": prefix_rank - next(iter(modular.values())),
        "profiles": first,
    }


def light_audit(L: int, primes=PRIMES):
    """Only the restricted Z ranks; suitable for the larger L=5 audit."""
    columns = data(L)
    ranks = {}
    compressed_rows = None
    for prime in primes:
        rows, matrix = modular_matrix(L, 1, columns, prime)
        compressed_rows = len(rows)
        ranks[prime] = matrix.rank()
    assert len(set(ranks.values())) == 1
    return {"L": L, "columns": len(columns),
            "compressed_rows": compressed_rows,
            "restricted_Z_ranks_mod_p": ranks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--primes", nargs="*", type=int, default=list(PRIMES))
    parser.add_argument("--light", action="store_true",
                        help="compute only one-sided modular ranks")
    args = parser.parse_args()
    audit_moment_factorization(args.primes[0])
    for degree in args.degrees:
        report = (light_audit(degree, tuple(args.primes)) if args.light
                  else audit(degree, tuple(args.primes)))
        print(report, flush=True)
    print("PASS (finite audit): restricted raywise Schur ranks and decompositions")
