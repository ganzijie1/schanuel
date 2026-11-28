"""Exact small audit of the sign-sketch primitive Plucker formula."""

from __future__ import annotations

from itertools import product
from math import gcd, log, sqrt


def det(matrix: list[list[int]]) -> int:
    """Fraction-free Bareiss determinant."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        pivot_value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot_value - a[i][k] * a[k][j]) // previous
        previous = pivot_value
    return sign * a[-1][-1]


def multiply(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    return [
        [sum(x * right[k][j] for k, x in enumerate(row)) for j in range(len(right[0]))]
        for row in left
    ]


def deleted_column_minors(matrix: list[list[int]]) -> list[int]:
    return [
        det([[value for j, value in enumerate(row) if j != deleted] for row in matrix])
        for deleted in range(len(matrix[0]))
    ]


def primitive_norm(values: list[int]) -> float:
    content = 0
    for value in values:
        content = gcd(content, abs(value))
    assert content
    return sqrt(sum((value // content) ** 2 for value in values))


A = [
    [7, -3, 5, 11, -2],
    [2, 9, -4, 1, 6],
    [1, 0, 3, -5, 8],
]
B = A[:-1]
n = len(A[0])
k = len(A)

best: tuple[float, int, list[int]] | None = None
invertible = 0
for signs in product((-1, 1), repeat=n * k):
    S = [list(signs[i * k : (i + 1) * k]) for i in range(n)]
    AS = multiply(A, S)
    determinant = det(AS)
    if determinant == 0:
        continue
    invertible += 1
    cofactors = deleted_column_minors(multiply(B, S))
    norm = primitive_norm(cofactors)
    if best is None or norm < best[0]:
        best = (norm, determinant, cofactors)

assert best is not None
max_sketch_entry = n * max(abs(x) for row in B for x in row)
r = len(B)
log_bound = r * log(max_sketch_entry) + (r / 2) * log(r) + 0.5 * log(r + 1)
assert log(best[0]) <= log_bound + 1e-12

print(f"invertible sign sketches={invertible}")
print(f"best primitive cofactor norm={best[0]:.6f}")
print(f"selected determinant={best[1]}, cofactors={best[2]}")
print(f"Hadamard log bound={log_bound:.6f}, observed log={log(best[0]):.6f}")

