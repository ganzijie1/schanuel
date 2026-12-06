"""Exact checks for the mixed Hasse--Padé recurrence in Note 835."""

from math import comb, factorial

import sympy as sp


x = sp.symbols("x")


def channel(L: int, initial: tuple[int, int, int]):
    a = [sp.Integer(0) for _ in range(L + 1)]
    a[0], a[1], a[2] = map(sp.Integer, initial)
    for r in range(L - 2):  # r = 0,...,L-3
        a[r + 3] = r * a[r] - a[r + 1] - 2 * a[r + 2]
    P = sp.expand(sum(a[k] * x**k / factorial(k) for k in range(L + 1)))
    b = [
        sum((-1) ** (r - k) * comb(r, k) * a[k] for k in range(r + 1))
        for r in range(L + 1)
    ]
    Q = sp.expand(sum(b[r] * x**r / factorial(r) for r in range(L + 1)))
    return a, b, P, Q


def airy_input(P):
    return sp.Matrix([
        -(sp.diff(P, x, 2).subs(x, 0) + sp.diff(P, x).subs(x, 0)),
        -sp.diff(P, x).subs(x, 0),
    ])


def main() -> None:
    for L in range(3, 15):
        vectors = []
        for initial in ((0, 1, 0), (0, 0, 1)):
            a, b, P, Q = channel(L, initial)
            assert all(value.is_Integer for value in a + b)

            defect = sp.expand(
                -sp.diff(P, x, 3)
                - 2 * sp.diff(P, x, 2)
                + (x - 1) * sp.diff(P, x)
            )
            for r in range(L - 2):
                assert sp.diff(defect, x, r).subs(x, 0) == 0

            boundary = sp.series(P - sp.exp(x) * Q, x, 0, L + 1).removeO()
            assert sp.expand(boundary) == 0
            vectors.append(airy_input(P))

        assert sp.det(sp.Matrix.hstack(*vectors)) == -1

    print("mixed Hasse-Pade recurrence and primitive Airy channels: passed")


if __name__ == "__main__":
    main()

