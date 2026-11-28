"""Exact lightweight checks for the two-anchor exterior-capacity no-go."""

from math import comb, factorial
from random import Random


def derivative(coefficients: list[int], order: int, point: int) -> int:
    total = 0
    for degree in range(order, len(coefficients)):
        total += (
            coefficients[degree]
            * comb(degree, order)
            * factorial(order)
            * point ** (degree - order)
        )
    return total


# The degree-N-2 multiplicity bookkeeping used by P,xP.
for s in range(4, 201):
    n = s // 2
    target = s * s // 2 - 2
    if s % 2 == 0:
        degree = (n - 1) * s + (s - 2)
    else:
        degree = n * s + (n - 2)
    assert degree == target


rng = Random(20261128)
for _ in range(100):
    coefficients = [rng.randrange(-8, 9) for _ in range(9)]
    x_coefficients = [0] + coefficients
    point = rng.randrange(-5, 7)
    order = rng.randrange(0, 7)
    left = derivative(x_coefficients, order, point)
    right = point * derivative(coefficients, order, point)
    if order:
        right += order * derivative(coefficients, order - 1, point)
    assert left == right

    anchor = rng.randrange(2, 9)
    p0 = derivative(coefficients, 0, anchor)
    p1 = derivative(coefficients, 1, anchor)
    xp0 = derivative(x_coefficients, 0, anchor)
    xp1 = derivative(x_coefficients, 1, anchor)
    assert p0 * xp1 - p1 * xp0 == p0 * p0


# Exact 2 by M Cauchy--Binet identity det(BX)=sum det(B_uv)det(X_uv).
for columns in range(2, 12):
    for _ in range(20):
        b = [[rng.randrange(-6, 7) for _ in range(columns)] for _ in range(2)]
        x = [[rng.randrange(-6, 7) for _ in range(2)] for _ in range(columns)]
        product = [
            [sum(b[i][u] * x[u][j] for u in range(columns)) for j in range(2)]
            for i in range(2)
        ]
        determinant = product[0][0] * product[1][1] - product[0][1] * product[1][0]
        exterior_sum = 0
        for u in range(columns):
            for v in range(u + 1, columns):
                b_minor = b[0][u] * b[1][v] - b[0][v] * b[1][u]
                x_minor = x[u][0] * x[v][1] - x[u][1] * x[v][0]
                exterior_sum += b_minor * x_minor
                height = max(abs(entry) for row in x for entry in row)
                assert abs(x_minor) <= 2 * height * height
        assert determinant == exterior_sum


print("TWO_ANCHOR_DEGREE_N_MINUS_2_S4_TO_S200: PASS")
print("CONFLUENT_ANCHOR_DETERMINANT_P_SQUARED: PASS")
print("HERMITE_JET_PRODUCT_RULE: PASS")
print("EXACT_TWO_BY_M_CAUCHY_BINET: PASS")
print("TWO_BY_TWO_MINOR_HEIGHT_BOUND: PASS")
print("TWO_ANCHOR_EXTERIOR_CAPACITY_CHECK: PASS")
