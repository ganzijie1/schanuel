#!/usr/bin/env python3
"""Checks for Note 1639's mixed-area/lattice-column ledger."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import gcd


Point = tuple[int, int]


def cross(o: Point, a: Point, b: Point) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points: list[Point]) -> list[Point]:
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts
    lower: list[Point] = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list[Point] = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def twice_area(poly: list[Point]) -> int:
    if len(poly) < 3:
        return 0
    return abs(
        sum(
            poly[i][0] * poly[(i + 1) % len(poly)][1]
            - poly[i][1] * poly[(i + 1) % len(poly)][0]
            for i in range(len(poly))
        )
    )


def area(poly: list[Point]) -> Fraction:
    return Fraction(twice_area(poly), 2)


def boundary_points(poly: list[Point]) -> int:
    if len(poly) < 2:
        return len(poly)
    if len(poly) == 2:
        dx = abs(poly[1][0] - poly[0][0])
        dy = abs(poly[1][1] - poly[0][1])
        return gcd(dx, dy) + 1
    return sum(
        gcd(
            abs(poly[(i + 1) % len(poly)][0] - poly[i][0]),
            abs(poly[(i + 1) % len(poly)][1] - poly[i][1]),
        )
        for i in range(len(poly))
    )


def lattice_points_by_pick(poly: list[Point]) -> Fraction:
    assert len(poly) >= 3 and twice_area(poly) > 0
    return area(poly) + Fraction(boundary_points(poly), 2) + 1


def minkowski_sum(p: list[Point], q: list[Point]) -> list[Point]:
    return convex_hull([(x1 + x2, y1 + y2) for x1, y1 in p for x2, y2 in q])


def mixed_area(p: list[Point], q: list[Point]) -> Fraction:
    return area(minkowski_sum(p, q)) - area(p) - area(q)


def check_rectangular_normalization() -> None:
    for p in range(1, 5):
        for q in range(1, 5):
            P = [(0, 0), (p, 0), (p, q), (0, q)]
            for a in range(1, 6):
                for b in range(1, 6):
                    A = [(0, 0), (a, 0), (a, b), (0, b)]
                    M = mixed_area(P, A)
                    assert M == p * b + q * a
                    assert M * M - 4 * area(P) * area(A) == (p * b - q * a) ** 2


def check_small_polygon_family() -> None:
    P = convex_hull([(0, 0), (2, 0), (0, 1)])
    q = area(P)
    grid = [(x, y) for x in range(3) for y in range(3)]
    checked = 0
    for size in range(3, 6):
        for cloud in combinations(grid, size):
            A = convex_hull(list(cloud))
            if len(A) < 3 or twice_area(A) == 0:
                continue
            M = mixed_area(P, A)
            assert M.denominator == 1
            assert M * M >= 4 * q * area(A)
            B = boundary_points(A)
            assert B <= 2 * area(A) + 2
            N = lattice_points_by_pick(A)
            assert N <= M * M / (2 * q) + 2
            checked += 1
    assert checked > 100


def check_segment_auxiliaries_for_full_polygon() -> None:
    P = convex_hull([(0, 0), (2, 0), (0, 1)])
    for vx, vy in [(1, 0), (0, 1), (1, 1), (2, 1), (1, -2)]:
        g = gcd(abs(vx), abs(vy))
        vx, vy = vx // g, vy // g
        for ell in range(1, 8):
            A = [(0, 0), (ell * vx, ell * vy)]
            M = mixed_area(P, A)
            assert M.denominator == 1 and M >= ell
            assert boundary_points(A) == ell + 1
            assert boundary_points(A) <= M + 1


def check_segment_relation_counterexample() -> None:
    P = [(0, 0), (1, 0)]
    for n in range(1, 30):
        A = [(0, 0), (n, 0), (n, 1), (0, 1)]
        assert mixed_area(P, A) == 1
        assert lattice_points_by_pick(A) == 2 * (n + 1)


if __name__ == "__main__":
    check_rectangular_normalization()
    check_small_polygon_family()
    check_segment_auxiliaries_for_full_polygon()
    check_segment_relation_counterexample()
    print("PASS: mixed-area column bound and segment-polygon exception")

