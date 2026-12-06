"""Symbolic checks for the Airy companion replacement in Note 838."""

import sympy as sp


def main() -> None:
    a, b, d, e = sp.symbols("a b d e")
    u, v = sp.symbols("u v")
    F = sp.Matrix([[a, b], [d, e]])
    trace = sp.trace(F)
    determinant = sp.det(F)
    row = sp.Matrix([[u, v]])
    K0 = sp.Matrix.vstack(row, row * F)
    companion = sp.Matrix([[0, 1], [-determinant, trace]])

    assert sp.simplify(K0 * F - companion * K0) == sp.zeros(2)
    for level in range(8):
        KT = sp.Matrix.vstack(row * F**level, row * F ** (level + 1))
        assert sp.simplify(KT - companion**level * K0) == sp.zeros(2)

    # The determinant is the balanced product of both eigenvalue channels.
    t = sp.symbols("t", integer=True, nonnegative=True)
    assert sp.det(companion) == determinant
    for level in range(1, 8):
        assert sp.expand(sp.det(companion**level) - determinant**level) == 0

    print("Airy Krylov block equals an algebraic companion power: passed")


if __name__ == "__main__":
    main()

