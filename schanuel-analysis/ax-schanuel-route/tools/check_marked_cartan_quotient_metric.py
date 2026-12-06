"""Uniform residual quotient metric audit for Note 875."""

from fractions import Fraction

import sympy as sp


def main() -> None:
    for blocks in range(1, 25):
        rows = sp.zeros(blocks, blocks + 1)
        for index in range(blocks):
            rows[index, index] = 7
            rows[index, index + 1] = 1

        gram = rows * rows.T
        expected = sp.zeros(blocks)
        for index in range(blocks):
            expected[index, index] = 50
            if index + 1 < blocks:
                expected[index, index + 1] = 7
                expected[index + 1, index] = 7
        assert gram == expected

        kernel = sp.Matrix([(-1) ** (blocks - index) * sp.Rational(1, 7) ** (blocks - index)
                            for index in range(blocks + 1)])
        assert rows * kernel == sp.zeros(blocks, 1)

        norm_squared = sum(Fraction(1, 49**power) for power in range(blocks + 1))
        closed_form = Fraction(49, 48) * (1 - Fraction(1, 49 ** (blocks + 1)))
        assert norm_squared == closed_form
        assert Fraction(1) <= norm_squared < Fraction(49, 48)

        primitive = [(-7) ** index for index in range(blocks + 1)]
        assert max(abs(value) for value in primitive) == 7**blocks

    print("marked Cartan chain has a uniform residual quotient metric: passed")


if __name__ == "__main__":
    main()
