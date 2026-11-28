"""Exact checks for C_B(D)^r spectral-annihilator descent."""

from __future__ import annotations

import sympy as sp

Z, W, T = sp.symbols("Z W T")


def D(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def apply_polynomial(coefficients: list[int], poly: sp.Expr) -> sp.Expr:
    derivatives = [poly]
    for _ in range(1, len(coefficients)):
        derivatives.append(D(derivatives[-1]))
    return sp.expand(sum(coefficient * derivative for coefficient, derivative in zip(coefficients, derivatives)))


def verify(A: int, B: int, rounds: int) -> None:
    P = sum(
        (1 + 2 * i - 3 * j + i * j) * Z**i * W**j
        for j in range(B + 1)
        for i in range(A + 1)
    )
    characteristic = sp.Poly(sp.prod(T - j for j in range(B + 1)), T)
    coefficients = [int(characteristic.coeff_monomial(T**degree)) for degree in range(B + 2)]
    transformed = P
    for step in range(1, rounds + 1):
        transformed = apply_polynomial(coefficients, transformed)
        assert sp.Poly(transformed, Z, W).degree(Z) == A - step

    powered = sp.Poly(characteristic.as_expr() ** rounds, T)
    powered_coefficients = [
        int(powered.coeff_monomial(T**degree)) for degree in range(powered.degree() + 1)
    ]
    direct = apply_polynomial(powered_coefficients, P)
    assert sp.expand(direct - transformed) == 0
    l1 = sum(abs(value) for value in powered_coefficients)
    assert l1 <= sp.factorial(B + 1) ** rounds
    print(
        f"A={A} B={B} rounds={rounds} degree={sp.Poly(transformed,Z,W).degree(Z)} "
        f"operator_degree={powered.degree()} l1={l1}"
    )


if __name__ == "__main__":
    for case in ((3, 2, 1), (5, 2, 3), (5, 3, 2), (7, 4, 3)):
        verify(*case)

