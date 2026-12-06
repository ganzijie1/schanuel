#!/usr/bin/env python3
"""Exact sign/zero scans and spectral recurrences for centered-Hahn jets."""

from __future__ import annotations

import argparse
import itertools
import math

import sympy as sp


def beta(N: int, n: int):
    return sp.Rational(n * n * ((N + 1) ** 2 - n * n), 4 * (4 * n * n - 1))


def monic_values(N: int):
    nodes = [sp.Rational(2 * x - N, 2) for x in range(N + 1)]
    values = [[sp.Integer(1) for _node in nodes], nodes]
    for n in range(1, N + 1):
        values.append(
            [
                nodes[index] * values[n][index] - beta(N, n) * values[n - 1][index]
                for index in range(N + 1)
            ]
        )
    return nodes, values


def jet_matrix(N: int):
    nodes, values = monic_values(N)
    matrix = sp.zeros(N + 1, N + 1)
    for degree in range(N + 1):
        leading = sum(
            values[degree][index] * nodes[index] ** degree
            for index in range(N + 1)
        ) / math.factorial(degree)
        for jet in range(N + 1):
            coefficient = sum(
                values[degree][index] * nodes[index] ** (degree + 2 * jet)
                for index in range(N + 1)
            ) / math.factorial(degree + 2 * jet)
            matrix[jet, degree] = sp.cancel(coefficient / leading)
    return matrix


def check_contiguous_recurrence(N: int):
    """Verify the differential-contiguous identity from note 118 exactly."""
    matrix = jet_matrix(N)
    for degree in range(N + 1):
        alpha = (
            beta(N, degree + 1) / (degree + 1) if degree < N else sp.Integer(0)
        )
        for jet in range(N + 1):
            left = (
                degree * matrix[jet, degree - 1]
                if degree > 0
                else sp.Integer(0)
            )
            right = (degree + 2 * jet) * matrix[jet, degree]
            if jet > 0 and degree < N:
                right -= alpha * matrix[jet - 1, degree + 1]
            assert sp.cancel(left - right) == 0, (N, degree, jet, left, right)
    return True


def analyze(L: int, all_subsets: bool, all_minors: bool):
    N = 2 * L
    matrix = jet_matrix(N)
    signs = {}
    zeros = []
    for size in range(1, N + 2):
        for start in range(N + 2 - size):
            determinant = sp.factor(matrix[:size, start : start + size].det(method="domain-ge"))
            sign = int(sp.sign(determinant))
            signs[sign] = signs.get(sign, 0) + 1
            if not determinant:
                zeros.append((start, size))
    full = sp.factor(matrix.det(method="domain-ge"))
    result = {
        "degree": L,
        "N": N,
        "minor_count": sum(signs.values()),
        "sign_counts": signs,
        "zero_minors": zeros,
        "full_determinant": full,
    }
    if all_subsets:
        subset_signs = {}
        subset_zeros = []
        for size in range(1, N + 2):
            expected_sign = -1 if (size * (size - 1) // 2) % 2 else 1
            for columns in itertools.combinations(range(N + 1), size):
                determinant = matrix[:size, list(columns)].det(method="domain-ge")
                sign = int(sp.sign(determinant))
                subset_signs[sign] = subset_signs.get(sign, 0) + 1
                if sign != expected_sign:
                    subset_zeros.append((size, columns, sign))
        result["all_subset_sign_counts"] = subset_signs
        result["all_subset_exceptions"] = subset_zeros[:20]
        result["all_subset_exception_count"] = len(subset_zeros)
    if all_minors:
        minor_signs = {}
        minor_exceptions = []
        total = 0
        for size in range(1, N + 2):
            expected_sign = -1 if (size * (size - 1) // 2) % 2 else 1
            for row_indices in itertools.combinations(range(N + 1), size):
                for column_indices in itertools.combinations(range(N + 1), size):
                    determinant = matrix[list(row_indices), list(column_indices)].det(
                        method="domain-ge"
                    )
                    sign = int(sp.sign(determinant))
                    minor_signs[sign] = minor_signs.get(sign, 0) + 1
                    total += 1
                    if sign != expected_sign:
                        minor_exceptions.append((row_indices, column_indices, sign))
        result["all_minor_count"] = total
        result["all_minor_sign_counts"] = minor_signs
        result["all_minor_exceptions"] = minor_exceptions[:20]
        result["all_minor_exception_count"] = len(minor_exceptions)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    parser.add_argument("--all-subsets", action="store_true")
    parser.add_argument("--all-minors", action="store_true")
    parser.add_argument("--check-contiguous", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        if args.check_contiguous:
            check_contiguous_recurrence(2 * degree)
            print(f"L={degree}: contiguous recurrence verified", flush=True)
        print(analyze(degree, args.all_subsets, args.all_minors), flush=True)
