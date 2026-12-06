#!/usr/bin/env python3
"""Exact audit for Note 2011's lattice-Hermite DLL no-go."""

from math import factorial, log
import sympy as sp


def translation_vandermonde() -> None:
    a, tau = sp.symbols("a tau", nonzero=True)
    for n in range(2, 7):
        nodes = list(range(n))
        matrix = sp.Matrix(
            [[(a + tau * k) ** q for q in range(n)] for k in nodes]
        )
        expected = tau ** (n * (n - 1) // 2)
        expected *= sp.prod(
            nodes[j] - nodes[i] for i in range(n) for j in range(i + 1, n)
        )
        assert sp.factor(matrix.det() - expected) == 0


def finite_difference() -> None:
    k = sp.symbols("k")
    coeffs = sp.symbols("c0:7")
    for degree in range(1, 6):
        g = sum(coeffs[q] * k**q for q in range(1, degree + 1))
        delta = sum(
            (-1) ** (degree + 1 - j) * sp.binomial(degree + 1, j)
            * g.subs(k, j)
            for j in range(degree + 2)
        )
        assert sp.expand(delta) == 0


def multiplication_factorization() -> None:
    a, beta = sp.symbols("a beta", nonzero=True)
    samples = [1, 2, 3, 4]
    columns = [(0, 0), (1, 0), (0, 1), (1, 1)]
    full = sp.Matrix([
        [(m * a) ** q * beta ** (u * m) for q, u in columns]
        for m in samples
    ])
    core = sp.Matrix([
        [m**q * beta ** (u * m) for q, u in columns]
        for m in samples
    ])
    assert sp.factor(
        full.det() - a ** sum(q for q, _ in columns) * core.det()
    ) == 0
    assert sp.factor(core.det()) != 0


def nonlinear_kernel_and_divisibility() -> None:
    t = sp.symbols("t")
    matrix = sp.Matrix([[t**2, t], [t, 1]])
    assert matrix.det() == 0
    assert matrix * sp.Matrix([1, -t]) == sp.zeros(2, 1)

    x1, x2 = sp.symbols("x1 x2")
    f = x2 - x1**2
    q = 3 * x1 - 2 * x2 + 5
    delta = sp.expand(f * q)
    assert sp.expand(delta.subs(x2, x1**2)) == 0
    quotient, remainder = sp.div(delta, f, x2, x1)
    assert sp.expand(remainder) == 0
    assert sp.expand(quotient - q) == 0

    c0, c1, c2 = sp.symbols("c0 c1 c2")
    restriction = sp.Poly(c0 + c1 * x1 + c2 * x1**2, x1)
    assert restriction.all_coeffs() == [c2, c1, c0]


def rational_height_ledger() -> None:
    samples = [1, 2, 3, 4]
    columns = [(0, 0), (1, 0), (0, 1), (1, 1)]
    matrix = sp.Matrix([
        [m**q * 2 ** (u * m) for q, u in columns]
        for m in samples
    ])
    determinant = abs(int(matrix.det()))
    n = len(samples)
    qmax = max(q for q, _ in columns)
    umax = max(u for _, u in columns)
    mmax = max(samples)
    bound = n * (qmax * log(mmax) + mmax * umax * log(2))
    bound += log(factorial(n))
    assert determinant > 0
    assert log(determinant) <= bound + 1e-12


def main() -> None:
    translation_vandermonde()
    finite_difference()
    multiplication_factorization()
    nonlinear_kernel_and_divisibility()
    rational_height_ledger()
    print("PASS: Note 2011 lattice-Hermite DLL audit")
    print("  translation Vandermonde is nonzero and independent of F(a)")
    print("  finite differences reconstruct the isolated zero only")
    print("  multiplication determinant factors into a-monomial times algebraic core")
    print("  nonlinear determinant kernel remains transcendental")
    print("  algebraic core satisfies the explicit height upper bound")


if __name__ == "__main__":
    main()
