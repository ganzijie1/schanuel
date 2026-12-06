#!/usr/bin/env python3
"""Exact rational counterexample for the merged odd-scale row family."""

from math import comb, factorial

import sympy as sp


def rising(value, count):
    return sp.prod(value + offset for offset in range(count))


def audit():
    n_scale = 1
    h, g, length = 2, 4, 59

    def component(m, c_parameter, u):
        return sum(sp.Rational(factorial(m), factorial(m - degree))
                   * rising(c_parameter - 1, m - degree) * u ** degree
                   for degree in range(m + 1))

    def row(k, x):
        u = 1 / (1 + x)
        y = x ** length / (1 + x ** length)
        low = sum(comb(h, ell) * component(k + ell, length + 1, u)
                  for ell in range(h + 1))
        high = sum(comb(h, ell) * component(k + ell, 2 * length + 1, u)
                   for ell in range(h + 1))
        return sp.cancel((1 - y) * low + y * high)

    positive_nodes = (sp.Rational(1, 10), sp.Rational(1, 2),
                      sp.Integer(2), sp.Integer(10))
    negative_nodes = (sp.Rational(1, 10000), sp.Rational(1, 1000),
                      sp.Rational(1, 10), sp.Rational(6, 5))
    positive = sp.Matrix([[row(k, node) for node in positive_nodes]
                          for k in range(g)]).det()
    negative = sp.Matrix([[row(k, node) for node in negative_nodes]
                          for k in range(g)]).det()
    assert positive > 0 and negative < 0


if __name__ == "__main__":
    audit()
    print("Note 1935 merged-Gamma counterexample: PASS")
