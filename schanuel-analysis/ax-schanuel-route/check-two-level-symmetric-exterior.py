"""Verify the integral two-level polarization used in Note 376."""

from itertools import combinations
from math import gcd


# Rows are (a0^a1, a0^b0, a0^b1, b0^a1, b0^b1, a1^b1).
# Columns are (a^2, ab, b^2).
matrix = [
    [2, 0, 0],
    [0, 0, 0],
    [0, 1, 0],
    [0, 1, 0],
    [0, 0, 2],
    [0, 0, 0],
]


def determinant(square: list[list[int]]) -> int:
    if len(square) == 1:
        return square[0][0]
    if len(square) == 2:
        return square[0][0] * square[1][1] - square[0][1] * square[1][0]
    a, b, c = square[0]
    d, e, f = square[1]
    g, h, i = square[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def determinantal_divisor(size: int) -> int:
    result = 0
    for rows in combinations(range(6), size):
        for columns in combinations(range(3), size):
            minor = [[matrix[row][column] for column in columns] for row in rows]
            result = gcd(result, abs(determinant(minor)))
    return result


divisors = [determinantal_divisor(size) for size in (1, 2, 3)]
assert divisors == [1, 2, 4]
smith = [divisors[0], divisors[1] // divisors[0], divisors[2] // divisors[1]]
assert smith == [1, 2, 2]

# q=2a^2-ab maps to (4,0,-1,-1,0,0).
target = [
    2 * matrix[row][0] - matrix[row][1]
    for row in range(6)
]
assert target == [4, 0, -1, -1, 0, 0]
content = 0
for coefficient in target:
    content = gcd(content, abs(coefficient))
assert content == 1

print("Smith factors (1,2,2); target exterior class is primitive")
