"""Ramified and colliding divisor discriminant audit for Note 865."""

import sympy as sp


T, mu = sp.symbols("T mu")


def main() -> None:
    for degree in range(2, 9):
        polynomial = T**degree - mu
        discriminant = sp.factor(sp.discriminant(polynomial, T))
        expected = (
            (-1) ** (degree * (degree - 1) // 2 + degree + 1)
            * degree**degree
            * mu ** (degree - 1)
        )
        assert sp.expand(discriminant - expected) == 0

    for branch_count in range(2, 8):
        lambdas = list(range(1, branch_count + 1))
        nodes = [value * mu for value in lambdas]
        vandermonde = sp.prod(
            nodes[j] - nodes[i]
            for i in range(branch_count)
            for j in range(i + 1, branch_count)
        )
        constant = sp.prod(
            lambdas[j] - lambdas[i]
            for i in range(branch_count)
            for j in range(i + 1, branch_count)
        )
        exponent = branch_count * (branch_count - 1) // 2
        assert sp.expand(vandermonde - constant * mu**exponent) == 0

    print("moving-divisor residual factors are source discriminants: passed")


if __name__ == "__main__":
    main()
