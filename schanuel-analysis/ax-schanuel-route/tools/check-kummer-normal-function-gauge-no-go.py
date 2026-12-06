#!/usr/bin/env python3
"""Finite checks for Note 1592's Kummer normal-function dichotomy."""

import sympy as sp


def check_gauge_cancellation() -> None:
    # Coefficients in the basis (da, dlog(b)).
    omega = sp.Matrix([-1, 1])
    d_a = sp.Matrix([1, 0])
    assert omega + d_a == sp.Matrix([0, 1])


def check_pole_order_jump() -> None:
    t = sp.symbols("t")
    for m in range(1, 8):
        a = t ** (-m)
        da = sp.diff(a, t)
        assert sp.simplify(da + m * t ** (-m - 1)) == 0
        assert m + 1 >= 2


def derivative_matrix_mod_p(p: int) -> sp.Matrix:
    # d/da on F_p[a]/(a^p), basis 1,a,...,a^(p-1).
    D = sp.zeros(p)
    for degree in range(1, p):
        D[degree - 1, degree] = degree % p
    return D


def matrix_mod_p(M: sp.Matrix, p: int) -> sp.Matrix:
    return M.applyfunc(lambda x: int(x) % p)


def check_scalar_p_curvature() -> None:
    for p in (2, 3, 5, 7):
        D = derivative_matrix_mod_p(p)
        I = sp.eye(p)
        assert matrix_mod_p(D**p, p) == sp.zeros(p)
        curvature = matrix_mod_p((D - I) ** p, p)
        assert curvature == matrix_mod_p(-I, p)
        assert curvature != sp.zeros(p)


def main() -> None:
    check_gauge_cancellation()
    check_pole_order_jump()
    check_scalar_p_curvature()
    print("PASS: gauge cancellation, pole-order jump, and nonzero p-curvature")


if __name__ == "__main__":
    main()
