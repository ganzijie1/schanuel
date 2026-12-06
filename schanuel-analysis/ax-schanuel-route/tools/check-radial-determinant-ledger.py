"""Exact rational checks for the radial divided-confluent determinant."""

from fractions import Fraction
from math import comb


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    a = [row[:] for row in matrix]
    result = Fraction(1)
    for column in range(len(a)):
        pivot = next(
            row for row in range(column, len(a)) if a[row][column]
        )
        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            result = -result
        pivot_value = a[column][column]
        result *= pivot_value
        for entry in range(column, len(a)):
            a[column][entry] /= pivot_value
        for row in range(column + 1, len(a)):
            factor = a[row][column]
            for entry in range(column, len(a)):
                a[row][entry] -= factor * a[column][entry]
    return result


def matrix(a: int, b: int, y: Fraction) -> list[list[Fraction]]:
    return [
        [
            Fraction(comb(k, order)) * y ** (node * k)
            for node in range(b)
            for order in range(a)
        ]
        for k in range(a * b)
    ]


def formula(a: int, b: int, y: Fraction) -> Fraction:
    monomial_exponent = (
        a * (a - 1) * b * (b - 1) // 4
        + a * a * b * (b - 1) * (b - 2) // 6
    )
    value = y**monomial_exponent
    for distance in range(1, b):
        value *= (1 - y**distance) ** (a * a * (b - distance))
    sign = (-1) ** (a * a * b * (b - 1) // 2)
    return sign * value


def main() -> None:
    y = Fraction(1, 2)
    for a in range(1, 4):
        for b in range(1, 5):
            direct = determinant(matrix(a, b, y))
            predicted = formula(a, b, y)
            assert direct == predicted != 0
            print(f"A={a}, B={b}: exact radial formula verified")
    print("PASS: normalized radial determinant ledger")


if __name__ == "__main__":
    main()
