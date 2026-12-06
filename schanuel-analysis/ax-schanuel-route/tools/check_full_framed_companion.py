"""Exact audit of the block-power formula for the full framed companion."""

import sympy as sp


def main() -> None:
    tau, delta = sp.symbols("tau delta")
    C = sp.Matrix([[0, 1], [-delta, tau]])
    u = sp.Matrix([[1, 0]])
    Phi = sp.BlockMatrix([
        [sp.Matrix([[1]]), u],
        [sp.zeros(2, 1), C],
    ]).as_explicit()

    for T in range(1, 8):
        S = sp.zeros(2)
        for j in range(T):
            S += C ** j
        expected = sp.BlockMatrix([
            [sp.Matrix([[1]]), u * S],
            [sp.zeros(2, 1), C ** T],
        ]).as_explicit()
        assert all(sp.simplify(x) == 0 for x in Phi ** T - expected)
        assert expected[0, 0] == 1

    print("full framed companion block-power formula: passed")


if __name__ == "__main__":
    main()
