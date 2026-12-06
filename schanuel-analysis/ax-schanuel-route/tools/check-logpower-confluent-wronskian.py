#!/usr/bin/env python3
"""Exact audit of the Ferrers log-power confluent Wronskian."""

from __future__ import annotations

import argparse
from math import comb, factorial

from flint import fmpz_mat


def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k + 1)) // factorial(k)


def audit(degrees):
    assert all(degrees[i] >= degrees[i + 1]
               for i in range(len(degrees) - 1))
    columns = [(ell, u) for ell, degree in enumerate(degrees)
               for u in range(degree + 1)]
    order = len(columns)
    matrix = fmpz_mat(order, order)
    for row in range(order):
        for column, (ell, u) in enumerate(columns):
            if row >= ell:
                matrix[row, column] = (
                    factorial(row) // factorial(row - ell)
                    * factorial(u) * stirling2(row - ell, u)
                )
    determinant = int(matrix.det())

    maximum = max(degrees, default=-1)
    multiplicities = [sum(node <= degree for degree in degrees)
                      for node in range(maximum + 1)]
    predicted = 1
    for multiplicity in multiplicities:
        for ell in range(multiplicity):
            predicted *= factorial(ell)
    for left in range(maximum + 1):
        for right in range(left + 1, maximum + 1):
            predicted *= (right - left) ** (
                multiplicities[left] * multiplicities[right])
    assert abs(determinant) == predicted
    return {
        "degrees": degrees,
        "order": order,
        "multiplicities": multiplicities,
        "determinant_sign": 1 if determinant > 0 else -1,
        "determinant_bits": abs(determinant).bit_length(),
        "formula_verified": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("profiles", nargs="*", default=[
        "8,5,3", "10,7,4", "12,8,8,2"])
    args = parser.parse_args()
    for profile in args.profiles:
        degrees = [int(value) for value in profile.split(",")]
        print(audit(degrees))
    print("PASS: every Ferrers log-power Wronskian equals its confluent "
          "Vandermonde product up to sign")
