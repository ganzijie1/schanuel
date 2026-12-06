#!/usr/bin/env python3
"""Span of the rho^0 kernel after the Cartier coordinate S=1-H(U)."""

from __future__ import annotations

import argparse
import importlib.util
import math
from collections import defaultdict
from pathlib import Path

from flint import nmod_mat


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_N = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_N)


def blocks(L: int):
    result = defaultdict(list)
    for e, r, k, ell in _N.columns(L):
        i0 = L + r + e + 2 * k
        j0 = L + r - e + 2 * ell
        i_residue = i0 % 4
        j_residue = j0 % 4
        p = (i0 - i_residue) // 4
        q = (j0 - j_residue) // 4
        result[(i_residue, j_residue)].append((p, q, k - 3 * p, ell - 3 * q))
    return result


def convex_hull(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points

    def cross(origin, first, second):
        return (first[0] - origin[0]) * (second[1] - origin[1]) - (
            first[1] - origin[1]
        ) * (second[0] - origin[0])

    lower = []
    for point in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    upper = []
    for point in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return lower[:-1] + upper[:-1]


def block_rank(columns, pivots: bool = False):
    minimum_first = min(alpha for _p, _q, alpha, _beta in columns)
    minimum_second = min(beta for _p, _q, _alpha, beta in columns)
    normalized = [
        (p, q, alpha - minimum_first, beta - minimum_second)
        for p, q, alpha, beta in columns
    ]
    support_corners = []
    for p, q, alpha, beta in normalized:
        support_corners.extend(
            [(p, q), (p + alpha, q), (p, q + beta), (p + alpha, q + beta)]
        )
    maximum_first = max(p + alpha for p, _q, alpha, _beta in normalized)
    maximum_second = max(q + beta for _p, q, _alpha, beta in normalized)
    width = maximum_second + 1
    matrix = nmod_mat((maximum_first + 1) * width, len(columns), 3)
    for column, (p, q, alpha, beta) in enumerate(normalized):
        for first in range(alpha + 1):
            first_coefficient = math.comb(alpha, first) * (-1) ** first
            if first_coefficient % 3 == 0:
                continue
            for second in range(beta + 1):
                coefficient = first_coefficient * math.comb(beta, second) * (-1) ** second
                if coefficient % 3:
                    row = (p + first) * width + q + second
                    matrix[row, column] = coefficient % 3
    rank = matrix.rank()
    pivot_profile = None
    if pivots:
        reduced, reduced_rank = matrix.transpose().rref()
        assert reduced_rank == rank
        pivot_rows = []
        for row in range(reduced_rank):
            pivot = next(column for column in range(reduced.ncols()) if reduced[row, column])
            pivot_rows.append(divmod(pivot, width))
        by_first = defaultdict(list)
        for first, second in pivot_rows:
            by_first[first].append(second)
        pivot_profile = {
            first: {
                "minimum": min(seconds),
                "maximum": max(seconds),
                "count": len(seconds),
                "holes": [
                    second
                    for second in range(min(seconds), max(seconds) + 1)
                    if second not in set(seconds)
                ],
            }
            for first, seconds in sorted(by_first.items())
        }
        pivot_profile = {
            "vertical_sections": pivot_profile,
            "convex_hull": convex_hull(pivot_rows),
            "support_convex_hull": convex_hull(support_corners),
            "pivot_hull_equals_support_hull": convex_hull(pivot_rows)
            == convex_hull(support_corners),
            "all_vertical_sections_are_intervals": all(
                not data["holes"] for data in pivot_profile.values()
            ),
        }
    return rank, matrix.nrows(), matrix.ncols(), pivot_profile


def profile(L: int, pivots: bool = False, hulls_only: bool = False):
    selected_by_residue = defaultdict(set)
    selected_rows, _data = _N.selected_rows(L)
    for q, n in selected_rows:
        first = L + q + n
        second = L + q - n
        selected_by_residue[(first % 4, second % 4)].add(
            ((first - first % 4) // 4, (second - second % 4) // 4)
        )
    data = []
    for residue, columns in sorted(blocks(L).items()):
        rank, rows, count, pivot_profile = block_rank(columns, pivots or hulls_only)
        coverage = None
        if pivots or hulls_only:
            pivot_points = {
                (first, second)
                for first, section in pivot_profile["vertical_sections"].items()
                for second in range(section["minimum"], section["maximum"] + 1)
                if second not in section["holes"]
            }
            missing = sorted(pivot_points - selected_by_residue[residue])
            coverage = {
                "selected_row_count": len(selected_by_residue[residue]),
                "pivot_points_covered": len(pivot_points) - len(missing),
                "pivot_point_count": len(pivot_points),
                "missing_pivot_points": missing,
            }
        if hulls_only:
            pivot_profile = {
                "convex_hull": pivot_profile["convex_hull"],
                "support_convex_hull": pivot_profile["support_convex_hull"],
                "pivot_hull_equals_support_hull": pivot_profile[
                    "pivot_hull_equals_support_hull"
                ],
                "all_vertical_sections_are_intervals": pivot_profile[
                    "all_vertical_sections_are_intervals"
                ],
            }
        data.append(
            {
                "residue": residue,
                "columns": count,
                "polynomial_rows": rows,
                "rank": rank,
                **({"terminal_coverage": coverage} if coverage is not None else {}),
                **({"pivot_profile": pivot_profile} if pivots or hulls_only else {}),
            }
        )
    return {"L": L, "blocks": data, "total_rational_span_rank": sum(x["rank"] for x in data)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--pivots", action="store_true")
    parser.add_argument("--hulls", action="store_true")
    args = parser.parse_args()
    for degree in args.degrees:
        print(profile(degree, args.pivots, args.hulls), flush=True)
