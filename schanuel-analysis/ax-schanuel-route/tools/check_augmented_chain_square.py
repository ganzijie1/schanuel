"""Exact audit of the augmented Pade/companion chain-map identity."""

import sympy as sp


def main() -> None:
    S = sp.Matrix(4, 3, sp.symbols("s0:12"))
    M = sp.Matrix(2, 2, sp.symbols("m0:4"))
    pi = sp.Matrix([[0, 1, 0, 0], [0, 0, 1, 0]])
    U = pi * S
    # Use the signed maximal-minor row, so beta*S=0 is checked too.
    beta = sp.Matrix(1, 4, [
        (-1) ** r * S.extract([i for i in range(4) if i != r], [0, 1, 2]).det()
        for r in range(4)
    ])
    F_plus = (M * pi).col_join(beta)
    right = (M * U).col_join(sp.zeros(1, 3))
    assert sp.simplify(beta * S) == sp.zeros(1, 3)
    assert all(sp.simplify(x) == 0 for x in F_plus * S - right)
    print("augmented Pade/companion square: passed")


if __name__ == "__main__":
    main()
