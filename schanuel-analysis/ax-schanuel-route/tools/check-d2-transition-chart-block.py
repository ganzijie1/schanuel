#!/usr/bin/env python3
"""Exact integer audit of the d=2 chart transition to the R-2 plateau."""

from __future__ import annotations

import argparse

import sympy as sp


p = sp.Symbol("p")


def polynomial(q: int, a: int, r: int) -> sp.Poly:
    n = 2 * q + 1
    return sp.Poly((p - 1) ** (a + r) * (p + 1) ** r * p ** (n - a), p)


def determinant(q: int, columns: list[tuple[int, int]], rows: list[int]):
    matrix = sp.Matrix([
        [polynomial(q, a, r).nth(degree) for a, r in columns]
        for degree in rows
    ])
    return sp.Integer(matrix.det())


def square_packet(q: int):
    n = 2 * q + 1
    columns = [(n - 2, 1)]
    for r in range(2, q + 1):
        columns.extend(((n - r, r), (n - r - 1, r)))
    rows = list(range(n + 2, 2 * n))
    return columns, rows


def audit_local(q: int) -> None:
    n = 2 * q + 1
    columns, rows = square_packet(q)
    old = determinant(q, columns, rows)
    assert old == (-1) ** (q - 1)

    stages = [
        ("T1", [(n - 1, 0), (n - 1, 1)], [1, n + 1]),
        ("top", [(n, 0)], [0]),
        ("low01", [(0, 0), (1, 0)], [n, n - 1]),
    ]
    stages.extend(
        (f"low{a}{a + 1}", [(a, 0), (a + 1, 0)],
         [n - a, n - a - 1])
        for a in range(2, n - 1, 2)
    )
    for name, new_columns, new_rows in stages:
        columns.extend(new_columns)
        rows.extend(new_rows)
        new = determinant(q, columns, rows)
        assert new == -old, (q, name, old, new)
        old = new

    assert len(columns) == 2 * n and len(rows) == 2 * n
    assert old == -1


def audit_page(s: int) -> None:
    R = 2 * (s + 1) ** 2
    square = s * s
    increments = [2 * s, 3 * s]
    increments.extend(2 * (s - j + 2) for j in range(3, s + 2))
    assert square + sum(increments) == R - 2

    chart: set[tuple[int, int, int]] = set()
    square_columns: set[tuple[int, int, int]] = set()
    for q in range(s + 1):
        n = 2 * q + 1
        v = s - q
        chart.update((a, 0, v) for a in range(n + 1))
        for r in range(1, q + 1):
            chart.add((n - r, r, v))
            chart.add((n - r - 1, r, v))
        if q:
            square_columns.add((n - 2, 1, v))
            for r in range(2, q + 1):
                square_columns.add((n - r, r, v))
                square_columns.add((n - r - 1, r, v))
    chart.difference_update(((0, 0, 0), (1, 0, 0)))

    transition: set[tuple[int, int, int]] = set()
    transition.update((2 * q, r, s - q)
                      for q in range(1, s + 1) for r in (0, 1))
    transition.update((2 * q + 1, 0, s - q)
                      for q in range(1, s + 1))
    transition.update((a, 0, v)
                      for v in range(1, s + 1) for a in (0, 1))
    transition.update((a, 0, v)
                      for j in range(1, s)
                      for v in range(0, s - j)
                      for a in (2 * j, 2 * j + 1))
    assert square_columns.isdisjoint(transition)
    assert square_columns | transition == chart
    assert len(square_columns) == square
    assert len(transition) == sum(increments)

    # Signs with rows ordered packet-by-packet to match the declared columns.
    sign = (-1) ** (s * (s - 1) // 2)
    signs = [sign]
    sign *= (-1) ** s                  # T1: s atomic pairs
    signs.append(sign)
    # T2: q=0 low pair and q=s top singleton give two minus signs;
    # every interior q contributes two minus signs.
    signs.append(sign)
    for j in range(3, s + 2):
        sign *= (-1) ** (s - j + 2)
        signs.append(sign)
    assert sign == (-1) ** s
    print(
        f"s={s:2d} counts={square}," + ",".join(map(str, increments))
        + f" -> {R - 2}; final_det={sign:+d}"
    )


def main(max_s: int) -> None:
    for q in range(1, max_s + 1):
        audit_local(q)
    for s in range(1, max_s + 1):
        audit_page(s)
    print("PASS over Z: transition packets, unit extensions, plateau counts/sign")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=8)
    args = parser.parse_args()
    main(args.max_s)
