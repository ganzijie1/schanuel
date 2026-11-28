"""Exact checks for the finite Smith orbit-primitivity audit."""

from __future__ import annotations

from functools import reduce
from math import factorial, gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


U, V, Z = sp.symbols("U V Z")


def determinantal_divisor(matrix: sp.Matrix) -> int:
    """Gcd of the maximal minors of a full-row-rank integer matrix."""
    assert matrix.rank() == matrix.rows
    smith = smith_normal_form(matrix, domain=ZZ)
    answer = 1
    for index in range(matrix.rows):
        answer *= abs(int(smith[index, index]))
    return answer


def adjacent_index(matrix: sp.Matrix) -> int:
    deleted = matrix[1:, :]
    assert matrix.rank() == matrix.rows
    assert deleted.rank() == deleted.rows
    numerator = determinantal_divisor(matrix)
    denominator = determinantal_divisor(deleted)
    assert numerator % denominator == 0
    return numerator // denominator


def rank_mod_p(matrix: sp.Matrix, prime: int) -> int:
    rows = [[int(value) % prime for value in matrix.row(i)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next(
            (row for row in range(rank, matrix.rows) if rows[row][column]), None
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [(value * inverse) % prime for value in rows[rank]]
        for row in range(matrix.rows):
            if row != rank and rows[row][column]:
                multiple = rows[row][column]
                rows[row] = [
                    (left - multiple * right) % prime
                    for left, right in zip(rows[row], rows[rank])
                ]
        rank += 1
    return rank


def confluent_matrix(nodes: tuple[int, ...], multiplicities: tuple[int, ...]) -> sp.Matrix:
    degree = sum(multiplicities)
    columns: list[list[int]] = []
    for node, multiplicity in zip(nodes, multiplicities):
        for order in range(multiplicity):
            columns.append(
                [
                    0
                    if exponent < order
                    else factorial(exponent)
                    // factorial(exponent - order)
                    * node ** (exponent - order)
                    for exponent in range(degree)
                ]
            )
    return sp.Matrix(degree, degree, lambda i, j: columns[j][i])


def confluent_determinant(
    nodes: tuple[int, ...], multiplicities: tuple[int, ...]
) -> int:
    answer = 1
    for multiplicity in multiplicities:
        for order in range(multiplicity):
            answer *= factorial(order)
    for left in range(len(nodes)):
        for right in range(left + 1, len(nodes)):
            answer *= (nodes[right] - nodes[left]) ** (
                multiplicities[left] * multiplicities[right]
            )
    return abs(answer)


def reduce_curve(polynomial: sp.Expr) -> sp.Expr:
    answer = 0
    for (u_degree, v_degree), coefficient in sp.Poly(
        sp.expand(polynomial), U, V
    ).terms():
        quotient, remainder = divmod(v_degree, 2)
        answer += (
            coefficient
            * U**u_degree
            * (U + 1) ** quotient
            * V**remainder
        )
    return sp.expand(answer)


def fixed_p_curve_matrix(degree: int, max_node: int) -> sp.Matrix:
    columns = []
    current = Z**degree
    for _order in range(degree + 1):
        for node in range(max_node + 1):
            columns.append(reduce_curve(current.subs(Z, node * U + V)))
        current = sp.diff(current, Z)

    supports = set()
    for column in columns:
        supports.update(sp.Poly(column, U, V).monoms())
    monomials = sorted(supports, key=lambda item: (item != (0, 0), item))
    assert monomials[0] == (0, 0)
    coefficient_matrix = sp.Matrix(
        [
            [
                sp.Poly(column, U, V).coeff_monomial(U**u_degree * V**v_degree)
                for column in columns
            ]
            for u_degree, v_degree in monomials
        ]
    )
    # Keep the constant coordinate and a rationally independent set of the
    # remaining coefficient coordinates.  This leaves the exact integer
    # kernel unchanged, because every omitted row lies in their Q-span.
    selected = [0]
    current_rank = 1
    for row in range(1, coefficient_matrix.rows):
        candidate = coefficient_matrix[selected + [row], :]
        if candidate.rank() > current_rank:
            selected.append(row)
            current_rank += 1
    return coefficient_matrix[selected, :]


def valuation(integer: int, prime: int) -> int:
    answer = 0
    while integer % prime == 0 and integer:
        integer //= prime
        answer += 1
    return answer


def run() -> None:
    confluent_cases = (
        ((0, 1), (3, 2)),
        ((0, 2, 5), (2, 1, 2)),
        ((0, 3, 7), (1, 2, 1)),
    )
    for nodes, multiplicities in confluent_cases:
        matrix = confluent_matrix(nodes, multiplicities)
        assert abs(int(matrix.det())) == confluent_determinant(nodes, multiplicities)
        assert adjacent_index(matrix) == 1
        print(
            "confluent",
            nodes,
            multiplicities,
            "det=",
            abs(int(matrix.det())),
            "adjacent-index=1",
        )

    bad = sp.Matrix([[-2, -2, -1], [0, 0, -2]])
    assert adjacent_index(bad) == 2
    assert rank_mod_p(bad, 2) == 1
    assert rank_mod_p(bad[1:, :], 2) == 0
    print("bad-prime rank-test counterexample: index=2, ranks mod 2=1/0")

    for depth in (1, 2, 5, 9):
        prime = 3
        deep = sp.diag(prime**depth, 1)
        assert adjacent_index(deep) == prime**depth
        assert rank_mod_p(deep, prime) == 1
        assert rank_mod_p(deep[1:, :], prime) == 1
    print("fixed mod-p rank pattern supports arbitrary p-adic depth")

    for degree in range(1, 11):
        base = adjacent_index(fixed_p_curve_matrix(degree, 0))
        assert base == factorial(degree)
        for prime in (2, 3, 5, 7):
            legendre = 0
            power = prime
            while power <= degree:
                legendre += degree // power
                power *= prime
            assert valuation(base, prime) == legendre

        extended_indices = []
        for max_node in (1, 2):
            extended = adjacent_index(fixed_p_curve_matrix(degree, max_node))
            assert base % extended == 0
            extended_indices.append(extended)
        print(
            f"degree={degree:2d} base={base:8d} "
            f"nodes1/2={extended_indices[0]}/{extended_indices[1]}"
        )

    # The unused import is avoided while retaining an explicit gcd sanity check.
    assert reduce(gcd, (factorial(6), factorial(5))) == factorial(5)
    print("all finite Smith orbit-primitivity checks passed")


if __name__ == "__main__":
    run()
