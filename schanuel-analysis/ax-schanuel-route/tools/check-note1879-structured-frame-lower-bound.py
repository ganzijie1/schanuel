#!/usr/bin/env python3
"""Exact ledgers for Note 1879; no transcendence theorem is claimed."""

from fractions import Fraction

import sympy as sp


def vandermonde(nodes: list[sp.Symbol]) -> sp.Expr:
    out = sp.Integer(1)
    for a in range(len(nodes)):
        for b in range(a + 1, len(nodes)):
            out *= nodes[b] - nodes[a]
    return sp.expand(out)


def check_arbitrary_centres() -> None:
    nodes = list(sp.symbols("w0:4"))
    delta = vandermonde(nodes)
    for exponents in ([0, 2, 5, 7], [1, 3, 4, 8], [0, 1, 4, 9]):
        matrix = sp.Matrix([[node**q for node in nodes] for q in exponents])
        quotient = sp.cancel(matrix.det() / delta)
        assert sp.denom(quotient) == 1
        for a in range(len(nodes) - 1):
            swapped = quotient.xreplace({nodes[a]: nodes[a + 1], nodes[a + 1]: nodes[a]})
            assert sp.expand(swapped - quotient) == 0


def check_finite_difference_rows() -> None:
    nodes = list(sp.symbols("x0:4"))
    z = sp.symbols("z")
    packets = [
        [sp.Integer(1), z**2, z*(z-1), z**3*(z-1)**2],
        [z, (z-1)**2, z**2*(z-1), z**4],
    ]
    delta = vandermonde(nodes)
    for polynomials in packets:
        matrix = sp.Matrix([[p.subs(z, node) for node in nodes] for p in polynomials])
        quotient = sp.cancel(matrix.det() / delta)
        assert sp.denom(quotient) == 1


def check_newton_and_trace() -> None:
    nodes = [sp.Rational(2), sp.Rational(3), sp.Rational(5), sp.Rational(11)]
    m = len(nodes)
    values = sp.zeros(m)
    for row, node in enumerate(nodes):
        for col in range(m):
            value = sp.Integer(1)
            for earlier in range(col):
                value *= node - nodes[earlier]
            values[row, col] = value
    delta = sp.Integer(1)
    for a in range(m):
        for b in range(a + 1, m):
            delta *= nodes[b] - nodes[a]
    assert values.det() == delta

    v = sp.Matrix([[node**q for node in nodes] for q in range(m)])
    gram = v * v.T
    assert gram.det() == delta**2


def balanced_v0(r: int) -> int:
    return r * (3*r**5 + 15*r**4 - 5*r**3 - 55*r**2 + 122*r + 40) // 120


def direct_v0(r: int) -> int:
    counts = [r - i + 1 for i in range(r)]
    return sum(
        n * (n - 1) // 2 * (r*i + 1)
        + r*i*n*sum(counts[i + 1:])
        for i, n in enumerate(counts)
    )


def check_smith_averaging() -> None:
    for r in range(1, 80):
        valuation = direct_v0(r)
        assert valuation == balanced_v0(r)
        m = r * (r + 3) // 2
        largest_lower = (valuation + m - 1) // m
        assert largest_lower * m >= valuation
    ratios = []
    for r in (40, 80, 160, 320):
        m = r * (r + 3) // 2
        ratios.append(Fraction(balanced_v0(r), m*r**4))
    assert abs(float(ratios[-1]) - 1/20) < 0.002


def main() -> None:
    check_arbitrary_centres()
    check_finite_difference_rows()
    check_newton_and_trace()
    check_smith_averaging()
    print("Note 1879 structured orbit-frame lower-bound ledgers: PASS")


if __name__ == "__main__":
    main()
