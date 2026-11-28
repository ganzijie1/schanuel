#!/usr/bin/env python3
"""Exact checks for the old-factorial selected-plane attachment audit."""

from math import factorial
from pathlib import Path
import sys

import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_t4_derivative_orbit_high_precision_theta_pairing import (
    coefficient_matrix,
    exact_order_vector,
    precision_quotient,
)
from check_t4_derivative_topconormal_multiplicity import invariant_derivative_matrix


def tails_on_deep_orbit(A: int, B: int, r: int, nu: int, precision: int):
    X = sp.symbols("X")
    T = nu - 2 * r + 1
    seed = exact_order_vector(A, B, nu)
    D = invariant_derivative_matrix(A, B)
    tails = []
    for h in range(r):
        quotient = precision_quotient(D**h * seed, A, B, T, r, precision)
        tail, remainder = sp.div(quotient, sp.Poly(X**r, X))
        assert remainder.is_zero
        tails.append(tail)
    return tails


def selected_plane_check(A: int, B: int, r: int, nu: int):
    T = nu - 2 * r + 1
    old = tails_on_deep_orbit(A, B, r, nu, T)
    high = tails_on_deep_orbit(A, B, r, nu, nu + 1)
    old_rank = coefficient_matrix(old).rank()
    high_rank = coefficient_matrix(high).rank()
    assert high_rank == r

    nodes = list(range(2, 2 + B + 2 * r))
    high_eval = sp.Matrix([[poly.eval(node) for poly in high] for node in nodes])
    pivots = list(high_eval.T.rref()[1])[:r]
    high_minor = high_eval[pivots, :]
    old_eval = sp.Matrix([[poly.eval(node) for poly in old] for node in nodes])
    old_minor = old_eval[pivots, :]
    assert high_minor.det() != 0
    if old_rank < r:
        assert old_minor.det() == 0
    return old_rank, high_rank, high_minor.det(), old_minor.det()


def scalar_owner_check(T: int, L: int, r: int):
    F_T = factorial(T - 1)
    F_L = factorial(L - 1)
    assert F_L % F_T == 0
    R = F_L // F_T
    old_det = F_T**r
    high_det = F_L**r
    assert high_det == old_det * R**r
    assert sp.diag(*([R] * r)).det() == R**r
    return R


def exponent_check():
    r_exp = sp.Rational(3, 5)
    B_exp = sp.Rational(3, 5)
    U_exp = sp.Rational(27, 20)
    node_exp = r_exp + max(B_exp, r_exp)
    gain_exp = r_exp + U_exp
    assert node_exp == sp.Rational(6, 5)
    assert node_exp < gain_exp == sp.Rational(39, 20)
    assert U_exp / 3 == sp.Rational(9, 20)


def main():
    R = scalar_owner_check(7, 13, 4)
    samples = ((3, 4, 3, 10), (4, 5, 4, 14), (2, 4, 2, 8))
    results = [selected_plane_check(*sample) for sample in samples]
    assert results[0][0] < samples[0][2]
    assert results[1][0] < samples[1][2]
    exponent_check()
    print(f"relative scalar owner ratio R={R}: PASS")
    print(f"old/high selected-plane ranks and minors: {results}")
    print("old selected determinant vanishes in exact packets: PASS")
    print("post-X^T node-degree exponent is subcritical: PASS")
    print("AUTOMATIC_OLD_F_T_OWNER_ATTACHMENT=FALSE")
    print("NORMALIZED_ROY_T2_GRAM=OPEN")


if __name__ == "__main__":
    main()
