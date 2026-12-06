"""Exact and asymptotic audit of the power-resonance Cauchy determinant."""

from fractions import Fraction
import math


def determinant(matrix):
    matrix = [list(map(Fraction, row)) for row in matrix]
    size = len(matrix)
    result = Fraction(1)
    for column in range(size):
        pivot = next(row for row in range(column, size) if matrix[row][column])
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            result = -result
        value = matrix[column][column]
        result *= value
        for j in range(column, size):
            matrix[column][j] /= value
        for row in range(column + 1, size):
            factor = matrix[row][column]
            for j in range(column, size):
                matrix[row][j] -= factor * matrix[column][j]
    return result


def product(values):
    result = 1
    for value in values:
        result *= value
    return result


def main():
    for size in range(1, 7):
        xs = [2**i for i in range(1, size + 1)]
        ys = [3**j for j in range(1, size + 1)]
        matrix = [[Fraction(1, x * y - 1) for y in ys] for x in xs]
        actual = abs(determinant(matrix))
        vandermonde_x = product(xs[j] - xs[i] for i in range(size) for j in range(i + 1, size))
        vandermonde_y = product(ys[j] - ys[i] for i in range(size) for j in range(i + 1, size))
        resonance = product(x * y - 1 for x in xs for y in ys)
        expected = Fraction(vandermonde_x * vandermonde_y, resonance)
        assert actual == expected

    ratios = []
    for size in (20, 40, 80, 160):
        log_resonance = sum(
            math.log(2**i * 3**j - 1)
            for i in range(1, size + 1)
            for j in range(1, size + 1)
        )
        log_vandermonde = sum(
            math.log(2**j - 2**i)
            for i in range(1, size + 1)
            for j in range(i + 1, size + 1)
        ) + sum(
            math.log(3**j - 3**i)
            for i in range(1, size + 1)
            for j in range(i + 1, size + 1)
        )
        deficit = log_resonance - log_vandermonde
        ratios.append(deficit / size**3)
    target = math.log(6) / 6
    assert abs(ratios[-1] - target) < 0.01

    print("normalized deficits:", ratios)
    print("target log(6)/6 =", target)
    print("PASS: the square resonance Cauchy determinant has a cubic denominator deficit")


if __name__ == "__main__":
    main()
