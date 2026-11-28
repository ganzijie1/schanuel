"""Three-node Newton interpolation as a width-two additive mapping cone."""

from __future__ import annotations

import sympy as sp
from math import factorial

from common_spectral_pascal_operator import (
    additive_matrices,
    left_multiplication,
    right_operators,
)


def verify(max_n: int = 10) -> None:
    q = sp.symbols("q")
    for n in range(3, max_n + 1):
        lowering, node_number, spectral = right_operators(n, q)
        by_v, by_u = left_multiplication(n)
        by_u_inverse = by_u.inv()
        assert by_u.det() == 1
        assert all(entry.is_Integer for entry in by_u_inverse)
        additive = additive_matrices(n)
        identity = sp.eye(6 * n)
        exponential = sum(
            (lowering**power / factorial(power) for power in range(n)),
            sp.zeros(6 * n),
        )
        choose_two = node_number * (node_number - identity) / 2
        assert q ** 0 == 1
        q_to_node = sp.diag(*[q ** node_number[j, j] for j in range(6 * n)])
        assert all(
            sp.expand(entry) == 0
            for entry in q_to_node
            - identity
            - (q - 1) * node_number
            - (q - 1) ** 2 * choose_two
        )

        def horizontal(matrix: sp.Matrix) -> sp.Matrix:
            return by_v * matrix + matrix * lowering

        for level in range(n - 2):
            current = additive[level]
            first = additive[level + 1] - horizontal(current)
            assert first == by_u * current * node_number

            second_square = (
                additive[level + 2]
                - 2 * horizontal(additive[level + 1])
                + horizontal(horizontal(current))
            )
            assert second_square == by_u**2 * current * node_number**2

            second_newton = (second_square - by_u * first) / 2
            assert all(entry.is_Integer for entry in second_newton)
            assert second_newton == by_u**2 * current * choose_two

            newton = (
                by_u**2 * current
                + (q - 1) * by_u * first
                + (q - 1) ** 2 * second_newton
            )
            assert all(
                sp.expand(entry) == 0
                for entry in newton - by_u**2 * current * q_to_node
            )
            direct_newton = (
                current
                + (q - 1) * by_u_inverse * first
                + (q - 1) ** 2 * by_u_inverse**2 * second_newton
            )
            assert all(
                sp.expand(entry) == 0
                for entry in direct_newton - current * q_to_node
            )

            nabla = by_u_inverse * first
            nabla_choose_two = by_u_inverse**2 * second_newton
            projectors = (
                current - nabla + nabla_choose_two,
                nabla - 2 * nabla_choose_two,
                nabla_choose_two,
            )
            for node, projector in enumerate(projectors):
                selector = sp.diag(
                    *[int(node_number[j, j] == node) for j in range(6 * n)]
                )
                assert projector == current * selector
                assert all(entry.is_Integer for entry in projector)
            assert all(
                sp.expand(entry) == 0
                for entry in newton * exponential
                - by_u**2 * current * spectral
            )
        print(f"n={n}: integral width-two node-Newton cone verified")


if __name__ == "__main__":
    verify()
