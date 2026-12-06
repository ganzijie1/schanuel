"""Check the exact critical balance at approximation exponent two."""

from math import comb


def h_order(degree: int) -> int:
    return sum(order * (degree - 2 * order + 1) ** 2
               for order in range(degree // 2 + 1))


for degree in range(1, 101):
    dimension = comb(degree + 3, 3)
    order = h_order(degree)
    assert 8 * order < degree * dimension

    if degree % 2 == 0:
        n = degree // 2
        expected_gap_num = 4 * n + 5
    else:
        n = (degree - 1) // 2
        expected_gap_num = 4 * n + 3
    expected_gap_den = 4 * (2 * n + 1) * (2 * n + 3)
    gap = 1 / 4 - 2 * order / (degree * dimension)
    assert abs(gap - expected_gap_num / expected_gap_den) < 1e-14

assert abs(h_order(1000) / (1000 * comb(1003, 3)) - 1 / 8) < 0.001

print("the quadratic H-flag approaches the exponent-two threshold strictly from below")
