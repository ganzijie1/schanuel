"""Symbolic checks for the same-matrix high Fitting placement in Note 849."""

import itertools

import sympy as sp


def minors_2(matrix: sp.Matrix) -> list[sp.Expr]:
    return [
        sp.expand(matrix[:, [i, j]].det())
        for i, j in itertools.combinations(range(matrix.cols), 2)
    ]


def main() -> None:
    # The Padé-base Airy input has a unit minor in its final two columns.
    U0 = sp.Matrix([[0, -1, -1], [0, -1, 0]])
    assert U0[:, [1, 2]].det() == -1
    V0 = sp.Matrix([[0, 0], [0, -1], [-1, 1]])
    assert U0 * V0 == sp.eye(2)

    # In a chart with U=[I|v], MU contains M itself, while every maximal
    # minor is det(M) times a maximal minor of U.
    a, b, c, d, u, v = sp.symbols("a b c d u v")
    M = sp.Matrix([[a, b], [c, d]])
    U = sp.Matrix([[1, 0, u], [0, 1, v]])
    MU = M * U
    assert MU[:, :2] == M
    assert sp.expand(minors_2(MU)[0] - M.det()) == 0
    for minor_mu, minor_u in zip(minors_2(MU), minors_2(U)):
        assert sp.expand(minor_mu - M.det() * minor_u) == 0

    # Ordered-row quotient: area divided by the first-row norm is exactly
    # the Euclidean quotient norm in an orthogonal test frame.
    s1, s2 = sp.symbols("s1 s2", positive=True)
    rows = sp.diag(s1, s2)
    quotient = sp.simplify(abs(rows.det()) / s1)
    assert quotient == s2

    print("three-channel input realizes the intrinsic high Fitting quotient: passed")


if __name__ == "__main__":
    main()

