"""Coefficient of prod_i p_i^2 in the balanced two-node chart."""

from __future__ import annotations

from functools import lru_cache

import sympy as sp

from common_spectral_pascal_operator import additive_matrices


def additive_matrices_with_nodes(
    n: int,
    node_count: int,
    curve_constant: int = 1,
    curve_linear: int = 0,
    base_v_coefficient: int = 1,
) -> list[sp.Matrix]:
    v = sp.symbols("V")
    matrices = []
    for level in range(n):
        matrix = sp.zeros(2 * n, 2 * n * node_count)
        for node in range(node_count):
            phi = (
                node * (v**2 + curve_linear * v - curve_constant)
                + base_v_coefficient * v
            )
            for jet in range(n):
                if jet > level:
                    continue
                response = sp.factorial(level) // sp.factorial(level - jet) * phi ** (level - jet)
                for epsilon in range(2):
                    polynomial = sp.Poly(sp.expand(v**epsilon * response), v)
                    column = (node * n + jet) * 2 + epsilon
                    for (degree,), coefficient in polynomial.terms():
                        matrix[degree, column] = coefficient
        matrices.append(matrix)
    return matrices


def additive_matrices_with_affine_nodes(
    n: int,
    nodes: list[tuple[int, int]],
    curve_constant: int = 1,
    curve_linear: int = 0,
) -> list[sp.Matrix]:
    """Matrices for the two-flow nodes Z=a U+t V on one quadratic curve."""
    v = sp.symbols("V")
    curve = v**2 + curve_linear * v - curve_constant
    matrices = []
    for level in range(n):
        matrix = sp.zeros(2 * n, 2 * n * len(nodes))
        for node, (a_coefficient, t_coefficient) in enumerate(nodes):
            phi = a_coefficient * curve + t_coefficient * v
            for jet in range(n):
                if jet > level:
                    continue
                response = (
                    sp.factorial(level)
                    // sp.factorial(level - jet)
                    * phi ** (level - jet)
                )
                for epsilon in range(2):
                    polynomial = sp.Poly(sp.expand(v**epsilon * response), v)
                    column = (node * n + jet) * 2 + epsilon
                    for (degree,), coefficient in polynomial.terms():
                        matrix[degree, column] = coefficient
        matrices.append(matrix)
    return matrices


def balanced_columns(n: int) -> tuple[int, ...]:
    alpha = n // 2
    beta = n - alpha
    columns = []
    for node, count in ((1, beta), (2, alpha)):
        for epsilon in range(2):
            for jet in range(count):
                columns.append((node * n + jet) * 2 + epsilon)
    return tuple(columns)


def prefix_columns(n: int, counts: tuple[int, int, int]) -> tuple[int, ...]:
    columns = []
    for node, count in enumerate(counts):
        for epsilon in range(2):
            for jet in range(count):
                columns.append((node * n + jet) * 2 + epsilon)
    return tuple(columns)


def target_coefficient(
    n: int,
    columns: tuple[int, ...] | None = None,
    pieces: list[sp.Matrix] | None = None,
) -> int:
    if columns is None:
        columns = balanced_columns(n)
    if pieces is None:
        pieces = additive_matrices(n)
    pieces = [matrix[:, columns] for matrix in pieces]
    target = (2,) * n

    @lru_cache(maxsize=None)
    def determinant_dp(row: int, mask: int, exponents: tuple[int, ...]) -> int:
        if row == 2 * n:
            return int(mask == (1 << (2 * n)) - 1 and exponents == target)
        result = 0
        for column in range(2 * n):
            if mask >> column & 1:
                continue
            sign = -1 if ((mask >> (column + 1)).bit_count() & 1) else 1
            for level, piece in enumerate(pieces):
                coefficient = int(piece[row, column])
                if not coefficient or exponents[level] >= 2:
                    continue
                following = list(exponents)
                following[level] += 1
                result += sign * coefficient * determinant_dp(
                    row + 1, mask | (1 << column), tuple(following)
                )
        return result

    return determinant_dp(0, 0, (0,) * n)


def prefix_scan(n: int):
    results = []
    for first in range(n + 1):
        for second in range(n - first + 1):
            counts = (first, second, n - first - second)
            coefficient = target_coefficient(n, prefix_columns(n, counts))
            if coefficient:
                results.append((counts, coefficient))
    return results


def block_prefix_columns(n: int, occupancies: tuple[int, ...]) -> tuple[int, ...]:
    columns = []
    for block, count in enumerate(occupancies):
        node, epsilon = divmod(block, 2)
        for jet in range(count):
            columns.append((node * n + jet) * 2 + epsilon)
    return tuple(columns)


def balanced_block_scan(n: int):
    base, remainder = divmod(2 * n, 6)
    results = []
    from itertools import combinations

    for raised in combinations(range(6), remainder):
        occupancies = tuple(base + int(block in raised) for block in range(6))
        coefficient = target_coefficient(
            n, block_prefix_columns(n, occupancies)
        )
        if coefficient:
            results.append((occupancies, coefficient))
    return results


def zero_jet_node_chart(n: int, node_count: int) -> int:
    if node_count != n:
        raise ValueError("this square chart uses one epsilon pair per node")
    columns = tuple(
        (node * n) * 2 + epsilon
        for node in range(node_count)
        for epsilon in range(2)
    )
    return target_coefficient(
        n,
        columns,
        additive_matrices_with_nodes(n, node_count),
    )


if __name__ == "__main__":
    for n in range(1, 5):
        print(f"n={n}: root coefficient={target_coefficient(n)}", flush=True)
        print(f"n={n}: nonzero prefix charts={prefix_scan(n)}", flush=True)
