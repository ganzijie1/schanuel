"""Exact audit of the boundary-complement filtered matrix."""

import sympy as sp


def main() -> None:
    S = sp.Matrix(3, 3, sp.symbols("s0:9"))
    M = sp.Matrix(2, 2, sp.symbols("m0:4"))
    h = sp.Matrix(1, 2, sp.symbols("h0:2"))
    U = S[1:3, :]
    R = S[0:1, :]
    G = (M * U).col_join(R + h * M * U)
    base = U.col_join(R)
    assert sp.simplify(G.det() - M.det() * base.det()) == 0
    assert G[:2, :] == M * U
    print("boundary-complement filtered matrix: passed")


if __name__ == "__main__":
    main()
