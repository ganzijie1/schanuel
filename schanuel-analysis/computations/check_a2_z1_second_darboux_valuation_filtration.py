"""Checks for the second-Darboux valuation filtration.

The small exact sizes guard all-order symbolic identities and exhibit the
forced rank losses.  They are not an all-n nonvanishing proof.
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def toeplitz_data(n: int):
    J = sp.diag(*range(n))
    D = sp.zeros(n)
    H = sp.zeros(n)
    for i in range(n):
        for j in range(n):
            if i != j:
                H[i, j] = sp.Rational(1, sp.Rational(2) ** (i - j) - 1)
                D[i, j] = (i - j) * H[i, j]
        H[i, i] = sum(
            sp.Rational(1, 1 - sp.Rational(2) ** (k - i))
            for k in range(n)
            if k != i
        )
    K = H + D * H * D.inv()
    E = J * K - K * J
    return J, D, H, E


def valuation_unit(value, prime: int) -> tuple[int, int]:
    numerator, denominator = sp.fraction(sp.cancel(value))
    numerator = int(numerator)
    denominator = int(denominator)
    valuation = 0
    while numerator and numerator % prime == 0:
        numerator //= prime
        valuation += 1
    while denominator % prime == 0:
        denominator //= prime
        valuation -= 1
    unit = numerator % prime * pow(denominator % prime, -1, prime) % prime
    return valuation, unit


def reduction(matrix: sp.Matrix, prime: int, shift: int = 0) -> sp.Matrix:
    entries = []
    for value in matrix:
        if value == 0:
            entries.append(0)
            continue
        valuation, unit = valuation_unit(value, prime)
        assert valuation >= shift
        entries.append(unit if valuation == shift else 0)
    return sp.Matrix(matrix.rows, matrix.cols, entries)


def polar_block(size: int, d=sp.Symbol("d", nonzero=True)) -> sp.Matrix:
    P = sp.ones(size) - sp.eye(size)
    N = sp.diag(*range(size))
    G = sp.zeros(size)
    for i in range(size):
        for j in range(size):
            if i != j:
                G[i, j] = sp.Rational(1, i - j)
        G[i, i] = sum(sp.Rational(1, i - j) for j in range(size) if i != j)
    K = G + P * G * P.inv()
    return sp.simplify(d * (N * K - K * N))


def even_layer_formula(d: int, prime: int, zeta: int = 2):
    inverse_d = pow(d, -1, prime)
    A = sp.zeros(d)
    B = sp.zeros(d)
    for r in range(d):
        for s in range(d):
            if r == s:
                continue
            h = r - s
            if h >= 0:
                power = pow(zeta, h, prime)
            else:
                power = pow(pow(zeta, -h, prime), -1, prime)
            common = (
                2
                * (h % prime)
                * inverse_d
                * pow((power - 1) % prime, -1, prime)
            ) % prime
            A[r, s] = common * ((d - h) % prime) % prime
            B[r, s] = common * ((d + h) % prime) % prime
    return A, B


def check_toeplitz_coordinates(n: int) -> None:
    J, D, H, E = toeplitz_data(n)
    V = sp.Matrix([[sp.Integer(2) ** (i * j) for j in range(n)] for i in range(n)])
    T = V * J * V.inv()
    C = J * T - T * J
    x = sp.Symbol("x")
    polynomial = sp.prod(x - 2**r for r in range(n))
    z = [2**j * sp.diff(polynomial, x).subs(x, 2**j) for j in range(n)]
    Z = sp.diag(*z)
    assert sp.simplify(Z.inv() * C * Z - D) == sp.zeros(n)
    assert sp.simplify(Z.inv() * T * Z - H) == sp.zeros(n)
    original_E = J * (T + C * T * C.inv()) - (T + C * T * C.inv()) * J
    assert sp.simplify(Z.inv() * original_E * Z - E) == sp.zeros(n)


def main() -> None:
    for n in range(3, 7):
        check_toeplitz_coordinates(n)

    d = sp.Symbol("d", nonzero=True)
    assert polar_block(2, d) == sp.zeros(2)
    block_3 = polar_block(3, d)
    assert sp.factor(block_3.det()) == -2 * d**3

    # Symbolic cross-block computation for the even constant layer.
    h, x = sp.symbols("h x", nonzero=True)
    P = sp.Matrix([[0, 1], [1, 0]])
    G = sp.Matrix([[-1, -1], [1, 1]])
    N = sp.diag(0, 1)
    ones = sp.ones(2, 1)
    t = sp.Matrix([0, 1])
    D0 = (h * sp.ones(2) + d * (t * ones.T - ones * t.T)) / (x - 1)
    H0 = sp.ones(2) / (x - 1)
    K0 = sp.simplify(H0 + P * H0 * P + (D0 * G * P + G * D0 * P) / d)
    E0 = sp.simplify((h * sp.eye(2) + d * N) * K0 - K0 * (d * N))
    expected = sp.Matrix(
        [
            [2 * h * (d - h) / (d * (x - 1))] * 2,
            [2 * h * (d + h) / (d * (x - 1))] * 2,
        ]
    )
    assert sp.simplify(E0 - expected) == sp.zeros(2)

    # Exact p-adic reductions: odd orders have only the size-three polar
    # block; even orders start with the forced [A A; B B] constant layer.
    for n, d_value, prime in ((5, 2, 3), (9, 4, 5)):
        _, _, _, E = toeplitz_data(n)
        pi = 2**d_value - 1
        polar = reduction(pi * E, prime)
        assert DomainMatrix.from_list(polar.tolist(), sp.GF(prime)).rank() == 3

    for n, d_value, prime in ((6, 3, 7), (8, 4, 5), (10, 5, 31)):
        _, _, _, E = toeplitz_data(n)
        constant = reduction(E, prime)
        A, B = even_layer_formula(d_value, prime)
        expected_constant = A.row_join(A).col_join(B.row_join(B))
        assert constant == expected_constant
        domain = DomainMatrix.from_list(constant.tolist(), sp.GF(prime))
        assert domain.rank() == d_value

        # Finite regression for the next effective map, not an all-d proof.
        A_inverse = A.inv_mod(prime)
        left_first = (-B * A_inverse).applyfunc(lambda value: value % prime)
        right = sp.eye(d_value).col_join(-sp.eye(d_value))
        first_difference = reduction(E * right, prime, shift=1)
        effective = (
            left_first * first_difference[:d_value, :]
            + first_difference[d_value:, :]
        ).applyfunc(lambda value: value % prime)
        assert DomainMatrix.from_list(effective.tolist(), sp.GF(prime)).det() != 0

    print("A2 second-Darboux valuation-filtration checks passed; all-order E remains open.")


if __name__ == "__main__":
    main()
