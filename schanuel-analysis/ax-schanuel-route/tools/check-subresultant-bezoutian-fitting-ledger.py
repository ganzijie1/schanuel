#!/usr/bin/env python3
"""Exact computational-algebra ledgers for Note 1632."""

import math

import sympy as sp


X, T, Y = sp.symbols("X T Y")
alpha = sp.symbols("alpha", nonzero=True)


def dense_polynomial(dx: int, dy: int, shift: int) -> sp.Expr:
    result = 0
    for i in range(dx + 1):
        result += (i + shift) * X**i * (1 + shift * Y**dy)
        result += (2 * i + shift) * X**i * Y ** (i % (dy + 1))
    return sp.expand(result)


def generic_sharpness_and_subresultants() -> None:
    cases = [(2, 2, 2, 1), (3, 2, 1, 2), (2, 3, 2, 2), (3, 3, 2, 1)]
    for d, a, e, b in cases:
        relation = dense_polynomial(d, e, 2)
        auxiliary = dense_polynomial(a, b, 3)
        resultant = sp.resultant(relation, auxiliary, X)
        assert resultant != 0
        assert sp.degree(resultant, Y) == d * b + a * e

        subresultants = sp.subresultants(relation, auxiliary, X)[2:]
        for subresultant in subresultants:
            k = int(sp.degree(subresultant, X))
            bound = (a - k) * e + (d - k) * b
            assert sp.degree(subresultant, Y) <= bound


def sparse_binomial_resultant() -> None:
    cases = [(2, 3, 2, 1), (4, 2, 1, 3), (3, 6, 2, 1)]
    c = sp.symbols("c", nonzero=True)
    for d, a, e, b in cases:
        g = math.gcd(d, a)
        relation = X**d - Y**e
        auxiliary = X**a - c * Y**b
        resultant = sp.factor(sp.resultant(relation, auxiliary, X))
        model = (c ** (d // g) * Y ** (b * d // g) - Y ** (e * a // g)) ** g
        assert sp.simplify(resultant / model) in (1, -1)
        assert sp.degree(resultant, Y) == max(d * b, a * e)


def tangent_ledger() -> None:
    for d in range(2, 7):
        for e in range(1, 5):
            relation = X**d - Y**e
            derivative = sp.diff(relation, X) + alpha * Y * sp.diff(relation, Y)
            assert sp.degree(derivative, X) == d - 1
            assert sp.degree(derivative, Y) == e
            tangent_resultant = sp.resultant(relation, derivative, X)
            assert sp.degree(tangent_resultant, Y) == d * e
            assert d * e <= (2 * d - 1) * e


def bezoutian_determinant() -> None:
    relation = X**3 + (Y + 1) * X**2 + Y**2 * X + 1
    auxiliary = 2 * X**3 + Y * X**2 + (Y + 2) * X + 3
    numerator = sp.expand(
        relation * auxiliary.subs(X, T)
        - relation.subs(X, T) * auxiliary
    )
    quotient = sp.cancel(numerator / (X - T))
    bezout = sp.zeros(3, 3)
    polynomial = sp.Poly(quotient, X, T)
    for (i, j), coefficient in polynomial.terms():
        if i < 3 and j < 3:
            bezout[i, j] = coefficient
    determinant = sp.factor(bezout.det())
    resultant = sp.factor(sp.resultant(relation, auxiliary, X))
    assert sp.simplify(determinant / resultant) in (1, -1)


def multiplication_norm() -> None:
    # Monic quadratic relation: multiplication by A on basis 1,X.
    relation = X**2 + Y * X + (Y + 1)
    auxiliary = X + Y**2 + 2

    columns = []
    for basis_element in (1, X):
        remainder = sp.rem(auxiliary * basis_element, relation, X)
        columns.append([sp.expand(remainder).coeff(X, i) for i in range(2)])
    multiplication = sp.Matrix(2, 2, lambda i, j: columns[j][i])
    determinant = sp.factor(multiplication.det())
    resultant = sp.factor(sp.resultant(relation, auxiliary, X))
    assert sp.simplify(determinant - resultant) == 0


def constant_resultant_example() -> None:
    relation = X**3 + Y**2 * X + Y + 1
    multiplier = X**2 + Y**3 + 2
    auxiliary = 1 + multiplier * relation

    # Check the defining Sylvester determinant directly.  Some SymPy
    # versions have a sign regression in the PRS shortcut when replacing
    # 1 by 1+B*P raises the formal degree of the second polynomial.
    first = sp.Poly(relation, X)
    second = sp.Poly(sp.expand(auxiliary), X)
    d, a = first.degree(), second.degree()
    first_coefficients = first.all_coeffs()
    second_coefficients = second.all_coeffs()
    rows = []
    for shift in range(a):
        rows.append(
            [0] * shift
            + first_coefficients
            + [0] * (a - 1 - shift)
        )
    for shift in range(d):
        rows.append(
            [0] * shift
            + second_coefficients
            + [0] * (d - 1 - shift)
        )
    assert sp.factor(sp.Matrix(rows).det()) == 1


if __name__ == "__main__":
    generic_sharpness_and_subresultants()
    sparse_binomial_resultant()
    tangent_ledger()
    bezoutian_determinant()
    multiplication_norm()
    constant_resultant_example()
    print("subresultant/Bezoutian/Fitting ledger checks: PASS")
