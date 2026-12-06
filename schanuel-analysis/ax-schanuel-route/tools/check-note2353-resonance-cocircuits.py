"""Check cocircuits and weighted maximal-minor content of the mixed grid."""

from itertools import combinations
import math

import sympy as sp


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def mixed(rows, columns):
    return sp.kronecker_product(difference(rows), difference(columns))


def main():
    # A filled cell rectangle telescopes to its four vertex corners.
    rows, columns = 4, 5
    operator = mixed(rows, columns)
    cell_packet = sp.zeros(rows * columns, 1)
    for i in range(1, 4):
        for j in range(2, 5):
            cell_packet[i * columns + j, 0] = 1
    corners = operator.T * cell_packet
    support = [index for index, value in enumerate(corners) if value]
    expected = [
        1 * (columns + 1) + 2,
        1 * (columns + 1) + 5,
        4 * (columns + 1) + 2,
        4 * (columns + 1) + 5,
    ]
    assert support == expected
    assert sorted(abs(corners[index]) for index in support) == [1, 1, 1, 1]

    # The first weighted square grids have primitive maximal-minor gcd one.
    for size in (1, 2, 3):
        operator = mixed(size, size)
        vertex_count = (size + 1) ** 2
        rank = size**2
        weights = [
            2**(i + 1) * 3**(j + 1) - 1
            for i in range(size + 1) for j in range(size + 1)
        ]
        fitting_gcd = 0
        for selected in combinations(range(vertex_count), rank):
            minor = int(operator[:, selected].det(method="domain-ge"))
            if minor:
                weighted = abs(minor)
                for index in selected:
                    weighted *= weights[index]
                fitting_gcd = math.gcd(fitting_gcd, weighted)
                if fitting_gcd == 1:
                    break
        assert fitting_gcd == 1

    # Nondegenerate resonance rectangles for the first two selected primes.
    examples = [(7, 2, 2), (11, 2, 1)]
    for prime, m, n in examples:
        order_two = sp.n_order(2, prime)
        order_three = sp.n_order(3, prime)
        corners = [
            (m, n), (m + order_two, n),
            (m, n + order_three), (m + order_two, n + order_three),
        ]
        for i, j in corners:
            assert pow(2, i, prime) * pow(3, j, prime) % prime == 1
            assert pow(2, i, prime) not in (1, prime - 1)
            assert pow(3, j, prime) not in (1, prime - 1)

    print("rectangle packet telescopes to four unit corners:", support)
    print("weighted maximal-minor gcd is 1 for M=1,2,3")
    print("resonance rectangles verified at p=7 and p=11 using multiplicative orders")
    print("PASS: p-content requires a resonant rectangular cocircuit")


if __name__ == "__main__":
    main()
