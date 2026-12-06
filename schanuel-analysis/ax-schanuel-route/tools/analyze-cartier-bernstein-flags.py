#!/usr/bin/env python3
"""One-variable cumulative Bernstein flags behind the Cartier polygons."""

from __future__ import annotations

import argparse
import math

from flint import nmod_mat


def fibre_parameters(L: int, residue: int):
    raw = []
    for d in range(residue % 2, 2 * L + 1, 2):
        epsilon = ((residue - d) % 4) // 2
        assert epsilon in (0, 1)
        p0 = (d + 2 * epsilon - residue) // 4
        maximum_j = L - epsilon
        for j in range(maximum_j + 1):
            p = p0 + j
            alpha = epsilon - 3 * p0 - j
            raw.append((d, p, alpha))
    minimum_alpha = min(alpha for _d, _p, alpha in raw)
    result = {}
    for d in range(residue % 2, 2 * L + 1, 2):
        columns = [(p, alpha - minimum_alpha) for dd, p, alpha in raw if dd == d]
        result[d] = columns
    return result


def coefficient_matrix(columns, maximum_degree):
    matrix = nmod_mat(maximum_degree + 1, len(columns), 3)
    for column, (p, exponent) in enumerate(columns):
        for shift in range(exponent + 1):
            coefficient = math.comb(exponent, shift) * (-1) ** shift
            if coefficient % 3:
                matrix[p + shift, column] = coefficient % 3
    return matrix


def pivots(matrix):
    reduced, rank = matrix.transpose().rref()
    result = []
    for row in range(rank):
        result.append(next(column for column in range(reduced.ncols()) if reduced[row, column]))
    return result


def profile(L: int, residue: int):
    fibres = fibre_parameters(L, residue)
    maximum_degree = max(p + exponent for columns in fibres.values() for p, exponent in columns)
    cumulative = []
    result = []
    for d in sorted(fibres, reverse=True):
        cumulative.extend(fibres[d])
        pivot_degrees = pivots(coefficient_matrix(cumulative, maximum_degree))
        result.append(
            {
                "threshold": d,
                "fibre_size": len(fibres[d]),
                "cumulative_rank": len(pivot_degrees),
                "pivot_minimum": min(pivot_degrees),
                "pivot_maximum": max(pivot_degrees),
                "pivot_holes": [
                    degree
                    for degree in range(min(pivot_degrees), max(pivot_degrees) + 1)
                    if degree not in set(pivot_degrees)
                ],
            }
        )
    return {"L": L, "residue": residue, "maximum_degree": maximum_degree, "flag": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[4])
    args = parser.parse_args()
    for degree in args.degrees:
        for residue in range(4):
            print(profile(degree, residue), flush=True)
