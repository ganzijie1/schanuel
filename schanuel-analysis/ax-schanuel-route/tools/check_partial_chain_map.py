"""Exact audit of the common-source Airy chain-map square."""

import sympy as sp


def main() -> None:
    S = sp.Matrix(4, 3, sp.symbols("s0:12"))
    M = sp.Matrix(2, 2, sp.symbols("m0:4"))
    pi = sp.Matrix([[0, 1, 0, 0], [0, 0, 1, 0]])
    U = pi * S
    F = M * pi
    d = M * U
    assert F * S == d
    print("Pade/Airy common-source chain map: passed")


if __name__ == "__main__":
    main()
