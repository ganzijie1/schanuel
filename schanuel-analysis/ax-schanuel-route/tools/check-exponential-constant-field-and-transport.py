#!/usr/bin/env python3
"""Exact checks for Note 1485.

The proof of the rational-constant-field theorem is symbolic and all-order;
these computations independently check its finite Laurent boxes and the
quantitative substitution identities used in the interface audit.
"""

from __future__ import annotations

import argparse
import math

import sympy as sp


def one_pair_eigenspaces(x_degree: int, y_radius: int) -> None:
    x, y = sp.symbols("x y")
    basis = [x**a * y**j for j in range(-y_radius, y_radius + 1)
             for a in range(x_degree + 1)]

    def delta(f):
        return sp.diff(f, x) + y * sp.diff(f, y)

    for c in range(-y_radius - 1, y_radius + 2):
        columns = []
        for b in basis:
            q = sp.expand(delta(b) - c * b)
            columns.append([
                sp.expand(q).coeff(x, a).coeff(y, j)
                for j in range(-y_radius, y_radius + 1)
                for a in range(x_degree + 1)
            ])
        mat = sp.Matrix(columns).T
        nullity = len(mat.nullspace())
        expected = 1 if -y_radius <= c <= y_radius else 0
        assert nullity == expected, (c, nullity, expected)


def two_pair_joint_kernel(x_degree: int, y_radius: int) -> None:
    # The tensor-box joint kernel must be the constants.  Build the two
    # derivation matrices as Kronecker sums over one-pair monomial boxes.
    x, y = sp.symbols("x y")
    basis = [x**a * y**j for j in range(-y_radius, y_radius + 1)
             for a in range(x_degree + 1)]
    index = {(a, j): q for q, (j, a) in enumerate(
        ( (j, a) for j in range(-y_radius, y_radius + 1)
          for a in range(x_degree + 1) ))}
    size = len(basis)
    d = sp.zeros(size)
    for col, b in enumerate(basis):
        q = sp.diff(b, x) + y * sp.diff(b, y)
        for j in range(-y_radius, y_radius + 1):
            for a in range(x_degree + 1):
                coeff = sp.expand(q).coeff(x, a).coeff(y, j)
                if coeff:
                    d[index[(a, j)], col] = coeff
    eye = sp.eye(size)
    d1 = sp.kronecker_product(d, eye)
    d2 = sp.kronecker_product(eye, d)
    stacked = d1.col_join(d2)
    assert len(stacked.nullspace()) == 1


def truncated_invariant(max_order: int) -> None:
    x, y = sp.symbols("x y")
    for n in range(max_order + 1):
        e = sum((-x) ** r / sp.factorial(r) for r in range(n + 1))
        lhs = sp.expand(sp.diff(y * e, x) + y * sp.diff(y * e, y))
        rhs = sp.Rational((-1) ** n, math.factorial(n)) * x**n * y
        assert sp.expand(lhs - rhs) == 0


def composition_ledger(max_degree: int) -> None:
    z1, z2, x = sp.symbols("z1 z2 x")
    g1 = 1 + 2 * x + 3 * x**2
    g2 = -1 + x**3
    b = max(sum(abs(int(c)) for c in sp.Poly(g, x).all_coeffs())
            for g in (g1, g2))
    for d in range(1, max_degree + 1):
        f = sum((r + 1) * z1**r * z2 ** (d - r) for r in range(d + 1))
        composed = sp.Poly(sp.expand(f.subs({z1: g1, z2: g2})), x)
        f_norm = sum(abs(int(c)) for c in sp.Poly(f, z1, z2).coeffs())
        out_norm = sum(abs(int(c)) for c in composed.all_coeffs())
        assert composed.degree() <= 3 * d
        assert out_norm <= f_norm * b**d


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--x-degree", type=int, default=5)
    parser.add_argument("--y-radius", type=int, default=3)
    parser.add_argument("--order", type=int, default=12)
    parser.add_argument("--composition-degree", type=int, default=10)
    args = parser.parse_args()

    one_pair_eigenspaces(args.x_degree, args.y_radius)
    two_pair_joint_kernel(min(args.x_degree, 3), min(args.y_radius, 2))
    truncated_invariant(args.order)
    composition_ledger(args.composition_degree)
    print("PASS: exponential constant-field boxes and transport ledger")


if __name__ == "__main__":
    main()
