"""Audits the uniform Jordan-path proof of top-additive cyclicity."""

from __future__ import annotations

from math import factorial

import sympy as sp
from flint import nmod_mat

from common_spectral_pascal_operator import additive_matrices
from pascal_jordan_pencil_factorization import operators


MODULUS = 1_000_003


def block_diagonal(matrices):
    return sp.diag(*matrices)


def lift_jet_operator(n: int, local: sp.Matrix) -> sp.Matrix:
    result = sp.zeros(6 * n)
    for node in range(3):
        for epsilon in range(2):
            for row in range(n):
                for column in range(n):
                    result[(node * n + row) * 2 + epsilon, (node * n + column) * 2 + epsilon] = local[row, column]
    return result


def active_blocks(n: int):
    alpha = n // 2
    beta = n - alpha
    return [(1, 0, beta), (1, 1, beta), (2, 0, alpha), (2, 1, alpha)]


def allocate(total: int, sizes: list[int]) -> list[int]:
    result = []
    remaining = total
    for size in sizes:
        current = min(size, remaining)
        result.append(current)
        remaining -= current
    assert remaining == 0
    return result


def verify(max_n: int = 8) -> None:
    for n in range(2, max_n + 1):
        additive = additive_matrices(n)[-1]
        pascal, lowering, stirling_matrix = operators(n)
        change = lift_jet_operator(n, pascal * stirling_matrix)
        transformed = additive * change

        blocks = active_blocks(n)
        target_columns = []
        for node, epsilon, size in blocks:
            target_columns.extend(
                (node * n + jet) * 2 + epsilon for jet in range(size)
            )
        target_det = int(
            transformed[:, target_columns].det(method="domain-ge")
        )
        assert target_det != 0

        row_count = 2 * n
        vandermonde = nmod_mat(
            [
                [pow(value, degree, MODULUS) for degree in range(row_count + 1)]
                for value in range(row_count + 1)
            ],
            MODULUS,
        )
        inverse_vandermonde = vandermonde.inv()
        global_lowering = lift_jet_operator(n, lowering)

        sizes = [size for _, _, size in blocks]
        for order in range(row_count + 1):
            allocations = allocate(order, sizes)
            output_columns = []
            expected = target_det
            for (node, epsilon, size), local_order in zip(blocks, allocations):
                local_columns = list(range(local_order)) + list(
                    range(local_order + 1, size + 1)
                )
                output_columns.extend(
                    (node * n + jet) * 2 + epsilon for jet in local_columns
                )
                expected *= (
                    (-1) ** (size - local_order)
                    * factorial(size)
                    // factorial(local_order)
                )

            values = []
            for value in range(row_count + 1):
                pencil = value * sp.eye(6 * n) - global_lowering
                matrix = transformed * pencil
                values.append(
                    [
                        int(
                            nmod_mat(
                                [
                                    [
                                        int(matrix[row, column]) % MODULUS
                                        for column in output_columns
                                    ]
                                    for row in range(row_count)
                                ],
                                MODULUS,
                            ).det()
                        )
                    ]
                )
            coefficients = inverse_vandermonde * nmod_mat(values, MODULUS)
            assert all(int(coefficients[degree, 0]) == 0 for degree in range(order))
            assert int(coefficients[order, 0]) == expected % MODULUS, (
                n,
                order,
                allocations,
                int(coefficients[order, 0]),
                expected % MODULUS,
            )
        print(f"n={n}: all top-layer Jordan path orders 0..{2*n} verified")


if __name__ == "__main__":
    verify()
