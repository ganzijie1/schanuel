"""Exact fixed-size audit of the A=3 endpoint boundary-state table."""

from itertools import combinations, permutations

from sympy import Matrix


endpoint = Matrix([
    [1, 4, 6, 4],
    [2, 7, 8, 2],
    [1, 3, 3, 2],
])


def minors(matrix, size):
    for rows in combinations(range(matrix.rows), size):
        for columns in combinations(range(matrix.cols), size):
            yield matrix.extract(rows, columns).det(), rows, columns


tn_orders = []
for row_order in permutations(range(3)):
    for column_order in permutations(range(4)):
        candidate = endpoint.extract(row_order, column_order)
        if all(value >= 0 for size in (1, 2, 3)
               for value, _, _ in minors(candidate, size)):
            tn_orders.append((row_order, column_order))
assert not tn_orders

ordered = endpoint[::-1, :]
core = ordered[:, :3]
for size in (1, 2, 3):
    assert all(value > 0 for value, _, _ in minors(core, size))

boundary_coordinates = core.inv() * ordered[:, 3]
assert boundary_coordinates == Matrix([20, -10, 4])
assert ordered.extract((0, 1), (0, 3)).det() == -2

print("no TN ordering; TP core with boundary coordinates (20,-10,4)")
