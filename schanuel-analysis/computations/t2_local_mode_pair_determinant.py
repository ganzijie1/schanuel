"""Symbolic local determinant for two selected endpoint modes at A=3.

The 20 x 10 block A(j,m) contains the eight bulk jet columns and the two
top-jet endpoint-difference columns at one color and one positive mode.
The factorization of det[A(j,m) A(j,n)] is the local transfer certificate
used in the Q-initial block chain.
"""

from math import comb, factorial

import sympy as sp


def bulk_coefficient(color, shift, source_degree, output_degree):
    delta = output_degree - source_degree
    if 0 <= delta <= shift:
        return sp.binomial(shift, delta) * (-color) ** (shift - delta)
    return 0


def finite_coefficient(color, shift, source_degree, output_degree):
    result = 0
    for degree in range(source_degree + 1):
        if degree + shift <= 3 and output_degree <= degree + shift:
            result += (
                sp.binomial(source_degree, degree)
                * color ** (source_degree - degree)
                * sp.binomial(degree + shift, output_degree)
                * (-color) ** (degree + shift - output_degree)
            )
    return sp.expand(result)


def selected_mode_block(color, mode):
    result = sp.zeros(20, 10)
    for output_degree in range(5):
        for output_jet in range(4):
            row = 4 * output_degree + output_jet
            for multiplier in range(2):
                shift = output_degree - multiplier
                if not 0 <= shift <= 3:
                    continue
                scale = mode**shift / sp.factorial(shift)
                for source_jet in range(4):
                    result[row, 4 * multiplier + source_jet] = sp.expand(
                        scale * bulk_coefficient(
                            color, shift, source_jet, output_jet
                        )
                    )
                result[row, 8 + multiplier] = sp.expand(
                    scale
                    * (
                        finite_coefficient(
                            color, shift, 3, output_jet
                        )
                        - bulk_coefficient(
                            color, shift, 3, output_jet
                        )
                    )
                )
    return result


def expected_factorization(color, left, right):
    numerator = (
        color**36
        * left**3
        * right**3
        * (left - right) ** 14
        * (left + right) ** 2
        * (left**2 + right**2)
        * (left**2 - left * right + right**2)
        * (left**2 + 4 * left * right + right**2)
        * (2 * left**2 - left * right + 2 * right**2)
    )
    return numerator / sp.Integer(2_985_984)


def main():
    color, left, right = sp.symbols("j m n")
    matrix = selected_mode_block(color, left).row_join(
        selected_mode_block(color, right)
    )
    determinant = sp.factor(matrix.det(method="domain-ge"))
    expected = expected_factorization(color, left, right)
    assert sp.cancel(determinant - expected) == 0
    print(determinant)


if __name__ == "__main__":
    main()
