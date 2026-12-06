#!/usr/bin/env python3
"""Exact audits for Note 1889's mixed e+pi Hankel machine."""

from math import factorial, gcd

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


S, x = sp.symbols("S x")


def derangement(n):
    return int(sp.subfactorial(n))


def moment(n):
    return (-1) ** n * (derangement(n) * S - factorial(n))


def blocks(N):
    B = sp.Matrix(
        N, N, lambda i, j: (-1) ** (i + j) * factorial(i + j)
    )
    P = sp.Matrix(
        N, N, lambda i, j: sp.binomial(i, j) if j <= i else 0
    )
    A = P * B * P.T
    return A, B, P


def laguerre_change(N):
    polys = [
        sp.expand(factorial(n) * sp.laguerre(n, -x)) for n in range(N)
    ]
    # Rows are the coefficients of the monic integral Laguerre polynomials.
    U = sp.Matrix(N, N, lambda i, j: polys[i].coeff(x, j))
    return polys, U


def vp_factorial(n, p):
    ans = 0
    while n:
        n //= p
        ans += n
    return ans


def predicted_content(N):
    ans = 1
    for j in range(N):
        ans *= factorial(j // 2) ** 2
    return ans


def main():
    for N in range(1, 11):
        A, B, P = blocks(N)
        H = sp.Matrix(N, N, lambda i, j: moment(i + j))
        assert H == S * A - B
        assert P.det() == 1

        polys, U = laguerre_change(N)
        D = sp.diag(*[factorial(j) ** 2 for j in range(N)])
        assert U.det() == 1
        assert U * B * U.T == D

        snf_b = smith_normal_form(B, domain=ZZ)
        snf_a = smith_normal_form(A, domain=ZZ)
        expected = [factorial(j) ** 2 for j in range(N)]
        assert [abs(int(snf_b[j, j])) for j in range(N)] == expected
        assert [abs(int(snf_a[j, j])) for j in range(N)] == expected

        det = sp.Poly(H.det(method="domain-ge"), S)
        F = sp.prod(factorial(j) ** 2 for j in range(N))
        assert det.nth(N) == F
        assert det.nth(0) == (-1) ** N * F

        # Divided powers x^i/i! scale the determinant by the exact factor F.
        divided = sp.diag(*[sp.Rational(1, factorial(j)) for j in range(N)])
        assert sp.cancel((divided * H * divided).det() - det.as_expr() / F) == 0

        # Finite evidence for the stronger primitive-content pattern.
        content = 0
        for coefficient in det.all_coeffs():
            content = gcd(content, abs(int(coefficient)))
        assert content == predicted_content(N)

    # Check the exact moment formulas directly on arbitrary test polynomials.
    for degree in range(9):
        poly = sum((j + 2) * (-1) ** j * x**j for j in range(degree + 1))
        q = sum(
            (-1) ** r * sp.diff(poly, x, r) for r in range(degree + 1)
        )
        a_endpoint = sp.expand(q).subs(x, 1)
        q0 = sp.expand(q).subs(x, 0)
        a_moments = sum(
            poly.coeff(x, n) * (-1) ** n * derangement(n)
            for n in range(degree + 1)
        )
        b_moments = sum(
            poly.coeff(x, n) * (-1) ** n * factorial(n)
            for n in range(degree + 1)
        )
        assert a_endpoint == a_moments
        assert q0 == b_moments

    # Audit the closed prime-valuation ledger for each endpoint determinant.
    for N in range(1, 30):
        for p in (2, 3, 5, 7, 11):
            direct = 0
            value = 1
            for j in range(N):
                value *= factorial(j) ** 2
                direct += 2 * vp_factorial(j, p)
            probe, counted = value, 0
            while probe % p == 0:
                probe //= p
                counted += 1
            assert counted == direct

    print("PASS: Note 1889 mixed moments, determinants, and endpoint Smith forms")


if __name__ == "__main__":
    main()
