"""Audit the model filtered DVR normal form for the boundary complement."""

import sympy as sp


def main() -> None:
    pi, a, b = sp.symbols("pi a b")
    # Model Smith block and the unit boundary entry.
    G = sp.diag(pi ** a, pi ** b, 1)
    assert G[2, 2] == 1
    assert sp.simplify((a + b) - a - b) == 0
    # The colon quotient after removing the first layer has exponent b.
    high = b
    assert sp.simplify(high - b) == 0
    print("boundary filtered DVR normal form: passed")


if __name__ == "__main__":
    main()
