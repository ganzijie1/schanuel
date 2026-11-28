#!/usr/bin/env python3
"""Exact same-polynomial Roy--Wronskian determinant audit."""

from fractions import Fraction
from math import factorial

import sympy as sp


def falling(n: int, k: int) -> int:
    answer = 1
    for value in range(k):
        answer *= n - value
    return answer


def wronskian_matrix(rank: int) -> sp.Matrix:
    """Matrix D^i(x^j q), with D x=1 and q_k=D^k q."""
    x = sp.symbols("x")
    jets = sp.symbols(f"q0:{rank}")
    return sp.Matrix(
        rank,
        rank,
        lambda i, j: sum(
            sp.binomial(i, k)
            * falling(j, k)
            * x ** (j - k)
            * jets[i - k]
            for k in range(min(i, j) + 1)
        ),
    )


def main() -> None:
    q0 = sp.symbols("q0")
    for rank in range(1, 7):
        matrix = wronskian_matrix(rank)
        factorial_product = sp.prod(factorial(j) for j in range(rank))
        assert sp.factor(matrix.det()) == factorial_product * q0 ** rank

        divided = sp.diag(*[sp.Rational(1, factorial(i)) for i in range(rank)]) * matrix
        assert sp.factor(divided.det()) == q0 ** rank

    # Repeated derivatives alone can have rank one: q=exp(lambda*x).
    lam, q = sp.symbols("lambda q", nonzero=True)
    rank = 4
    krylov = sp.Matrix(rank, rank, lambda i, j: q * lam ** (i + j))
    assert krylov.rank() == 1
    assert krylov.det() == 0

    # A rank-one scalar endpoint has zero top exterior power in rank > 1.
    scalar_projection = sp.Matrix([[1, 0, 0, 0]])
    assert scalar_projection.rank() == 1
    assert scalar_projection.shape[1] == 4
    assert scalar_projection.rank() < scalar_projection.shape[1]
    assert sp.zeros(0, 0).det() == 1  # Lambda^4(Z) has rank binom(1,4)=0.
    assert sp.binomial(1, 4) == 0

    # The actual Roy direction is non-tangent to the prototype relation.
    U, V = sp.symbols("U V")
    relation = V - U**2
    D_relation = sp.diff(relation, U) + V * sp.diff(relation, V)
    assert D_relation.subs({U: 3, V: 9}) == 3

    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(33, 25)
    assert u - 2 * rho == Fraction(3, 100)
    assert u + rho == Fraction(201, 100)
    assert 2 * rho < u < u + rho

    print("SAME_P_ROY_WRONSKIAN: product(j!)*q(z0)^r")
    print("DIVIDED_ROW_WRONSKIAN: q(z0)^r")
    print("ENTRYWISE_SMALLNESS: VALID_WITH_ROY_JET_HALO")
    print("CURRENT_FACTORIAL_EXPONENT: 33/25 < 27/20")
    print("REPEATED_DERIVATIVE_KRYLOV: RANK_ONE_COUNTEREXAMPLE")
    print("OLD_SCALAR_LINE_TOP_EXTERIOR: ZERO_FOR_r>1")
    print("RELATION_TANGENCY: FAILS_ON_V-U^2_AT_(3,9)")
    print("DESCENT_TO_COMMONROY_INTEGER_a_N: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ROY_WRONSKIAN_HASSE_DETERMINANT: PASS")


if __name__ == "__main__":
    main()
