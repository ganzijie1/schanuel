"""Counts the degree-R monomials allowed by the nested tail valuations."""

from __future__ import annotations

from math import comb


def compositions(parts: int, total: int, prefix: tuple[int, ...] = ()):
    if parts == 1:
        yield prefix + (total,)
        return
    for first in range(total + 1):
        yield from compositions(parts - 1, total - first, prefix + (first,))


def allowed_dimension(additive_bound: int) -> int:
    width = additive_bound + 1
    variable_count = 2 * width
    determinant_degree = variable_count
    count = 0
    for exponents in compositions(variable_count, determinant_degree):
        allowed = True
        for degree in range(additive_bound):
            tail_order = sum(exponents[degree + 1 : width]) + sum(
                exponents[width + degree + 1 :]
            )
            if tail_order < 2 * (additive_bound - degree):
                allowed = False
                break
        count += int(allowed)
    return count


def lagrange_dimension(additive_bound: int) -> int:
    """Coefficient from y=x(1+y^2)^2/(1-y^2)."""
    n = additive_bound + 1
    numerator = sum(
        comb(4 * n + 2, j) * comb(3 * n - j, n - j)
        for j in range(n + 1)
    )
    assert numerator % (2 * n + 1) == 0
    return numerator // (2 * n + 1)


def catalan(index: int) -> int:
    return comb(2 * index, index) // (index + 1)


def catalan_difference_dimension(additive_bound: int) -> int:
    """A079489 at n=A+1: Dyck paths avoiding internal (4k,0)."""
    n = additive_bound + 1
    return 2 ** (2 * n + 1) * catalan(n) - catalan(2 * n + 1)


if __name__ == "__main__":
    for bound in range(1, 5):
        direct = allowed_dimension(bound)
        lagrange = lagrange_dimension(bound)
        catalan_form = catalan_difference_dimension(bound)
        assert direct == lagrange == catalan_form
        print(f"A={bound} flag-space dimension={direct}")

    print("Lagrange dimensions through A=10:")
    print([lagrange_dimension(bound) for bound in range(11)])
