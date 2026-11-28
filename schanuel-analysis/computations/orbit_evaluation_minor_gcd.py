"""Structured maximal minors of the growing-orbit coefficient map."""

from __future__ import annotations

from itertools import combinations

import sympy as sp


U, V, Z, W = sp.symbols("U V Z W")


def derivative(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def node_blocks(additive_degree: int, multiplicative_degree: int, max_node: int):
    basis = [
        Z**i * W**j
        for j in range(multiplicative_degree + 1)
        for i in range(additive_degree + 1)
    ]
    blocks = []
    for node in range(max_node + 1):
        current = basis
        rows = []
        for _ in range(additive_degree + 1):
            rows.append(
                [
                    item.subs({Z: node * U + V, W: 3 * 2**node})
                    for item in current
                ]
            )
            current = [derivative(item) for item in current]
        blocks.append(sp.Matrix(rows))
    return blocks


def structured_minor_gcd(additive_degree: int, multiplicative_degree: int) -> sp.Poly:
    max_node = multiplicative_degree + 1
    blocks = node_blocks(additive_degree, multiplicative_degree, max_node)
    determinants = []
    for selected in combinations(range(max_node + 1), multiplicative_degree + 1):
        matrix = sp.Matrix.vstack(*(blocks[index] for index in selected))
        determinant = sp.Poly(sp.expand(matrix.det()), U, domain=sp.QQ)
        assert sp.Poly(determinant.as_expr(), V).degree() == 0
        determinants.append(determinant)
    common = determinants[0]
    for determinant in determinants[1:]:
        common = sp.gcd(common, determinant)
    return common


def run() -> None:
    for additive_degree, multiplicative_degree in ((1, 1), (2, 1), (1, 2)):
        common = structured_minor_gcd(additive_degree, multiplicative_degree)
        print(
            f"A={additive_degree} B={multiplicative_degree} "
            f"structured-minor gcd={sp.factor(common.as_expr())}"
        )
        assert common.degree() == 0


if __name__ == "__main__":
    run()
