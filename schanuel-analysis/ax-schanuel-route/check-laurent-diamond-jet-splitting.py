"""Check the finite Laurent-diamond interpolation matrices in Note 417."""

import sympy as sp
from math import comb


def diamond(degree: int) -> list[tuple[int, int]]:
    return [
        (i, r)
        for i in range(degree + 1)
        for r in range(-(degree - i), degree - i + 1)
    ]


def rows(degree: int) -> list[tuple[int, int]]:
    return [
        (u, v)
        for u in range(degree + 1)
        for v in range(2 * (degree - u) + 1)
    ]


for degree in range(8):
    points = diamond(degree)
    exponents = rows(degree)
    assert len(points) == len(exponents) == (degree + 1) ** 2
    matrix = sp.Matrix(
        [[i**u * r**v for i, r in points] for u, v in exponents]
    )
    assert matrix.det() != 0

    hasse_matrix = sp.Matrix(
        [
            [
                sp.binomial(i, u) * sp.binomial(r + degree - u, v)
                for i, r in points
            ]
            for u, v in exponents
        ]
    )
    assert abs(hasse_matrix.det()) == 1

    positive_r_sum = sum(max(r, 0) for _, r in points)
    negative_r_sum = sum(max(-r, 0) for _, r in points)
    assert positive_r_sum == negative_r_sum

A, B, d, a = sp.symbols("A B d a")
C = 2 * A - B
relation = d * A * C - a

delta_relation = sp.expand(
    A * sp.diff(relation, A) + (4 * A - B) * sp.diff(relation, B)
)
eta_relation = sp.expand(
    A * sp.diff(relation, A) + B * sp.diff(relation, B)
)

assert delta_relation == 0
assert sp.expand(eta_relation - 2 * (relation + a)) == 0

for total_degree in range(20):
    degrees = range(total_degree, -1, -2)
    i_exponent = sum(
        degree * (degree + 1) * (2 * degree + 1) // 6
        for degree in degrees
    )
    r_exponent = sum(comb(degree + 2, 3) for degree in degrees)
    relation_exponent_next = sum(
        level * (total_degree + 1 - 2 * level + 1) ** 2
        for level in range((total_degree + 1) // 2 + 1)
    )
    assert i_exponent == comb(total_degree + 3, 4)
    assert r_exponent == relation_exponent_next

print("Laurent-diamond jet matrices are nonsingular through degree 7")
print("Newton-Hasse diamond determinants are units through degree 7")
print("integral tangent and normal Euler identities verified symbolically")
print("closed diamond exponent formulas verified through total degree 19")
