#!/usr/bin/env python3
"""Exact-Q top-face audit in the actual boundary-relation quotient."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE/filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BOUNDARY = load("check-general-stable-boundary-symbol.py", "spill_boundary")
ENDPOINT = load("check-general-endpoint-symbol.py", "spill_endpoint")


def fq(value):
    value = Fraction(value)
    return fmpq(value.numerator, value.denominator)


def source_multiplier(u: int, h: int):
    if u == 0:
        return Fraction(int(h == 0))
    return Fraction(factorial(u)*ENDPOINT.stirling2(u+h, u),
                    factorial(u+h))


def page_chart(s: int):
    D = 2*s+1
    honest = tuple((a, r, v) for a in range(D+1) for r in range(a+1)
                   for v in range((D-a-r)//2+1))
    return BOUNDARY.saturated_chart(s, honest)


def page_data(s: int, level: int):
    D = 2*s+1
    R = 2*(s+1)**2
    B = s*s+3*s+1
    chart = page_chart(s)
    row_labels = ([(q, d, "lower") for q in range(B) for d in range(R)]
                  + [(q, d, "old") for q in range(B, B+s)
                     for d in range(2, R)]
                  + [(B+s, d, "current") for d in range(2, D+1)])
    rows = []
    for q, d, _layer in row_labels:
        row = [fmpq(0)]*(B*R)
        for u in range(max(0, q-B+1), min(B-1, q)+1):
            degree = q-u
            for c, kind in enumerate(chart):
                value = Fraction(0)
                for h in range(min(level, degree)+1):
                    value += (source_multiplier(u, h)
                              * ENDPOINT.coefficient(kind, d, degree-h))
                if value:
                    row[u*R+c] = fq(value)
        rows.append(row)
    return fmpq_mat(rows), row_labels


def row_slice(matrix, start: int, stop: int):
    return fmpq_mat([[matrix[i, j] for j in range(matrix.ncols())]
                     for i in range(start, stop)])


def row_basis(matrix):
    reduced, rank = matrix.rref()
    return fmpq_mat([[reduced[i, j] for j in range(matrix.ncols())]
                     for i in range(rank)])


def pivots(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def normalize_source_basis(matrix, s: int, level: int):
    R = 2*(s+1)**2
    B = s*s+3*s+1
    q = fmpq_mat(B, B)
    for u in range(B):
        for h in range(min(level, B-1-u)+1):
            q[u+h, u] = fq(source_multiplier(u, h))
    inverse = q.inv()
    normalized = fmpq_mat(matrix.nrows(), matrix.ncols())
    for row in range(matrix.nrows()):
        for kind in range(R):
            for out_u in range(B):
                normalized[row, out_u*R+kind] = sum(
                    (matrix[row, in_u*R+kind]*inverse[in_u, out_u]
                     for in_u in range(B)), fmpq(0))
    return normalized


def residual_boundary_kernel(matrix, lower_count: int):
    transpose = matrix.transpose()
    reduced, rank = transpose.rref()
    pivot_columns = [next(j for j in range(transpose.ncols())
                          if reduced[i, j]) for i in range(rank)]
    free_columns = [j for j in range(transpose.ncols())
                    if j not in pivot_columns]
    full = fmpq_mat(transpose.ncols(), len(free_columns))
    for basis, free in enumerate(free_columns):
        full[free, basis] = 1
        for row, pivot in enumerate(pivot_columns):
            full[pivot, basis] = -reduced[row, free]
    nullity = len(free_columns)
    assert transpose*full == fmpq_mat(transpose.nrows(), nullity)
    boundary = matrix.nrows()-lower_count
    extracted = fmpq_mat(nullity, boundary)
    for j in range(nullity):
        for i in range(boundary):
            extracted[j, i] = full[lower_count+i, j]
    return row_basis(extracted)


def quotient_basis(big, small):
    stacked = fmpq_mat(big.nrows()+small.nrows(), big.ncols())
    for i in range(big.nrows()):
        for j in range(big.ncols()):
            stacked[i, j] = big[i, j]
    for i in range(small.nrows()):
        for j in range(small.ncols()):
            stacked[big.nrows()+i, j] = small[i, j]
    assert stacked.rank() == big.rank()
    reduced_small = row_basis(small)
    small_pivots = pivots(reduced_small)
    residual = fmpq_mat(big.nrows(), big.ncols())
    for i in range(big.nrows()):
        for j in range(big.ncols()):
            residual[i, j] = big[i, j]
        for row, pivot in enumerate(small_pivots):
            value = residual[i, pivot]
            if value:
                for j in range(big.ncols()):
                    residual[i, j] -= value*reduced_small[row, j]
    return row_basis(residual)


def projection(matrix, columns):
    return fmpq_mat([[matrix[i, j] for j in columns]
                     for i in range(matrix.nrows())])


def component_coordinates(s: int, n: int, b: int, boundary_labels):
    B = s*s+3*s+1
    J = B+s
    q0 = J-(n-1)-b
    d0 = 2+b
    pure = []
    top = []
    expected = {}
    for ell in range(b+1):
        pure_label = (q0+2*ell, d0+2*ell,
                      "current" if q0+2*ell == J else "old")
        if pure_label in boundary_labels:
            index = boundary_labels.index(pure_label)
            pure.append(index)
            expected[index] = 1 if ell == 0 else -3**ell
        for rprime in range(1, ell+1):
            label = (q0+2*ell+rprime, d0+2*ell+rprime,
                     "current" if q0+2*ell+rprime == J else "old")
            if label in boundary_labels:
                index = boundary_labels.index(label)
                top.append(index)
                expected[index] = -comb(ell, rprime) * \
                    3**(ell-rprime) * 2**rprime
    return pure, top, expected


def audit(s: int, n: int):
    assert 1 <= n <= s and n <= 3
    lower_count = (s*s+3*s+1)*2*(s+1)**2
    level = s-n
    matrices = []
    row_labels = None
    for m in (level, level+1):
        matrix, row_labels = page_data(s, m)
        matrices.append(normalize_source_basis(matrix, s, m))
    assert row_labels is not None
    boundary_labels = row_labels[lower_count:]
    kernels = [residual_boundary_kernel(matrix, lower_count)
               for matrix in matrices]
    shell = quotient_basis(kernels[0], kernels[1])

    B = s*s+3*s+1
    J = B+s
    ferrers_labels = ([(J-j, n+2-j, "current" if j == 0 else "old")
                       for j in range(n)]
                      + [(J-(n-1)-j, 2+j,
                          "current" if n == 1 and j == 0 else "old")
                         for j in range((n+1)//2)])
    ferrers_columns = [boundary_labels.index(label)
                       for label in ferrers_labels]
    minor = projection(shell, ferrers_columns)
    assert minor.nrows() == minor.ncols() and minor.det() != 0
    normalized = minor.inv()*shell
    triangle = row_slice(normalized, 0, n)
    half = row_slice(normalized, n, normalized.nrows())

    reports = []
    for b in range((n+1)//2):
        pure, top, expected = component_coordinates(
            s, n, b, boundary_labels)
        if top:
            triangle_top = projection(triangle, top)
            half_top = projection(row_slice(half, b, b+1), top)
            stacked = fmpq_mat(triangle_top.nrows()+1, triangle_top.ncols())
            for i in range(triangle_top.nrows()):
                for j in range(triangle_top.ncols()):
                    stacked[i, j] = triangle_top[i, j]
            for j in range(half_top.ncols()):
                stacked[triangle_top.nrows(), j] = half_top[0, j]
            absorbed = stacked.rank() == triangle_top.rank()
            triangle_top_rank = triangle_top.rank()
            augmented_top_rank = stacked.rank()
        else:
            absorbed = True
            triangle_top_rank = 0
            augmented_top_rank = 0
        reports.append({
            "b": b,
            "pure_labels": [boundary_labels[j] for j in pure],
            "top_face_labels": [boundary_labels[j] for j in top],
            "top_face_absorbed_by_Tn_projection": absorbed,
            "Tn_top_projection_rank": triangle_top_rank,
            "augmented_top_projection_rank": augmented_top_rank,
            "half_top_coefficients": [str(half[b, j]) for j in top],
            "component_coefficients": {
                str(boundary_labels[j]): str(half[b, j])
                for j in pure+top},
            "weighted_pascal_coefficients": {
                str(boundary_labels[j]): str(expected[j])
                for j in pure+top},
            "component_matches_weighted_pascal": all(
                half[b, j] == expected[j] for j in pure+top),
        })

    return {
        "s": s,
        "n": n,
        "level": level,
        "shell_dimension": shell.nrows(),
        "ferrers_labels": ferrers_labels,
        "reports": reports,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["2:1", "2:2",
                                                       "3:1", "3:2", "3:3"])
    args = parser.parse_args()
    for pair in args.pairs:
        s, n = map(int, pair.split(":"))
        print(audit(s, n), flush=True)
    print("PASS: exact-Q shell quotients were formed from actual row images; "
          "top-face absorption was tested inside the relation space")
