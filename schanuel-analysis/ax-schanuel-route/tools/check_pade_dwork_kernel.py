"""Symbolic substitution checks for Note 827."""

import sympy as sp


T, z, a, pi = sp.symbols("T z a pi")


def pade(n: int, variable):
    return sp.expand(sum(
        sp.factorial(2 * n - j) // sp.factorial(n)
        * sp.binomial(n, j) * variable**j
        for j in range(n + 1)
    ))


def main() -> None:
    p = 5
    S = pi * (z**3 + a*z - z ** (3 * p) - a*z**p)
    for n in range(1, 8):
        lhs = sp.expand(
            pade(n, S) * pade(n - 1, -S)
            - pade(n, -S) * pade(n - 1, S)
        )
        rhs = 2 * (-1) ** (n + 1) * S ** (2 * n - 1)
        assert sp.expand(lhs - rhs) == 0

    print("adjacent Pade identity survives full Dwork-kernel substitution: passed")


if __name__ == "__main__":
    main()

