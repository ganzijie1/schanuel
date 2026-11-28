"""Exact checks for the A=2 leading exponential-Vandermonde reduction.

The structural identities are matrix identities.  Small exact sizes only
guard the implementation; they are not an all-n nonvanishing proof.
"""

from __future__ import annotations

import sympy as sp


def data(n: int):
    J = sp.diag(*range(n))
    V = sp.Matrix([[sp.Integer(2) ** (i * j) for j in range(n)] for i in range(n)])
    T = V * J * V.inv()
    C = J * T - T * J
    return J, V, T, C


def leading(n: int, divided: bool = True) -> sp.Matrix:
    L = sp.zeros(3 * n)
    for a in range(3):
        scale = sp.factorial(a) if divided else 1
        for j in range(n):
            for k in range(3):
                for m in range(n):
                    L[a * n + j, k * n + m] = (
                        sp.Integer(2) ** (j * m) * m**a * j**k / scale
                    )
    return L


def block_reduced(J: sp.Matrix, T: sp.Matrix) -> sp.Matrix:
    return sp.BlockMatrix(
        [
            [sp.eye(J.rows), J, J**2],
            [T, J * T, J**2 * T],
            [T**2, J * T**2, J**2 * T**2],
        ]
    ).as_explicit()


def check(n: int) -> None:
    J, V, T, C = data(n)
    L = leading(n)
    right = sp.diag(V.inv(), V.inv(), V.inv())
    row_scale = sp.diag(*([1] * n + [1] * n + [2] * n))
    assert row_scale * L * right == block_reduced(J, T)

    B = J**2 * T - T * J**2
    D = J * T**2 - T**2 * J
    F = J**2 * T**2 - T**2 * J**2
    assert B == J * C + C * J
    assert D == C * T + T * C
    assert F == J * D + D * J

    S = sp.BlockMatrix([[C, B], [D, F]]).as_explicit()
    if C.det() != 0:
        E = J * (T + C * T * C.inv()) - (T + C * T * C.inv()) * J
        assert sp.factor(S.det() - C.det() ** 2 * E.det()) == 0
        rhs = sp.Rational(1, 2) ** n * V.det() ** 3 * C.det() ** 2 * E.det()
        assert sp.factor(L.det() - rhs) == 0

    Pi = sp.prod(sp.Symbol("x") - 2**r for r in range(n))
    x = sp.Symbol("x")
    z = [sp.Integer(2) ** j * sp.diff(Pi, x).subs(x, 2**j) for j in range(n)]
    Z = sp.diag(*z)
    toeplitz = Z.inv() * C * Z
    for i in range(n):
        for j in range(n):
            expected = 0 if i == j else sp.Rational(i - j, sp.Rational(2) ** (i - j) - 1)
            assert sp.cancel(toeplitz[i, j] - expected) == 0


def main() -> None:
    for n in range(2, 6):
        check(n)

    J, _, T, C = data(2)
    E = J * (T + C * T * C.inv()) - (T + C * T * C.inv()) * J
    assert E == sp.zeros(2)
    assert leading(2).rank() == 4
    print("A2 z=1 leading exponential-Vandermonde checks passed (n=2..5).")


if __name__ == "__main__":
    main()
