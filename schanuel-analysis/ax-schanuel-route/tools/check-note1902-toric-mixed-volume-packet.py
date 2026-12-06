#!/usr/bin/env python3
"""Exact low-dimensional checks for Note 1902's mixed-volume ledger."""

from __future__ import annotations

from fractions import Fraction


Point = tuple[int, int]


def cross(o: Point, a: Point, b: Point) -> int:
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (
        b[0] - o[0]
    )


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


def area(poly: list[Point]) -> Fraction:
    if len(poly) < 3:
        return Fraction(0)
    twice = 0
    for p, q in zip(poly, poly[1:] + poly[:1]):
        twice += p[0] * q[1] - p[1] * q[0]
    return Fraction(abs(twice), 2)


def minkowski_sum(p: list[Point], q: list[Point]) -> list[Point]:
    return convex_hull([(a[0] + b[0], a[1] + b[1]) for a in p for b in q])


def mixed_intersection(p: list[Point], q: list[Point]) -> Fraction:
    """Return 2! V(P,Q)=area(P+Q)-area(P)-area(Q)."""
    return area(minkowski_sum(p, q)) - area(p) - area(q)


def simplex(scale: int) -> list[Point]:
    return [(0, 0), (scale, 0), (0, scale)]


def check_simplex_effective_degrees() -> None:
    delta = simplex(1)
    # Surface, one divisor: D=2V(q Delta,Delta)=q and D_i=2V(Delta,Delta)=1.
    for q in range(1, 10):
        d_total = mixed_intersection(simplex(q), delta)
        d_omitted = mixed_intersection(delta, delta)
        assert d_total == q
        assert d_omitted == 1
        assert d_total / d_omitted == q

    # Zero-dimensional complete intersection: D=2V(a Delta,b Delta)=ab.
    for a, b in [(1, 1), (2, 3), (4, 7)]:
        total = mixed_intersection(simplex(a), simplex(b))
        omit_first = mixed_intersection(simplex(b), delta)
        omit_second = mixed_intersection(simplex(a), delta)
        assert total == a * b
        assert total / omit_first == a
        assert total / omit_second == b


def check_minkowski_dilation_bill() -> None:
    # Reference rectangles Q1,Q2 and coordinatewise dilations E1,E2.
    q1 = [(0, 0), (2, 0), (2, 1), (0, 1)]
    q2 = [(0, 0), (1, 0), (1, 3), (0, 3)]
    baseline = mixed_intersection(q1, q2)
    assert baseline == 7  # 2*3 + 1*1
    for e1, e2 in [(1, 4), (2, 3), (5, 2)]:
        p1 = [(e1 * x, e1 * y) for x, y in q1]
        p2 = [(e2 * x, e2 * y) for x, y in q2]
        assert mixed_intersection(p1, p2) == e1 * e2 * baseline


def check_shear_cancels_before_mixed_degree() -> None:
    for q in range(1, 12):
        # Target exponents of z1 + z2^(q+1) - z2^q.
        target = convex_hull([(1, 0), (0, q + 1), (0, q)])
        assert max(x + y for x, y in target) == q + 1

        # Pull back z1=x*y^q, z2=y, then translate by the Laurent unit y^-q.
        pulled = [(1, q), (0, q + 1), (0, q)]
        normalized = convex_hull([(x, y - q) for x, y in pulled])
        assert normalized == convex_hull([(0, 0), (1, 0), (0, 1)])
        assert mixed_intersection(normalized, simplex(1)) == 1


def main() -> None:
    check_simplex_effective_degrees()
    check_minkowski_dilation_bill()
    check_shear_cancels_before_mixed_degree()
    print("Note 1902 toric mixed-volume packet checks: PASS")


if __name__ == "__main__":
    main()

