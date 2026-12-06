"""Exact checks for the two-parameter mixed Padé family in Note 836."""

from math import factorial

import sympy as sp


x = sp.symbols("x")


def determinant_formula(L: int, h: int) -> sp.Integer:
    numerator = sp.Integer(1)
    denominator = sp.Integer(1)
    for i in range(1, h + 1):
        numerator *= sp.binomial(L + i, L - h)
    for j in range(h):
        denominator *= sp.binomial(L - h + j, j)
    return sp.cancel(numerator / denominator)


def make_channel(L: int, m: int, initial: tuple[int, int]):
    a = [sp.Integer(0) for _ in range(L + 1)]
    a[1], a[2] = map(sp.Integer, initial)
    for r in range(m):
        a[r + 3] = r * a[r] - a[r + 1] - 2 * a[r + 2]

    columns = [0] + list(range(m + 3, L + 1))
    rows = list(range(L + 1, 2 * L - m))
    matrix = sp.Matrix([
        [(-1) ** (r - k) * sp.binomial(r, k) for k in columns]
        for r in rows
    ])
    known = sp.Matrix([
        -sum(
            (-1) ** (r - k) * sp.binomial(r, k) * a[k]
            for k in range(1, m + 3)
        )
        for r in rows
    ])
    solution = matrix.inv() * known
    for k, value in zip(columns, solution):
        a[k] = sp.cancel(value)

    P = sp.expand(sum(a[k] * x**k / factorial(k) for k in range(L + 1)))
    b = [
        sum(
            (-1) ** (r - k) * sp.binomial(r, k) * a[k]
            for k in range(min(r, L) + 1)
        )
        for r in range(2 * L - m)
    ]
    Q = sp.expand(sum(b[r] * x**r / factorial(r) for r in range(L + 1)))
    return matrix, a, b, P, Q


def airy_input(P):
    return sp.Matrix([
        -(sp.diff(P, x, 2).subs(x, 0) + sp.diff(P, x).subs(x, 0)),
        -sp.diff(P, x).subs(x, 0),
    ])


def main() -> None:
    for L in range(3, 13):
        for m in range(L - 1):
            h = L - m - 2
            vectors = []
            for initial in ((1, 0), (0, 1)):
                matrix, a, b, P, Q = make_channel(L, m, initial)
                assert abs(matrix.det()) == determinant_formula(L, h)

                defect = sp.expand(
                    -sp.diff(P, x, 3)
                    - 2 * sp.diff(P, x, 2)
                    + (x - 1) * sp.diff(P, x)
                )
                for r in range(m):
                    assert sp.diff(defect, x, r).subs(x, 0) == 0

                assert all(b[r] == 0 for r in range(L + 1, 2 * L - m))
                # The coefficients of e^{-x}P-Q are exactly b_r for r>L;
                # the preceding assertion is therefore the boundary-order
                # check without an expensive symbolic exponential expansion.
                vectors.append(airy_input(P))

                if h == 0:
                    assert all(value.is_Integer for value in a + b)

            assert sp.det(sp.Matrix.hstack(*vectors)) == -1

    print("two-parameter mixed Pade family and Pascal minor: passed")


if __name__ == "__main__":
    main()
