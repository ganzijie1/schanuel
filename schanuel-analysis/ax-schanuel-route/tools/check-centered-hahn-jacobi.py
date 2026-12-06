#!/usr/bin/env python3
"""Exact verification of the centered Hahn monic recurrence."""

from __future__ import annotations

import argparse
from fractions import Fraction

import sympy as sp


X = sp.symbols("X")


def beta(N: int, n: int) -> Fraction:
    return Fraction(n * n * ((N + 1) ** 2 - n * n), 4 * (4 * n * n - 1))


def verify(L: int) -> None:
    N = 2 * L
    polynomials = [sp.Poly(1, X, domain=sp.QQ), sp.Poly(X, X, domain=sp.QQ)]
    for n in range(1, N + 1):
        next_poly = sp.Poly(
            X * polynomials[n].as_expr()
            - sp.Rational(beta(N, n).numerator, beta(N, n).denominator)
            * polynomials[n - 1].as_expr(),
            X,
            domain=sp.QQ,
        )
        polynomials.append(next_poly)

    nodes = range(-L, L + 1)
    for n in range(N + 1):
        assert polynomials[n].LC() == 1
        for m in range(n):
            inner = sum(
                polynomials[n].eval(node) * polynomials[m].eval(node)
                for node in nodes
            )
            assert inner == 0, (L, n, m, inner)

    grid_polynomial = sp.Poly(
        sp.prod(X - node for node in nodes), X, domain=sp.QQ
    )
    assert polynomials[N + 1] == grid_polynomial
    print(f"L={L}: verified degrees 0..{N + 1}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    for degree in parser.parse_args().degrees:
        verify(degree)

