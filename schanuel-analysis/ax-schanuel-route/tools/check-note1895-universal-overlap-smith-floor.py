#!/usr/bin/env python3
"""Exact audits for Note 1895's universal overlap Smith floor."""

from itertools import combinations
from math import factorial, gcd

import sympy as sp


x, s = sp.symbols("x s")


def translation_matrix(size):
    polynomials = [sp.expand(factorial(j) * sp.laguerre(j, -x))
                   for j in range(size)]
    coeff = sp.Matrix(size, size,
                      lambda i, j: polynomials[i].coeff(x, j))
    shifted = sp.Matrix(size, size,
                        lambda i, j: sp.expand(
                            polynomials[i].subs(x, x + 1)).coeff(x, j))
    return shifted * coeff.inv()


def endpoint_blocks(size):
    c = translation_matrix(size)
    d = sp.diag(*[factorial(j) ** 2 for j in range(size)])
    return c * d * c.T, d


def factorial_smith(m):
    out = 1
    for a in range(m):
        out *= factorial(a) ** 2
    return out


def smith_floor(n, overlap):
    hs = []
    for k in range(len(overlap) + 1):
        value = factorial_smith(n - k)
        for a in overlap[:k]:
            value *= factorial(a) ** 2
        hs.append(value)
    out = 0
    for value in hs:
        out = gcd(out, value)
    return out, hs


def check_pair(I, J, full_a, full_b):
    n = len(I)
    overlap = sorted(set(I) & set(J))
    r = len(overlap)
    a = full_a.extract(I, J)
    b = full_b.extract(I, J)
    determinant = sp.Poly((s * a - b).det(method="domain-ge"), s)
    assert all(c == 0 for c in determinant.all_coeffs()[-(n-r):]) if n > r else True
    reduced = sp.Poly(sp.cancel(determinant.as_expr() / s ** (n-r)), s)
    floor, hs = smith_floor(n, overlap)
    coefficients = list(reversed([int(v) for v in reduced.all_coeffs()]))
    # coefficients[k] is that of s^k; p_{r-k} corresponds to s^(r-k).
    for k in range(r + 1):
        coefficient = int(reduced.coeff_monomial(s ** (r-k)))
        assert coefficient % hs[k] == 0
    content = abs(sp.gcd_list(reduced.all_coeffs()))
    assert content % floor == 0


def main():
    size = 11
    full_a, full_b = endpoint_blocks(size)

    # Consecutive shifted flags.
    for n in range(1, 7):
        for q in range(0, 5):
            check_pair(list(range(n)), list(range(q, q+n)), full_a, full_b)

    # One-gap/two-block flags and a few genuinely irregular flags.
    samples = [
        ([0, 1, 2, 3], [0, 1, 4, 5]),
        ([0, 1, 2, 3, 4], [0, 1, 4, 5, 6]),
        ([0, 2, 3, 6], [1, 2, 5, 6]),
        ([1, 3, 4, 7], [0, 3, 6, 7]),
    ]
    for I, J in samples:
        check_pair(I, J, full_a, full_b)

    # The Smith floor is strict already for the advertised small example.
    I, J = list(range(3)), list(range(1, 4))
    a = full_a.extract(I, J)
    b = full_b.extract(I, J)
    reduced = sp.Poly(sp.cancel((s*a-b).det() / s), s)
    floor, _ = smith_floor(3, [1, 2])
    assert floor == 1
    assert abs(sp.gcd_list(reduced.all_coeffs())) == 2

    print("Note 1895 universal overlap Smith-floor ledgers: PASS")


if __name__ == "__main__":
    main()
