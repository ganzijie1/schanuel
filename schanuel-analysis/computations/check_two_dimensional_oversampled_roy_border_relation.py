"""Low-memory exact checks for the two-dimensional Roy border audit."""

from __future__ import annotations

from fractions import Fraction
from math import factorial

import sympy as sp


Z, W, U, V = sp.symbols("Z W U V")
s, d = sp.symbols("s d")


def derivation(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, Z) + W * sp.diff(poly, W))


def shift(poly: sp.Expr) -> sp.Expr:
    return sp.expand(poly.subs({Z: Z + U, W: 2 * W}, simultaneous=True))


def d_minus(poly: sp.Expr, eigenvalue: int) -> sp.Expr:
    return sp.expand(derivation(poly) - eigenvalue * poly)


def s_minus(poly: sp.Expr, eigenvalue: int) -> sp.Expr:
    return sp.expand(shift(poly) - eigenvalue * poly)


def apply_split_return(
    poly: sp.Expr, additive_degree: int, d_modes: tuple[int, ...], s_modes: tuple[int, ...]
) -> sp.Expr:
    answer = poly
    for _ in range(additive_degree):
        answer = derivation(answer)
    for mode in d_modes:
        for _ in range(additive_degree + 1):
            answer = d_minus(answer, mode)
    for mode in s_modes:
        for _ in range(additive_degree + 1):
            answer = s_minus(answer, 2**mode)
    return sp.expand(answer.subs({Z: V, W: 3}))


def fat_point_matrix(A: int, B: int, M: int, K: int) -> sp.Matrix:
    monomials = [s**m * d**k for m in range(M + 1) for k in range(K + 1)]
    rows = []
    for mode in range(1, B + 1):
        point = {s: 2**mode, d: mode}
        for s_order in range(A + 1):
            for d_order in range(A + 1 - s_order):
                rows.append(
                    [
                        sp.diff(monomial, s, s_order, d, d_order).subs(point)
                        for monomial in monomials
                    ]
                )
    return sp.Matrix(rows)


def run() -> None:
    test_poly = Z**3 * W**2 + 2 * Z**2 * W + 5 * Z + 7 * W**2
    assert sp.expand(shift(derivation(test_poly)) - derivation(shift(test_poly))) == 0
    print("S_U and D commute exactly")

    A = 2
    B = 2
    poly = sum(
        (1 + 2 * i + 3 * j) * Z**i * W**j
        for i in range(A + 1)
        for j in range(B + 1)
    )
    leading = 1 + 2 * A
    d_modes = (1,)
    s_modes = (2,)
    returned = apply_split_return(poly, A, d_modes, s_modes)
    expected = (
        factorial(A)
        * leading
        * (-1) ** (A + 1)
        * (1 - 2**2) ** (A + 1)
    )
    assert sp.expand(returned - expected) == 0
    formal = d**A * (d - 1) ** (A + 1) * (s - 4) ** (A + 1)
    assert sp.Poly(formal, s, d).degree(s) == A + 1
    assert sp.Poly(formal, s, d).degree(d) == 2 * A + 1
    print(f"exact split return={int(returned)} support=(M,K)=({A+1},{2*A+1})")

    A, B, M, K = 4, 2, 2, 5
    conditions = fat_point_matrix(A, B, M, K)
    unknowns = (M + 1) * (K + 1)
    naive_count = (A + 1) * (B + 1)
    assert unknowns == 18 > naive_count == 15
    assert K < B * (A + 1 - M)
    assert conditions.rank() == unknowns
    print(
        f"fat-point no-go: unknowns={unknowns}>R={naive_count}, "
        f"condition-rank={conditions.rank()}"
    )

    a_exp = Fraction(6, 5)
    b_exp = Fraction(1, 2)
    m_exp = Fraction(3, 5)
    k_exp = Fraction(49, 40)
    u_exp = Fraction(13, 10)
    assert m_exp + k_exp == Fraction(73, 40)
    assert a_exp + b_exp == Fraction(17, 10)
    assert m_exp + k_exp > a_exp + b_exp
    assert max(k_exp, b_exp + m_exp) < a_exp + b_exp
    assert a_exp < u_exp
    assert b_exp + m_exp < u_exp
    assert b_exp + k_exp == Fraction(69, 40) > u_exp
    print(
        "active exponents: MK=73/40>AB=17/10; "
        "A=6/5, BM=11/10 subcritical; BK=69/40 supercritical"
    )
    print("all two-dimensional Roy border-relation checks passed")


if __name__ == "__main__":
    run()
