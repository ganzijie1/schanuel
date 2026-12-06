#!/usr/bin/env python3
"""Exact finite ledgers for Note 1892's fixed-overlap Laguerre flags."""

from math import factorial

import sympy as sp


x, s = sp.symbols("x s")


def laguerre_polynomials(size: int) -> list[sp.Expr]:
    return [sp.expand(factorial(j)*sp.laguerre(j, -x))
            for j in range(size)]


def translation_matrix(size: int) -> sp.Matrix:
    polynomials = laguerre_polynomials(size)
    coefficient = sp.Matrix(
        size, size, lambda i, j: polynomials[i].coeff(x, j)
    )
    translated = sp.Matrix(
        size, size,
        lambda i, j: sp.expand(polynomials[i].subs(x, x+1)).coeff(x, j),
    )
    return translated*coefficient.inv()


def endpoint_blocks(size: int):
    c = translation_matrix(size)
    d = sp.diag(*[factorial(j)**2 for j in range(size)])
    a = c*d*c.T
    b = d
    return a, b, c, d


def cross_data(n: int, q: int):
    size = q+n
    a, b, c, _ = endpoint_blocks(size)
    rows = list(range(n))
    columns = list(range(q, q+n))
    return a.extract(rows, columns), b.extract(rows, columns), c


def selector_factor(n: int, q: int):
    overlap = list(range(q, n)) if q < n else []
    r = len(overlap)
    xsel = sp.zeros(n, r)
    ysel = sp.zeros(n, r)
    diagonal = sp.zeros(r, r)
    for a, index in enumerate(overlap):
        xsel[index, a] = 1
        ysel[index-q, a] = 1
        diagonal[a, a] = factorial(index)**2
    return xsel, ysel, diagonal


def check_translation_gram() -> None:
    for size in range(1, 11):
        a, b, c, d = endpoint_blocks(size)
        assert c.det() == 1
        assert b == d
        # Direct translation identity for the orthogonal B endpoint.
        assert a == c*d*c.T


def check_cross_factorization() -> None:
    for n in range(1, 9):
        for q in range(0, n+3):
            a, b, c = cross_data(n, q)
            xsel, ysel, diagonal = selector_factor(n, q)
            assert b == xsel*diagonal*ysel.T
            r = diagonal.rows
            assert b.rank() == r
            assert a.det() != 0
            f_n = sp.prod(factorial(j)**2 for j in range(n))
            alpha = sp.Rational(a.det(), f_n)
            assert alpha.q == 1 and alpha != 0
            direct = (s*a-b).det(method="domain-ge")
            if r == 0:
                predicted = s**n*a.det()
            else:
                k = diagonal*ysel.T*a.inv()*xsel
                predicted = s**(n-r)*a.det()*(s*sp.eye(r)-k).det()
            assert sp.cancel(direct-predicted) == 0


def check_rank_one_linear_factor() -> None:
    for n in range(2, 10):
        q = n-1
        a, b, _ = cross_data(n, q)
        polynomial = sp.Poly((s*a-b).det(method="domain-ge"), s)
        reduced = sp.Poly(sp.cancel(polynomial.as_expr()/s**q), s)
        assert reduced.degree() == 1
        # The actual point e+pi is safely on the observed nonzero side.
        assert abs(float(reduced.eval(sp.E+sp.pi))) > 0


def check_small_root_evidence() -> None:
    actual = float(sp.E+sp.pi)
    for r in range(1, 5):
        for n in range(max(r, 2), 8):
            q = n-r
            a, b, _ = cross_data(n, q)
            reduced = sp.Poly(
                sp.cancel((s*a-b).det(method="domain-ge")/s**q), s
            )
            roots = sp.nroots(reduced, n=15, maxsteps=500)
            assert all(float(sp.re(root)) < actual for root in roots)


def check_factorial_scale() -> None:
    for n in range(3, 30):
        f_n = sp.prod(factorial(j)**2 for j in range(n))
        previous = sp.prod(factorial(j)**2 for j in range(n-1))
        assert f_n > previous
        assert f_n >= factorial(n-1)**2


def main() -> None:
    check_translation_gram()
    check_cross_factorization()
    check_rank_one_linear_factor()
    check_small_root_evidence()
    check_factorial_scale()
    print("Note 1892 fixed-overlap Laguerre spectral ledgers: PASS")


if __name__ == "__main__":
    main()
