#!/usr/bin/env python3
"""Exact representative audit of Note 1930's last-particle elimination."""

from math import comb, factorial

import sympy as sp


def rising(x, count):
    return sp.prod(x + j for j in range(count))


def audit():
    for n_scale in (1, 2):
        h, g, length, s = 2 * n_scale, 4 * n_scale, 59 * n_scale, 7 * n_scale

        def row_value(k, r):
            x = r + length
            return sum(comb(h, ell) * rising(x, k + ell)
                       for ell in range(h + 1))

        prefixes = [
            tuple(range(1, g)),
            tuple(range(length - 2 * g + 2, length - g + 1)),
        ]
        for prefix in prefixes:
            amplitudes = []
            for r in range(prefix[-1] + 1, length + 1):
                nodes = prefix + (r,)
                row_det = sp.Matrix([[row_value(k, node) for node in nodes]
                                     for k in range(g)]).det()
                vandermonde = sp.prod(nodes[j] - nodes[i]
                                      for i in range(g) for j in range(i + 1, g))
                weights = sp.prod(sp.Rational(factorial(node + s), node + length)
                                  for node in nodes)
                amplitudes.append(row_det * vandermonde * weights)
            assert all(left < right for left, right in zip(amplitudes, amplitudes[1:]))
            reverse_sum = sum((-1) ** (length - r) * amplitude
                              for r, amplitude in zip(
                                  range(prefix[-1] + 1, length + 1), amplitudes))
            assert reverse_sum > 0
            if len(amplitudes) >= 2:
                assert reverse_sum >= amplitudes[-1] - amplitudes[-2]
                assert amplitudes[-1] > (7 * n_scale + 1) * amplitudes[-2]


if __name__ == "__main__":
    audit()
    print("Note 1930 last-particle elimination: PASS")
