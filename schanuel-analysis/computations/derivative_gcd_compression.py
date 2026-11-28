"""Construct sharp small examples for fixed-node derivative-gcd compression."""

from __future__ import annotations

from functools import reduce
from math import gcd

import sympy as sp

Z, W = sp.symbols("Z W")


def D(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def primitive_integer_vector(vector: sp.Matrix) -> list[int]:
    denominator = sp.ilcm(*(entry.q for entry in vector))
    values = [int(entry * denominator) for entry in vector]
    content = reduce(gcd, (abs(value) for value in values))
    return [value // content for value in values]


def construct(A: int, B: int, K: int, c: int = 2) -> dict[str, object]:
    dimension = (A + 1) * (B + 1)
    root_count = (dimension - 1) // K
    roots = list(range(root_count))
    monomials = [Z**i * W**j for j in range(B + 1) for i in range(A + 1)]

    rows = []
    for root in roots:
        derivatives = monomials
        for k in range(K):
            if k:
                derivatives = [D(poly) for poly in derivatives]
            rows.append([poly.subs({Z: root, W: c}) for poly in derivatives])

    matrix = sp.Matrix(rows)
    kernel = matrix.nullspace()
    assert kernel
    coefficients = primitive_integer_vector(kernel[0])
    P = sp.expand(sum(value * monomial for value, monomial in zip(coefficients, monomials)))

    specialized = []
    derivative = P
    for k in range(K):
        if k:
            derivative = D(derivative)
        specialized.append(sp.Poly(derivative.subs(W, c), Z))
    common = reduce(sp.gcd, specialized)
    prescribed = sp.Poly(sp.prod(Z - root for root in roots), Z)
    assert sp.rem(common, prescribed) == 0

    return {
        "A": A,
        "B": B,
        "K": K,
        "dimension": dimension,
        "conditions": len(rows),
        "rank": matrix.rank(),
        "roots": root_count,
        "gcd_degree": common.degree(),
        "gcd": common.as_expr(),
    }


if __name__ == "__main__":
    for case in ((3, 2, 3), (4, 3, 5), (5, 3, 6)):
        print(construct(*case))

