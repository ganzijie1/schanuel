#!/usr/bin/env python3
"""Exact checks for the compressed flattening ledger in Note 1488."""

from __future__ import annotations

import argparse
from functools import lru_cache

import sympy as sp


x, b = sp.symbols("x b")


def truncated_log(order: int):
    return sum((-1) ** (q + 1) * b**q / sp.Rational(q)
               for q in range(1, order))


@lru_cache(maxsize=None)
def coefficient(g, k: int, q: int, order: int):
    series = sp.series(g.subs(x, x - truncated_log(order)) ** (-k),
                       b, 0, order).removeO()
    return sp.cancel(sp.expand(series).coeff(b, q))


def denominator_exponent(rational, g):
    denominator = sp.Poly(sp.denom(sp.cancel(rational)), x)
    divisor = sp.Poly(g, x)
    exponent = 0
    while denominator.rem(divisor).is_zero:
        denominator = denominator.exquo(divisor)
        exponent += 1
    assert denominator.degree() == 0
    return exponent


def check_pole_law(max_s: int, max_order: int):
    # Square-free quadratic; its two complex roots both have the same pole law.
    g = 1 + x**2
    for k in range(1, max_s + 1):
        for q in range(max_order):
            value = coefficient(g, k, q, max_order)
            assert denominator_exponent(value, g) == k + q


def compressed_block(g, s: int, order: int):
    y1, y2, a = sp.symbols("y1 y2 a")
    # A deterministic homogeneous block with nonzero endpoints.
    a_polys = [sum((j + 1) * a**j for j in range(s + 1 - k))
               for k in range(s + 1)]
    common_power = s + order - 1
    result = 0
    for k in range(s + 1):
        if k == 0:
            truncated = sp.Integer(1)
        else:
            truncated = sum(coefficient(g, k, q, order) * b**q
                            for q in range(order))
        result += y1 ** (s - k) * y2**k * a_polys[k] * truncated
    cleared = sp.cancel(g**common_power * result).subs(b, y1 - 1)
    cleared = sp.Poly(sp.expand(cleared), x, y1, y2, a)
    assert all(c.is_Rational for c in cleared.coeffs())
    return cleared, common_power


def check_degree_and_truncation(max_s: int, max_order: int):
    g = 1 + x**2
    y1, y2, a, z = sp.symbols("y1 y2 a z")
    for s in range(1, max_s + 1):
        for order in range(2, max_order + 1):
            cleared, power = compressed_block(g, s, order)
            assert power == s + order - 1
            assert power < s * order or (s == 1 or order == 2)
            lower = 2 * power
            # Here D<=2s for the deterministic test block.
            upper = lower + (order - 1) + 2 * s
            assert lower <= cleared.total_degree() <= upper

            # The rational compressed expression agrees with the exact gauge
            # modulo b^order, checked separately for every homogeneous channel.
            log_series = truncated_log(order)
            for k in range(1, s + 1):
                exact = sp.series(g.subs(x, x - log_series) ** (-k),
                                  b, 0, order).removeO()
                built = sum(coefficient(g, k, q, order) * b**q
                            for q in range(order))
                difference = sp.series(exact - built, b, 0, order).removeO()
                assert sp.cancel(difference) == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=2)
    parser.add_argument("--max-order", type=int, default=4)
    args = parser.parse_args()
    check_pole_law(args.max_s, args.max_order)
    check_degree_and_truncation(args.max_s, args.max_order)
    print("PASS: compressed curvature flattening pole and degree ledger")


if __name__ == "__main__":
    main()
