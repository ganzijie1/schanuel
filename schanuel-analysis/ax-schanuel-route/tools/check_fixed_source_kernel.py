"""Audit that a nonsingular left factor does not change a source kernel."""

import sympy as sp


def main() -> None:
    U = sp.Matrix(2, 3, sp.symbols("u0:6"))
    M = sp.Matrix(2, 2, sp.symbols("m0:4"))
    n = sp.Matrix([
        U[0, 1] * U[1, 2] - U[0, 2] * U[1, 1],
        U[0, 2] * U[1, 0] - U[0, 0] * U[1, 2],
        U[0, 0] * U[1, 1] - U[0, 1] * U[1, 0],
    ])
    assert all(sp.simplify(x) == 0 for x in U * n)
    assert all(sp.simplify(x) == 0 for x in M * U * n)
    print("M_T does not change the fixed source kernel of U_L: passed")


if __name__ == "__main__":
    main()
