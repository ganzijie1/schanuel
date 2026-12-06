"""Exact small regressions for the double Kummer order in Note 761."""

from __future__ import annotations

import math

import sympy as sp


X = sp.Symbol("X")


def newton_matrix(size: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda power, depth: (
            (-1) ** (depth - power) * math.comb(depth, power)
            if power <= depth
            else 0
        ),
    )


def main() -> None:
    for m in range(1, 6):
        for n in range(1, 7):
            if math.gcd(m, n) != 1:
                continue
            first = X**n - 2**m
            second = X**m - 3**n
            disc_first = abs(int(sp.discriminant(first, X)))
            disc_second = abs(int(sp.discriminant(second, X)))
            expected_first = n**n * 2 ** (m * (n - 1))
            expected_second = m**m * 3 ** (n * (m - 1))
            assert disc_first == expected_first
            assert disc_second == expected_second
            tensor_discriminant = disc_first**m * disc_second**n
            expected_tensor = (
                (m * n) ** (m * n)
                * 2 ** (m * m * (n - 1))
                * 3 ** (n * n * (m - 1))
            )
            assert tensor_discriminant == expected_tensor
            norm_alpha_minus_one = abs(int(sp.resultant(first, X - 1, X)))
            norm_beta_minus_one = abs(int(sp.resultant(second, X - 1, X)))
            assert norm_alpha_minus_one == 2**m - 1
            assert norm_beta_minus_one == 3**n - 1
            assert newton_matrix(n).det() == 1
            assert newton_matrix(m).det() == 1
    print("double Kummer discriminant ledger: accepted")


if __name__ == "__main__":
    main()

