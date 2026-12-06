#!/usr/bin/env python3
"""Audit the consecutive low-degree flag in every aligned lambda slice."""

from __future__ import annotations

import argparse
from collections import defaultdict

from flint import nmod_mat


def multiply(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def power(base, exponent):
    out = [1]
    for _ in range(exponent):
        out = multiply(out, base)
    return out


def shifted(poly, amount):
    return [0] * amount + poly


def bareiss_det(values):
    matrix = [row[:] for row in values]
    size = len(matrix)
    sign = 1
    previous = 1
    for k in range(size - 1):
        if matrix[k][k] == 0:
            swap = next(i for i in range(k + 1, size) if matrix[i][k])
            matrix[k], matrix[swap] = matrix[swap], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                matrix[i][j] = ((matrix[i][j] * pivot
                                 - matrix[i][k] * matrix[k][j]) // previous)
        previous = pivot
    return sign * matrix[-1][-1] if size else 1


def slices(s, U):
    D = 2 * s + 1
    groups = defaultdict(list)
    for p in range(s):
        left = p + 2 - D
        groups[left].append((p, "odd"))
        for lam in range(left + 1, left + U + 1):
            groups[lam].append((p, "even"))
            groups[lam].append((p, "odd"))
        groups[left + U + 1].append((p, "right"))
    return groups


def audit(s, prime, detail=False):
    L = (2 * s * s - s + 3) // 2
    U = L - 1
    groups = slices(s, U)
    Y = [2, 3, 1]
    determinant_residues = []
    exact_determinants = []
    maximum_slice = 0
    slice_reports = []
    for lam, labels in groups.items():
        columns = []
        for p, kind in labels:
            poly = power(Y, p)
            if kind == "odd":
                poly = shifted(poly, 1)
            elif kind == "right":
                poly = multiply([1, 1], poly)
            columns.append(poly)
        minimum_degree = min(next(i for i, value in enumerate(poly) if value)
                             for poly in columns)
        size = len(columns)
        matrix = nmod_mat(size, size, prime)
        integer_matrix = [[0] * size for _ in range(size)]
        for i in range(size):
            degree = minimum_degree + i
            for j, poly in enumerate(columns):
                if degree < len(poly):
                    matrix[i, j] = poly[degree]
                    integer_matrix[i][j] = poly[degree]
        determinant = int(matrix.det())
        assert determinant
        determinant_residues.append(determinant)
        exact_det = bareiss_det(integer_matrix)
        exact_determinants.append(exact_det)
        if detail:
            slice_reports.append((lam, minimum_degree, size, labels, exact_det))
        maximum_slice = max(maximum_slice, size)
    report = {"s": s, "lambda_slices": len(groups),
            "maximum_slice_width": maximum_slice,
            "all_consecutive_low_flags_nonzero": True,
            "exact_determinants": sorted(set(exact_determinants)),
            "determinant_residues": sorted(set(determinant_residues))}
    if detail:
        report["slices"] = slice_reports
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--prime", type=int, default=1000003)
    parser.add_argument("--detail", action="store_true")
    args = parser.parse_args()
    for order in args.s:
        print(audit(order, args.prime, args.detail), flush=True)
