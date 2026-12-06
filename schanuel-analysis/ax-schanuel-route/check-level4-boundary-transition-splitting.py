"""Verify the split multilevel Smith growth in Note 380."""

from itertools import combinations
from math import gcd


T = [
    [2, 0, 0],
    [-1, 1, 2],
    [0, 0, -1],
]


def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def matrix_power(matrix: list[list[int]], exponent: int) -> list[list[int]]:
    result = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    base = matrix
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        base = multiply(base, base)
        exponent //= 2
    return result


def determinant_2(minor: list[list[int]]) -> int:
    return minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0]


def smith_factors_3(matrix: list[list[int]]) -> tuple[int, int, int]:
    delta1 = 0
    for row in matrix:
        for value in row:
            delta1 = gcd(delta1, abs(value))

    delta2 = 0
    for rows in combinations(range(3), 2):
        for columns in combinations(range(3), 2):
            minor = [[matrix[i][j] for j in columns] for i in rows]
            delta2 = gcd(delta2, abs(determinant_2(minor)))

    determinant = (
        matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
        - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
        + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0])
    )
    delta3 = abs(determinant)
    return delta1, delta2 // delta1, delta3 // delta2


for exponent in range(1, 21):
    power = matrix_power(T, exponent)
    expected = [
        [2**exponent, 0, 0],
        [-(2**exponent - 1), 1, 1 - (-1)**exponent],
        [0, 0, (-1)**exponent],
    ]
    assert power == expected
    assert smith_factors_3(power) == (1, 1, 2**exponent)

# Basis columns are c=(1,-1,0), v=(0,1,0), w=(0,0,1).
change = [
    [1, 0, 0],
    [-1, 1, 0],
    [0, 0, 1],
]
block_action = [
    [2, 0, 0],
    [0, 1, 2],
    [0, 0, -1],
]
assert multiply(T, change) == multiply(change, block_action)

print("SNF(T^m)=(1,1,2^m), split from the unimodular target block")
