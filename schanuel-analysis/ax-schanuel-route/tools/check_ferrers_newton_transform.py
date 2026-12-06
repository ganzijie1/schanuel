"""Exact block-Newton transform checks for reciprocal Ferrers columns."""

from __future__ import annotations

import sympy as sp


def main() -> None:
    z, w = sp.symbols("z w")
    for length in range(1, 10):
        matrix = sp.zeros(length)
        for n in range(length):
            transformed = 0
            for i in range(n + 1):
                coefficient = (-1) ** (n - i) * sp.binomial(n, i)
                matrix[i, n] = coefficient
                transformed += coefficient * z**i * w
            assert sp.expand(transformed - w * (z - 1) ** n) == 0
        assert matrix.det() == 1
    print("Ferrers block Newton transform: accepted")


if __name__ == "__main__":
    main()
