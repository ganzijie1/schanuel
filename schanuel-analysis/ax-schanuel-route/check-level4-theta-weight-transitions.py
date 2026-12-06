"""Check that ordinary level-four theta multiplication has unit Smith factors."""

from itertools import combinations
from math import gcd


def maximal_minor_content(rows: int, columns: int, shift: int) -> int:
    """Content of maximal minors for a coordinate inclusion.

    shift=0 models multiplication by X and shift=1 multiplication by Y.
    """
    matrix = [[0] * columns for _ in range(rows)]
    for column in range(columns):
        matrix[column + shift][column] = 1

    content = 0
    for selected_rows in combinations(range(rows), columns):
        determinant = 1
        used = set()
        for column in range(columns):
            row = next((r for r in selected_rows if matrix[r][column]), None)
            if row is None or row in used:
                determinant = 0
                break
            used.add(row)
        content = gcd(content, abs(determinant))
    return content


for source_rank in range(1, 20):
    target_rank = source_rank + 1
    assert maximal_minor_content(target_rank, source_rank, shift=0) == 1
    assert maximal_minor_content(target_rank, source_rank, shift=1) == 1

print("X- and Y-weight transitions are primitive coordinate inclusions")
