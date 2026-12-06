#!/usr/bin/env python3
"""Checks for Note 1447's integral factorial-Schur remainder matrix."""

from math import factorial, prod

import sympy as sp


x = sp.symbols("x")


def falling(k):
    return sp.prod(x - a for a in range(k))


def data(D):
    multiplicities = [D - q + 1 for q in range(D + 1)]
    N = sum(multiplicities)
    node_polynomial = sp.prod((x - q) ** multiplicities[q]
                              for q in range(D + 1))

    # Columns of the unitriangular falling-factorial-to-monomial transform.
    falling_transform = sp.zeros(N)
    for k in range(N):
        poly = sp.Poly(falling(k), x)
        for degree in range(N):
            falling_transform[degree, k] = poly.nth(degree)
    falling_inverse = falling_transform.inv()

    def polynomial_column(polynomial):
        poly = sp.Poly(polynomial, x)
        monomial = sp.Matrix([poly.nth(degree) for degree in range(N)])
        return falling_inverse * monomial

    def remainder_column(k):
        remainder = sp.rem(falling(k), node_polynomial, domain=sp.ZZ)
        result = polynomial_column(remainder)
        assert all(value.q == 1 for value in result)
        return result

    base = sp.zeros(N)
    rows = []
    for q, multiplicity in enumerate(multiplicities):
        for derivative in range(multiplicity):
            rows.append((q, derivative))
    for row, (q, derivative) in enumerate(rows):
        for k in range(N):
            base[row, k] = sp.diff(falling(k), x, derivative).subs(x, q)

    degrees = sorted(i * (D + 1) + j
                     for i in range(D + 1) for j in range(D + 1 - i))
    remainder = sp.Matrix.hstack(*[remainder_column(k) for k in degrees])
    sparse = sp.Matrix.hstack(*[
        sp.Matrix([sp.diff(falling(k), x, derivative).subs(x, q)
                   for q, derivative in rows])
        for k in degrees
    ])

    # Multiplication by x in the quotient and its nonstationary recurrence.
    J = sp.Matrix.hstack(*[
        polynomial_column(sp.rem(x * falling(k), node_polynomial, domain=sp.ZZ))
        for k in range(N)
    ])

    return multiplicities, degrees, base, remainder, sparse, J, remainder_column


def vandermonde_factor(D, multiplicities):
    within = prod(factorial(p)
                  for multiplicity in multiplicities
                  for p in range(multiplicity))
    cross = prod((r - q) ** (multiplicities[q] * multiplicities[r])
                 for q in range(D + 1) for r in range(q + 1, D + 1))
    return within * cross


def main():
    for D in range(1, 4):
        multiplicities, degrees, H, C, M, J, column = data(D)
        V = vandermonde_factor(D, multiplicities)
        assert M == H * C
        assert abs(int(H.det())) == V
        psi_from_sparse = abs(int(M.det())) // V
        assert abs(int(C.det())) == psi_from_sparse

        max_degree = max(degrees)
        columns = [column(k) for k in range(max_degree + 2)]
        for k in range(max_degree + 1):
            assert columns[k + 1] == (J - k * sp.eye(J.rows)) * columns[k]

    # At D=2 the residual has no prime overlap with the clearing quotient.
    D = 2
    multiplicities, degrees, H, C, M, J, column = data(D)
    K = prod(factorial(k) for k in degrees)
    V = vandermonde_factor(D, multiplicities)
    Q = K // V
    psi = abs(int(C.det()))
    assert Q == 12960
    assert psi == 11
    assert sp.gcd(Q, psi) == 1

    print("PASS: Psi_D is the determinant of the integral remainder matrix")


if __name__ == "__main__":
    main()
