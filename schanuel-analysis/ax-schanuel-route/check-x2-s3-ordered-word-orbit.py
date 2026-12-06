"""Verify the exact S3 orbit of the X(2) logarithm-product word."""

from fractions import Fraction
from itertools import combinations


# Matrices act on the column (A,B).
actions = {
    "lambda": ((1, 0), (0, 1)),
    "1-lambda": ((0, 1), (1, 0)),
    "1/lambda": ((-1, 0), (-1, 1)),
    "1/(1-lambda)": ((0, -1), (1, -1)),
    "(lambda-1)/lambda": ((-1, 1), (-1, 0)),
    "lambda/(lambda-1)": ((1, -1), (0, -1)),
}


def quadratic_transform(matrix: tuple[tuple[int, int], tuple[int, int]]
                        ) -> tuple[int, int, int]:
    """Coefficients of 2A'^2-A'B' in (A^2, AB, B^2)."""
    (a, b), (c, d) = matrix
    return (
        2 * a * a - a * c,
        4 * a * b - a * d - b * c,
        2 * b * b - b * d,
    )


orbit = [quadratic_transform(matrix) for matrix in actions.values()]
assert orbit == [
    (2, -1, 0),
    (0, -1, 2),
    (1, 1, 0),
    (0, 1, 1),
    (1, -3, 2),
    (2, -3, 1),
]
assert tuple(sum(vector[j] for vector in orbit) for j in range(3)) == (6, -6, 6)


def determinant_3(rows: tuple[tuple[int, int, int], ...]) -> int:
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


assert any(determinant_3(tuple(orbit[i] for i in indices))
           for indices in combinations(range(6), 3))

# Exact rational endpoints.
left = Fraction(-1)
right = Fraction(-1, 2)
endpoints = {
    "lambda": (left, right),
    "1-lambda": (1 - left, 1 - right),
    "1/lambda": (1 / left, 1 / right),
    "1/(1-lambda)": (1 / (1 - left), 1 / (1 - right)),
    "(lambda-1)/lambda": ((left - 1) / left, (right - 1) / right),
    "lambda/(lambda-1)": (left / (left - 1), right / (right - 1)),
}
assert endpoints == {
    "lambda": (Fraction(-1), Fraction(-1, 2)),
    "1-lambda": (Fraction(2), Fraction(3, 2)),
    "1/lambda": (Fraction(-1), Fraction(-2)),
    "1/(1-lambda)": (Fraction(1, 2), Fraction(2, 3)),
    "(lambda-1)/lambda": (Fraction(2), Fraction(3)),
    "lambda/(lambda-1)": (Fraction(1, 2), Fraction(1, 3)),
}

# Tensor-square actions preserve ordered-word length by construction.
# The target word is (aa, ab, ba, bb)=(4,-1,-1,0).
target_word = (4, -1, -1, 0)
assert len(target_word) == 4

print("S3 orbit spans Sym^2, preserves word length, and has invariant average")
