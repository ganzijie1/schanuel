"""Exact Vandermonde factorization of the first twisted color transfer."""

import sympy as sp

from distributed_spectral_selector_matrix import U, selector_matrix


def audit(A, B):
    n = (A + 1) * (B + 1)
    raw = selector_matrix(A, B, 2 * (B + 1), A + 1)
    central = raw[:, :n].subs(U, 0)
    spectral = sp.diag(*[
        degree for degree in range(B + 1) for _ in range(A + 1)
    ])
    C = sp.simplify(central * spectral * central.inv())
    c = B + 1
    D = sp.diag(*[
        sp.Integer(2) ** (c * color)
        for color in range(B + 1) for _ in range(A + 1)
    ])
    K = sp.simplify(D * C * D.inv() - C + c * sp.eye(n))

    permutation = [
        color * (A + 1) + derivative
        for derivative in range(A + 1)
        for color in range(B + 1)
    ]
    ordered = K.extract(permutation, permutation)
    block_size = B + 1
    diagonal = ordered[:block_size, :block_size]
    for row in range(A + 1):
        for column in range(A + 1):
            block = ordered[
                row * block_size:(row + 1) * block_size,
                column * block_size:(column + 1) * block_size,
            ]
            if row > column:
                assert block == sp.zeros(block_size)
            if row == column:
                assert block == diagonal

    nodes = [sp.Integer(2) ** color for color in range(B + 1)]
    weights = [sp.cancel(1 / sp.prod(
        nodes[j] - nodes[h] for h in range(B + 1) if h != j
    )) for j in range(B + 1)]
    S = sp.diag(*weights)
    positive = sp.Matrix(B + 1, B + 1,
                         lambda row, column: nodes[row] ** (column + 1))
    negative = sp.Matrix(B + 1, B + 1,
                         lambda row, column: nodes[row] ** (-column - 1))
    balanced = sp.simplify(S * diagonal * S.inv())
    assert balanced == positive * negative.T

    def translation(displacement):
        return sp.Matrix(A + 1, A + 1, lambda row, column:
                         sp.binomial(column, row)
                         * displacement ** (column - row)
                         if row <= column else 0)

    translations = sp.diag(*[
        translation(color) for color in range(B + 1)
    ])
    # The original ordering is color-major, exactly the block ordering here.
    kronecker = sp.kronecker_product(diagonal, sp.eye(A + 1))
    assert K == translations * kronecker * translations.inv()

    vandermonde_square = sp.prod(
        (nodes[j] - nodes[i]) ** 2
        for i in range(B + 1) for j in range(i + 1, B + 1)
    )
    determinant = sp.cancel(
        (-1) ** (B * (B + 1) // 2)
        * vandermonde_square
        / sp.prod(nodes) ** B
    )
    assert sp.factor(diagonal.det() - determinant) == 0
    assert sp.factor(K.det() - determinant ** (A + 1)) == 0
    return {
        "A": A,
        "B": B,
        "dimension": n,
        "upper_block_triangular": True,
        "balanced_vandermonde_factorization": True,
        "full_translation_similarity": True,
        "diagonal_block_determinant": sp.factor(determinant),
    }


if __name__ == "__main__":
    for parameters in ((1, 1), (2, 1), (3, 2), (2, 3), (3, 3)):
        print(audit(*parameters), flush=True)
