"""Exact checks of the two-window jet--Weyl factorization."""

import sympy as sp

from distributed_spectral_selector_matrix import U, selector_matrix


def divided_lowering(A: int, B: int, order: int) -> sp.Matrix:
    n = (A + 1) * (B + 1)
    result = sp.zeros(n)
    for color in range(B + 1):
        for derivative in range(order, A + 1):
            row = color * (A + 1) + derivative
            column = color * (A + 1) + derivative - order
            result[row, column] = sp.Rational(1, sp.factorial(order))
    return result


def audit(A: int, B: int) -> dict[str, object]:
    n = (A + 1) * (B + 1)
    raw = selector_matrix(A, B, 2 * (B + 1), A + 1)
    first = raw[:, :n]
    second = raw[:, n:]
    first_zero = first.subs(U, 0)
    second_zero = second.subs(U, 0)
    F = sp.simplify(first * first_zero.inv())
    G = sp.simplify(second * second_zero.inv())

    spectral = sp.diag(
        *[m for m in range(B + 1) for _ in range(A + 1)]
    )
    C = sp.simplify(first_zero * spectral * first_zero.inv())
    identity = sp.eye(n)
    c = B + 1
    D = sp.diag(
        *[
            sp.Integer(2) ** (c * color)
            for color in range(B + 1)
            for _ in range(A + 1)
        ]
    )

    predicted_F = sp.zeros(n)
    predicted_G = sp.zeros(n)
    for order in range(A + 1):
        H = divided_lowering(A, B, order)
        predicted_F += U**order * H * C**order
        predicted_G += (
            U**order * D * H * (C + c * identity) ** order * D.inv()
        )

    assert (F - predicted_F).applyfunc(sp.simplify) == sp.zeros(n)
    assert (G - predicted_G).applyfunc(sp.simplify) == sp.zeros(n)
    first_difference = (G - F).diff(U).subs(U, 0)
    L = divided_lowering(A, B, 1)
    predicted_first_difference = L * (
        D * C * D.inv() - C + c * identity
    )
    assert first_difference == predicted_first_difference
    Q = D * C * D.inv() - C + c * identity

    nodes = [sp.Integer(2) ** color for color in range(B + 1)]
    vandermonde_square = sp.prod(
        (nodes[right] - nodes[left]) ** 2
        for left in range(B + 1)
        for right in range(left + 1, B + 1)
    )
    q0_determinant = (
        (-1) ** (c * (c - 1) // 2)
        * vandermonde_square
        / sp.prod(nodes) ** (c - 1)
    )
    assert sp.factor(Q.det() - q0_determinant ** (A + 1)) == 0

    result = {
        "A": A,
        "B": B,
        "dimension": n,
        "commutator_rank": (L * C - C * L).rank(),
        "color_twist_rank": (D * C * D.inv() - C).rank(),
        "first_transfer_rank": first_difference.rank(),
        "expected_first_transfer_rank": (B + 1) * A,
        "Q_determinant": sp.factor(Q.det()),
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    for parameters in ((1, 1), (2, 1), (3, 1), (2, 2), (3, 2), (2, 3)):
        audit(*parameters)
