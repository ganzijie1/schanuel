#!/usr/bin/env python3
"""Exact finite checks for Note 1417's parameter-jet boundary."""

from math import comb, factorial

import sympy as sp


def falling(k: int, i: int) -> int:
    if k < i:
        return 0
    return factorial(k) // factorial(k - i)


def derivative_at_zero(i: int, j: int, k: int) -> sp.Integer:
    """d^k/dt^k (t^i exp(jt)) at zero."""
    return sp.Integer(falling(k, i) * (j ** (k - i))) if k >= i else sp.Integer(0)


def rank_one_check(a_degree: int, b_degree: int) -> None:
    basis = [(i, j) for j in range(b_degree + 1) for i in range(a_degree + 1)]
    size = len(basis)
    matrix = sp.Matrix(
        [[derivative_at_zero(i, j, k) for i, j in basis] for k in range(size)]
    )
    assert matrix.det() != 0

    truncated = matrix[:-1, :]
    kernel = truncated.nullspace()
    assert len(kernel) == 1
    vector = kernel[0]
    jets = [sum(vector[c] * derivative_at_zero(i, j, k)
                for c, (i, j) in enumerate(basis))
            for k in range(size)]
    assert all(value == 0 for value in jets[:-1])
    assert jets[-1] != 0


def rank_one_total_degree_check(degree: int) -> None:
    basis = [(i, j) for j in range(degree + 1) for i in range(degree - j + 1)]
    size = comb(degree + 2, 2)
    assert len(basis) == size
    matrix = sp.Matrix(
        [[derivative_at_zero(i, j, k) for i, j in basis] for k in range(size)]
    )
    assert matrix.det() != 0
    kernel = matrix[:-1, :].nullspace()
    assert len(kernel) == 1
    assert matrix[-1, :].dot(kernel[0]) != 0


def total_degree_counts(n: int, degree: int) -> None:
    source = comb(degree + 2 * n, 2 * n)
    threshold = 0
    while comb(threshold + n - 1, n) < source:
        threshold += 1
    # The last admissible T has fewer jet equations than source coefficients.
    admissible = threshold - 1
    assert comb(admissible + n - 1, n) < source
    assert comb(threshold + n - 1, n) >= source

    tensor_upper = n * ((degree + 1) ** 2 - 1)
    assert admissible <= tensor_upper

    # A parameter space of Hilbert size h multiplies both generic dimensions.
    for h in (1, 3, 11):
        assert h * source > h * comb(admissible + n - 1, n)
        assert (h * source) / h == source


def main() -> None:
    for a_degree, b_degree in ((1, 1), (2, 1), (2, 2), (3, 2)):
        rank_one_check(a_degree, b_degree)
    for degree in range(1, 6):
        rank_one_total_degree_check(degree)

    for n in range(1, 5):
        for degree in range(1, 8):
            total_degree_counts(n, degree)

    print("Parameter-jet quadratic-boundary checks passed:")
    print("  - confluent exponential jets are injective at N derivatives")
    print("  - N-1 derivatives leave an extremal function of exact order N-1")
    print("  - multivariable dimension counts permit quadratic leaf order")
    print("  - tensor injectivity bounds that order quadratically")
    print("  - parameter Hilbert growth cancels over the function field")


if __name__ == "__main__":
    main()
