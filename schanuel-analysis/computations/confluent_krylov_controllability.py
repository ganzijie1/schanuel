"""Confluent-Vandermonde core and the paired-root-chart obstruction."""

from __future__ import annotations

from itertools import combinations, product
from math import factorial

import sympy as sp


def weak_compositions(total: int, parts: int):
    for values in product(range(total + 1), repeat=parts):
        if sum(values) == total:
            yield values


def confluent_matrix(counts: tuple[int, int, int], nodes) -> sp.Matrix:
    n = sum(counts)
    columns = []
    for count, node in zip(counts, nodes):
        for jet in range(count):
            columns.append(
                [
                    factorial(level) // factorial(level - jet)
                    * node ** (level - jet)
                    if level >= jet
                    else 0
                    for level in range(n)
                ]
            )
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def confluent_determinant(counts: tuple[int, int, int], nodes) -> sp.Expr:
    answer = sp.Integer(1)
    for count in counts:
        answer *= sp.prod(factorial(jet) for jet in range(count))
    for left in range(3):
        for right in range(left + 1, 3):
            answer *= (nodes[right] - nodes[left]) ** (
                counts[left] * counts[right]
            )
    return sp.expand(answer)


def paired_root_counts(max_n: int = 4) -> list[tuple[int, int, int]]:
    """Count paired channel charts with nonzero/unit root coefficient."""
    V, Z = sp.symbols("V Z")
    results = []
    for n in range(1, max_n + 1):
        variables = sp.symbols(f"p0:{n}")
        polynomial = sum(variables[level] * Z**level for level in range(n))
        channel_pairs = []
        for node in range(3):
            phi = node * (V**2 - 1) + V
            for jet in range(n):
                response = sp.diff(polynomial, Z, jet).subs(Z, phi)
                pair = []
                for epsilon in range(2):
                    expanded = sp.Poly(sp.expand(V**epsilon * response), V)
                    pair.append(
                        sp.Matrix(
                            [
                                expanded.coeff_monomial(V**degree)
                                for degree in range(2 * n)
                            ]
                        )
                    )
                channel_pairs.append(pair)

        root = sp.prod(variable**2 for variable in variables)
        nonzero = 0
        units = 0
        for selected in combinations(range(3 * n), n):
            matrix = sp.Matrix.hstack(
                *[
                    channel_pairs[channel][epsilon]
                    for channel in selected
                    for epsilon in range(2)
                ]
            )
            coefficient = sp.Poly(
                sp.expand(matrix.det(method="domain-ge")), *variables
            ).coeff_monomial(root)
            if coefficient:
                nonzero += 1
                units += abs(int(coefficient)) == 1
        results.append((n, nonzero, units))
    return results


def verify(max_n: int = 7) -> None:
    U, V = sp.symbols("U V")
    nodes = (V, V + U, V + 2 * U)
    for n in range(1, max_n + 1):
        for counts in weak_compositions(n, 3):
            matrix = confluent_matrix(counts, nodes)
            assert sp.expand(matrix.det() - confluent_determinant(counts, nodes)) == 0
        print(f"n={n}: all three-node confluent determinants verified")

    paired = paired_root_counts()
    assert paired == [(1, 3, 3), (2, 3, 2), (3, 1, 0), (4, 0, 0)]
    print(f"paired root charts (n, nonzero, unit)={paired}")


if __name__ == "__main__":
    verify()
