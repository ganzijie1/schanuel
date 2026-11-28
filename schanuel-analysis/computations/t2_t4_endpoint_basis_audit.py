"""Low-memory regression audit for the T2--T4 endpoint basis ledger.

This checks only the basis facts that are genuinely common to the two
ledgers.  It deliberately does not assert the still-missing endpoint chain
identification or any Euclidean isometry.
"""

from fractions import Fraction
from math import comb, factorial


def matmul(left, right):
    return [
        [sum(left[i][k] * right[k][j] for k in range(len(right)))
         for j in range(len(right[0]))]
        for i in range(len(left))
    ]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def stirling_second(size):
    values = [[0] * size for _ in range(size)]
    values[0][0] = 1
    for n in range(1, size):
        for k in range(1, n + 1):
            values[n][k] = values[n - 1][k - 1] + k * values[n - 1][k]
    return values


def stirling_first_signed(size):
    values = [[0] * size for _ in range(size)]
    values[0][0] = 1
    for n in range(1, size):
        for k in range(1, n + 1):
            values[n][k] = values[n - 1][k - 1] - (n - 1) * values[n - 1][k]
    return values


def falling(value, degree):
    answer = 1
    for offset in range(degree):
        answer *= value - offset
    return answer


def falling_evaluation(bound):
    return [[falling(j, d) for d in range(bound + 1)] for j in range(bound + 1)]


def falling_evaluation_inverse(bound):
    return [
        [
            Fraction((-1) ** (d - j) * comb(d, j), factorial(d))
            if j <= d else Fraction(0)
            for j in range(bound + 1)
        ]
        for d in range(bound + 1)
    ]


def binomial_transport(bound, scalar):
    return [
        [comb(k, r) * scalar ** (k - r) if r <= k else 0
         for r in range(bound + 1)]
        for k in range(bound + 1)
    ]


def main():
    max_degree = 9
    size = max_degree + 1
    second = stirling_second(size)
    first = stirling_first_signed(size)
    assert matmul(second, first) == identity(size)
    assert matmul(first, second) == identity(size)
    assert all(second[i][i] == first[i][i] == 1 for i in range(size))

    # Integral unimodularity is not Euclidean isometry.
    small_stirling = [row[:4] for row in second[:4]]
    assert matmul(transpose(small_stirling), small_stirling) != identity(4)

    bound = 7
    evaluation = falling_evaluation(bound)
    evaluation_inverse = falling_evaluation_inverse(bound)
    assert matmul(evaluation_inverse, evaluation) == identity(bound + 1)
    assert matmul(evaluation, evaluation_inverse) == identity(bound + 1)
    pascal = [
        [comb(j, d) if d <= j else 0 for d in range(bound + 1)]
        for j in range(bound + 1)
    ]
    factorial_diagonal = [
        [factorial(d) if i == d else 0 for d in range(bound + 1)]
        for i in range(bound + 1)
    ]
    assert evaluation == matmul(pascal, factorial_diagonal)
    assert matmul(transpose(evaluation), evaluation) != identity(bound + 1)

    transport = binomial_transport(8, 3)
    transport_inverse = binomial_transport(8, -3)
    assert matmul(transport, transport_inverse) == identity(9)
    assert matmul(transpose(transport), transport) != identity(9)

    print(
        {
            "power_falling_change": "GL_Z, determinant 1",
            "power_falling_isometry": False,
            "falling_evaluation_snf": tuple(factorial(d) for d in range(bound + 1)),
            "falling_evaluation_exponent": factorial(bound),
            "falling_evaluation_isometry": False,
            "binomial_jet_transport": "GL_Z, determinant 1",
            "binomial_jet_transport_isometry": False,
            "endpoint_chain_identification_checked": False,
        }
    )


if __name__ == "__main__":
    main()
