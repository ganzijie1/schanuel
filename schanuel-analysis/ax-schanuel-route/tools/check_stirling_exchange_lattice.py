"""Exact finite diagnostics for the exchange lattice in Note 788."""

from math import factorial, lcm

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    result = 0
    while value and value % prime == 0:
        value //= prime
        result += 1
    return result


def transition(rank: int) -> sp.Matrix:
    matrix = sp.zeros(rank)
    for degree in range(rank):
        for falling_degree in range(degree + 1):
            matrix[falling_degree, degree] = sp.Rational(
                sp.functions.combinatorial.numbers.stirling(
                    degree, falling_degree, kind=2
                ) * factorial(falling_degree),
                factorial(degree),
            )
    return matrix


def main() -> None:
    for rank in range(2, 13):
        matrix = transition(rank)
        assert matrix.det() == 1

        common_denominator = 1
        for entry in matrix:
            common_denominator = lcm(common_denominator, int(entry.q))
        integral = (matrix * common_denominator).applyfunc(int)
        smith = smith_normal_form(integral, domain=ZZ)
        diagonal = [abs(int(smith[i, i])) for i in range(rank)]

        for prime in list(sp.primerange(2, rank + 1)):
            slopes = [
                valuation(entry, prime) - valuation(common_denominator, prime)
                for entry in diagonal
            ]
            assert sum(slopes) == 0

        for block in range(1, rank):
            for degree in range(rank):
                quotient, remainder = divmod(degree, block)
                charge = factorial(degree) // (
                    factorial(block) ** quotient * factorial(remainder)
                )
                z = sp.symbols("z")
                polynomial = sp.binomial(z, block) ** quotient * sp.binomial(z, remainder)
                leading = sp.Poly(sp.expand_func(polynomial), z).nth(degree)
                assert leading * factorial(degree) == charge

    print("checked Stirling determinant, balanced local slopes, and Baker block charges")


if __name__ == "__main__":
    main()

