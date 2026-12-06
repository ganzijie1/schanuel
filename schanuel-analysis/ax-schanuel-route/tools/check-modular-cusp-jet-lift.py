#!/usr/bin/env python3
"""Check the unitriangular modular cusp-jet lift from note 61."""

from __future__ import annotations

import argparse


def multiply(left: list[int], right: list[int], order: int) -> list[int]:
    result = [0] * order
    for i, x in enumerate(left):
        if x == 0:
            continue
        for j, y in enumerate(right[: order - i]):
            result[i + j] += x * y
    return result


def power(series: list[int], exponent: int, order: int) -> list[int]:
    result = [1] + [0] * (order - 1)
    base = series[:]
    while exponent:
        if exponent & 1:
            result = multiply(result, base, order)
        base = multiply(base, base, order)
        exponent //= 2
    return result


def sigma3(n: int) -> int:
    return sum(d**3 for d in range(1, n + 1) if n % d == 0)


def e4_series(order: int) -> list[int]:
    return [1] + [240 * sigma3(n) for n in range(1, order)]


def delta_series(order: int) -> list[int]:
    # Delta=q*product_(n>=1)(1-q^n)^24.
    product = [1] + [0] * (order - 1)
    for n in range(1, order):
        factor = [0] * order
        for k in range(25):
            degree = n * k
            if degree >= order:
                break
            coefficient = 1
            for j in range(1, k + 1):
                coefficient = coefficient * (25 - j) // j
            factor[degree] = (-1) ** k * coefficient
        product = multiply(product, factor, order)
    return [0] + product[: order - 1]


def check(b: int) -> dict[str, int]:
    e4 = e4_series(b)
    delta = delta_series(b)
    columns = []
    for v in range(b):
        form = multiply(
            power(delta, v, b),
            power(e4, 3 * (b - v), b),
            b,
        )
        assert all(form[n] == 0 for n in range(v))
        assert form[v] == 1
        columns.append(form)

    # The truncated coefficient matrix has determinant one because it is
    # upper triangular in the ordered leading exponents v=0,...,B-1.
    assert all(columns[v][n] == 0 for v in range(b) for n in range(v))
    assert all(columns[v][v] == 1 for v in range(b))
    return {
        "B": b,
        "weight": 12 * b,
        "rank": b,
        "determinant": 1,
        "largest_coefficient": max(abs(x) for column in columns for x in column),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-b", type=int, default=8)
    args = parser.parse_args()
    for b in range(1, args.max_b + 1):
        print(check(b))


if __name__ == "__main__":
    main()
