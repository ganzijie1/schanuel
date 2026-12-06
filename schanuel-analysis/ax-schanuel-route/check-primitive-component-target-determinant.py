"""Numerically test the first full primitive-component determinant at target."""

from math import gcd

import mpmath as mp


mp.mp.dps = 80
A_TARGET = mp.mpf("3.676164103264732877")
Q = 3


def orbit(u: int, v: int) -> tuple[int, int]:
    vector = (u % Q, v % Q)
    negative = ((-u) % Q, (-v) % Q)
    return min(vector, negative)


orbits = sorted({
    orbit(u, v)
    for u in range(Q)
    for v in range(Q)
    if gcd(gcd(u, v), Q) == 1
})
assert len(orbits) == 4
columns = [(sheet, vector) for sheet in (0, 1) for vector in orbits]


def normalized_determinant(bound: int) -> mp.mpc:
    matrix = mp.matrix(8, 8)
    for row, weight in enumerate(range(6, 54, 6)):
        values = {column: mp.mpc(0) for column in columns}
        for first in range(1, bound + 1, 2):
            for second in range(-bound, bound + 1):
                if gcd(first, abs(second)) == 1:
                    node = mp.pi / (
                        A_TARGET * first + 2 * mp.pi * 1j * second
                    )
                    values[(0, orbit(first, second))] += node**weight

            for second in range(-bound, bound + 1, 2):
                if gcd(first, abs(second)) == 1:
                    node = mp.pi / (
                        A_TARGET * first + mp.pi * 1j * second
                    )
                    values[(1, orbit(first, second))] -= node**weight

        row_scale = max(abs(values[column]) for column in columns)
        for column, label in enumerate(columns):
            matrix[row, column] = values[label] / row_scale
    return mp.det(matrix)


det_17 = normalized_determinant(17)
det_23 = normalized_determinant(23)
log_17 = mp.log(abs(det_17))
log_23 = mp.log(abs(det_23))

assert abs(det_17) > mp.mpf("1e-50")
assert abs(det_23) > mp.mpf("1e-50")
assert abs(log_23 - log_17) < mp.mpf("0.02")
assert mp.mpf("-98") < log_23 < mp.mpf("-97")

print("Q=3 primitive-component target determinant is nonzero and truncation-stable")
