"""Symbolic checks for the circuit-tangent Padé lift in Note 834."""

import sympy as sp


x = sp.symbols("x")


def pade(n: int):
    return sp.expand(sum(
        sp.factorial(2 * n - j) // sp.factorial(n)
        * sp.binomial(n, j) * x**j
        for j in range(n + 1)
    ))


def quotient_vector(P):
    return sp.Matrix([-(sp.diff(P, x, 2) + sp.diff(P, x)), -sp.diff(P, x)])


def main() -> None:
    coefficients = sp.symbols("c0:9")
    P = sum(c * x**i for i, c in enumerate(coefficients))
    r = -(sp.diff(P, x, 2) + sp.diff(P, x))
    q = -sp.diff(P, x)

    # D_delta(P e0 + r e1 + q e2).
    e0 = sp.expand(sp.diff(P, x) + q)
    e1 = sp.expand(sp.diff(r, x) + r - x * q)
    e2 = sp.expand(sp.diff(q, x) - r + q)
    expected = sp.expand(-sp.diff(P, x, 3) - 2 * sp.diff(P, x, 2)
                         + (x - 1) * sp.diff(P, x))
    assert e0 == 0
    assert e2 == 0
    assert sp.expand(e1 - expected) == 0

    for n in range(2, 10):
        current, previous = pade(n), pade(n - 1)
        determinant = sp.expand(sp.det(sp.Matrix.hstack(
            quotient_vector(current), quotient_vector(previous))))
        assert sp.degree(determinant, x) == 2 * n - 4
        assert sp.LC(sp.Poly(determinant, x)) == n * (n - 1)

    print("circuit-tangent lift, Airy defect, and primitive Pade input: passed")


if __name__ == "__main__":
    main()

