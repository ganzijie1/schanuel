#!/usr/bin/env python3
"""Audit the exact lower Toeplitz map of the active symbol.

This separates three facts:
  * the active truncated Toeplitz map has the predicted rank;
  * an explicit maximal minor is nonzero (modularly, and optionally over Q);
  * the packet activation layers do NOT give a full initial-monomial minor,
    because many columns collide on the same (q,d) row.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter, defaultdict
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat
import sympy as sp


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SHELL = load("check-residual-kernel-shell-labels.py", "toeplitz_shell")
PACKETS = load("check-active-transition-packets.py", "toeplitz_packets")
BOUNDARY = SHELL.BOUNDARY


def active_data(s: int, prime: int):
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    raw, row_labels, source_labels = SHELL.page_data(s, 0, prime)
    row_indices = [i for i, (_q, d, _layer) in
                   enumerate(row_labels[:B*R]) if d >= 2]
    column_indices = [i for i, label in enumerate(source_labels)
                      if label[1:] not in ((0, 0, 0), (1, 0, 0))]
    matrix = nmod_mat([[raw[i, j] for j in column_indices]
                       for i in row_indices], prime)
    rows = tuple(row_labels[i][:2] for i in row_indices)
    columns = tuple(source_labels[i] for i in column_indices)
    return matrix, rows, columns


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return tuple(next(j for j in range(matrix.ncols()) if reduced[i, j])
                 for i in range(rank))


def selected_matrix(matrix, all_rows, all_columns, rows, columns, prime):
    ri = [all_rows.index(label) for label in rows]
    ci = [all_columns.index(label) for label in columns]
    return nmod_mat([[matrix[i, j] for j in ci] for i in ri], prime)


def consecutive_row_layers(rows):
    layers = defaultdict(list)
    for q, d in rows:
        layers[q].append(d)
    answer = {}
    for q in sorted(layers):
        values = sorted(layers[q])
        assert values == list(range(2, values[-1]+1))
        answer[q] = (2, values[-1])
    return answer


def column_layers(columns):
    layers = defaultdict(list)
    for u, a, r, v in columns:
        layers[u].append((a, r, v))
    return {u: tuple(values) for u, values in sorted(layers.items())}


def packet_initial_collision(s: int, prime: int):
    assigned = []
    for index, (name, packet) in enumerate(PACKETS.packets(s)):
        source_u = s + index
        for a, r, v in packet:
            row = (source_u+r+v, a+r+2*v)
            assigned.append(((source_u, a, r, v), row, name))
    rows = tuple(sorted(set(row for _column, row, _name in assigned)))
    matrix = nmod_mat(len(rows), len(assigned), prime)
    for j, ((_u, a, r, v), row, _name) in enumerate(assigned):
        # This is the coefficient of the unique least monomial of the column.
        matrix[rows.index(row), j] = pow(2, r, prime)
    multiplicities = Counter(row for _column, row, _name in assigned)
    return {
        "columns": len(assigned),
        "distinct_initial_rows": len(rows),
        "initial_rank": matrix.rank(),
        "collisions": tuple((row, multiplicities[row]) for row in rows
                            if multiplicities[row] > 1),
        "assignments": tuple(assigned),
    }


@lru_cache(None)
def exact_coefficient(kind, deficit: int, t_degree: int):
    a, r, v = kind
    answer = sp.Rational(0)
    for alpha in range(r+1):
        for ell in range(v, t_degree+1):
            beta = t_degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            nb = (1 if beta == 0 else
                  (-1)**beta * comb(a+beta-1, beta))
            numerator = (comb(r, alpha) * 2**(r-alpha) * nb
                         * factorial(v) * BOUNDARY.stirling2(ell, v))
            answer += sp.Rational(numerator, factorial(ell))
    return answer


def exact_minor(rows, columns):
    matrix = sp.MutableSparseMatrix(len(rows), len(columns), {})
    for i, (q, d) in enumerate(rows):
        for j, (u, a, r, v) in enumerate(columns):
            if q >= u:
                matrix[i, j] = exact_coefficient((a, r, v), d, q-u)
    return matrix.det(method="domain-ge")


def rational_mod(value, prime: int):
    numerator, denominator = sp.fraction(value)
    return int(numerator) * pow(int(denominator), -1, prime) % prime


def audit(s: int, primes, exact: bool):
    first, all_rows, all_columns = active_data(s, primes[0])
    row_indices = pivot_columns(first.transpose())
    column_indices = pivot_columns(first)
    rows = tuple(all_rows[i] for i in row_indices)
    columns = tuple(all_columns[i] for i in column_indices)
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    F = s*(s+1)*(3*s*s+8*s+7)//3
    expected_rank = B*(R-2)-F
    assert len(rows) == len(columns) == expected_rank

    determinants = {}
    for prime in primes:
        matrix, rows_again, columns_again = active_data(s, prime)
        minor = selected_matrix(matrix, rows_again, columns_again,
                                rows, columns, prime)
        assert matrix.rank() == expected_rank
        assert minor.rank() == expected_rank
        determinants[prime] = int(minor.det())

    exact_det = exact_minor(rows, columns) if exact else None
    if exact_det is not None:
        assert exact_det
        for prime, residue in determinants.items():
            assert rational_mod(exact_det, prime) == residue

    collision = packet_initial_collision(s, primes[0])
    assert collision["initial_rank"] < R-2
    return {
        "s": s, "B": B, "R_minus_2": R-2, "F": F,
        "toeplitz_shape": (B*(R-2), B*(R-2)),
        "rank": expected_rank,
        "row_layers": consecutive_row_layers(rows),
        "column_layers": column_layers(columns),
        "determinants_mod_p": determinants,
        "exact_determinant": exact_det,
        "packet_initial_collision": collision,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    parser.add_argument("--exact", action="store_true")
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page, tuple(args.primes), args.exact), flush=True)
    print("PASS: exact active Toeplitz ranks and explicit maximal pivots audited")
    print("OBSTRUCTION: packet activation has colliding initial rows, so the "
          "t=2 packet minors do not formally lift to Toeplitz pivots")
