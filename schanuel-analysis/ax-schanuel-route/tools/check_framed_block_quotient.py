"""Exact audit that the framed upper-right term vanishes in the Airy quotient."""

import sympy as sp


def main() -> None:
    U = sp.Matrix(2, 3, sp.symbols("u0:6"))
    M = sp.Matrix(2, 2, sp.symbols("m0:4"))
    h = sp.Matrix(1, 2, sp.symbols("h0:2"))
    # A right-kernel vector of U is the signed 2x2-minor vector.
    n = sp.Matrix([
        U[0, 1] * U[1, 2] - U[0, 2] * U[1, 1],
        U[0, 2] * U[1, 0] - U[0, 0] * U[1, 2],
        U[0, 0] * U[1, 1] - U[0, 1] * U[1, 0],
    ])
    assert all(sp.simplify(x) == 0 for x in U * n)
    R = sp.Matrix(1, 3, sp.symbols("r0:3"))
    lhs = (R + h * M * U) * n
    rhs = R * n
    assert all(sp.simplify(x) == 0 for x in lhs - rhs)
    print("framed upper-right block vanishes in Airy quotient: passed")


if __name__ == "__main__":
    main()
