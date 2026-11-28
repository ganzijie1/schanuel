#!/usr/bin/env python3
"""Exact checks for the selected primitive-boundary / Schur identity."""

from fractions import Fraction
from itertools import combinations
from math import gcd

import sympy as sp


def maximal_minor_gcd(matrix: sp.Matrix) -> int:
    rows, cols = matrix.shape
    assert rows <= cols
    value = 0
    for js in combinations(range(cols), rows):
        value = gcd(value, abs(int(matrix[:, js].det())))
    return value


def conditional_schur(A: sp.Matrix, B: sp.Matrix, H: sp.Matrix) -> sp.Matrix:
    Hinv = H.inv()
    sigma = A * Hinv * A.T
    return sp.simplify(
        B * Hinv * B.T
        - B * Hinv * A.T * sigma.inv() * A * Hinv * B.T
    )


def check_general_identity() -> None:
    # Non-diagonal positive definite integral Gram and a nontrivial full frame.
    H = sp.Matrix([[3, 1, 0, 0], [1, 4, 1, 0], [0, 1, 5, 1], [0, 0, 1, 3]])
    A = sp.Matrix([[1, 2, 0, 1], [0, 1, 1, 3]])
    B = sp.Matrix([[2, 0, 1, 0], [1, 1, 0, 2]])
    M = A.col_join(B)
    assert H.is_positive_definite and M.det() != 0
    delta = maximal_minor_gcd(A)
    C = conditional_schur(A, B, H)

    lhs_squared = sp.Rational(M.det() ** 2, delta ** 2)
    boundary_squared = sp.det(H) * sp.det(A * H.inv() * A.T) / delta**2
    rhs_squared = sp.factor(boundary_squared * sp.det(C))
    assert sp.factor(lhs_squared - rhs_squared) == 0

    # These nullspace columns are already a saturated integral kernel basis.
    K = sp.Matrix([[2, 5], [-1, -3], [1, 0], [0, 1]])
    assert A * K == sp.zeros(2)
    assert abs(int((B * K).det())) == abs(int(M.det())) // delta
    assert sp.factor((B * K).det() ** 2 / sp.det(K.T * H * K) - sp.det(C)) == 0


def check_cauchy_binet() -> None:
    A = sp.Matrix([[2, 1, 0, 3], [0, 1, 2, 1]])
    delta = maximal_minor_gcd(A)
    primitive_energy = sum(
        sp.Rational(A[:, js].det() ** 2, delta**2)
        for js in combinations(range(A.cols), A.rows)
    )
    assert primitive_energy == sp.det(A * A.T) / delta**2


def check_sharp_family() -> None:
    for r in (1, 2, 3):
        for height in (2, 5, 11):
            eye = sp.eye(r)
            zero = sp.zeros(r)
            A = eye.row_join(height * eye)
            B_cancel = zero.row_join(eye)
            B_large = eye.row_join(zero)

            assert maximal_minor_gcd(A) == 1
            assert maximal_minor_gcd(B_cancel) == 1
            assert maximal_minor_gcd(B_large) == 1
            assert A * A.T == (1 + height**2) * eye
            assert B_cancel * B_cancel.T == eye
            assert B_large * B_large.T == eye

            M_cancel = A.col_join(B_cancel)
            M_large = A.col_join(B_large)
            assert abs(int(M_cancel.det())) == 1
            assert abs(int(M_large.det())) == height**r

            C_cancel = conditional_schur(A, B_cancel, sp.eye(2 * r))
            C_large = conditional_schur(A, B_large, sp.eye(2 * r))
            assert C_cancel == sp.Rational(1, 1 + height**2) * eye
            assert C_large == sp.Rational(height**2, 1 + height**2) * eye

            boundary_squared = (1 + height**2) ** r
            assert sp.factor(boundary_squared * C_cancel.det()) == 1
            assert sp.factor(boundary_squared * C_large.det()) == height ** (2 * r)


def check_active_exponents() -> None:
    old_rho = Fraction(3, 5)
    old_s0 = Fraction(32, 25)
    old_u = Fraction(27, 20)
    assert old_rho + old_s0 == Fraction(47, 25)
    assert old_rho + old_s0 > old_u

    new_rho = Fraction(2, 3)
    new_s0 = Fraction(41, 30)
    new_u = Fraction(11, 8)
    assert new_rho + new_s0 == Fraction(61, 30)
    assert new_rho + new_s0 > new_u


def main() -> None:
    check_general_identity()
    check_cauchy_binet()
    check_sharp_family()
    check_active_exponents()
    print("selected primitive-boundary / Schur-energy checks: PASS")


if __name__ == "__main__":
    main()
