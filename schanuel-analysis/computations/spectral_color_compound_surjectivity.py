"""Constructive compound-minor basis for the common Pascal operator."""

from __future__ import annotations

from itertools import combinations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from falling_stirling_additive_symbol import forward_operators


def pascal_block(n: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [sp.binomial(column, row) if row <= column else 0 for column in range(n)]
            for row in range(n)
        ]
    )


def constructive_minor(n: int, degree: int, r_order: int, scale=1):
    """A minor equal to (scale*r)^s (p+scale*r)^(a-s)."""
    if not (0 <= r_order <= degree and 2 * degree <= n):
        raise ValueError("need 0 <= s <= a and 2a <= n")
    p, r = sp.symbols("p r")
    matrix = p * sp.eye(n) + r * scale * pascal_block(n)
    off_rows = list(range(r_order))
    off_columns = list(range(r_order, 2 * r_order))
    diagonal = list(range(2 * r_order, degree + r_order))
    rows = off_rows + diagonal
    columns = off_columns + diagonal
    return sp.expand(matrix.extract(rows, columns).det(method="domain-ge"))


def factorial_minor(n: int, degree: int, r_order: int):
    """A full-range minor: k! r^k (p+r)^(a-k), valid for a<n."""
    if not (0 <= r_order <= degree < n):
        raise ValueError("need 0 <= k <= a < n")
    p, r = sp.symbols("p r")
    _, lowering, _ = forward_operators(n)
    pencil = (p + r) * sp.eye(n) + r * lowering
    columns = list(range(1, degree + 1))
    rows = list(range(r_order)) + list(range(r_order + 1, degree + 1))
    return sp.expand(pencil.extract(rows, columns).det(method="domain-ge"))


def full_minor_coefficient_smith(n: int, degree: int) -> list[int]:
    """Smith invariants of all degree-sized minors in the binary-form basis."""
    p, r = sp.symbols("p r")
    matrix = p * sp.eye(n) + r * pascal_block(n)
    rows = []
    for selected_rows in combinations(range(n), degree):
        for selected_columns in combinations(range(n), degree):
            polynomial = sp.Poly(
                matrix.extract(selected_rows, selected_columns).det(
                    method="domain-ge"
                ),
                p,
                r,
            )
            rows.append(
                [
                    polynomial.coeff_monomial(p ** (degree - order) * r**order)
                    for order in range(degree + 1)
                ]
            )
    smith = smith_normal_form(sp.Matrix(rows), domain=ZZ)
    return [abs(int(smith[index, index])) for index in range(degree + 1)]


def distribute(total: int, block_capacity: int, block_count: int = 6) -> list[int]:
    result = []
    remaining = total
    for _ in range(block_count):
        current = min(block_capacity, remaining)
        result.append(current)
        remaining -= current
    if remaining:
        raise ValueError("insufficient block capacity")
    return result


def verify(max_n: int = 8) -> None:
    p, r, q = sp.symbols("p r q")
    for n in range(2, max_n + 1):
        capacity = n // 2
        for degree in range(capacity + 1):
            for order in range(degree + 1):
                actual = constructive_minor(n, degree, order, q**2)
                expected = (q**2 * r) ** order * (p + q**2 * r) ** (
                    degree - order
                )
                assert sp.expand(actual - expected) == 0
            # The displayed minors already form a unitriangular basis at scale 1.
            assert full_minor_coefficient_smith(n, degree) == [1] * (degree + 1)

        for total_degree in range(2 * n + 1):
            allocation = distribute(total_degree, capacity)
            assert sum(allocation) == total_degree
            assert all(value <= capacity for value in allocation)
        for degree in range(n):
            for order in range(degree + 1):
                assert sp.expand(
                    factorial_minor(n, degree, order)
                    - sp.factorial(order)
                    * r**order
                    * (p + r) ** (degree - order)
                ) == 0
        print(f"n={n}: local unit bases and six-block capacity verified")


if __name__ == "__main__":
    verify()
