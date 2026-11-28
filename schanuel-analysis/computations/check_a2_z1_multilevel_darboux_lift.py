"""Exact finite p-adic checks for the multilevel second-Darboux lift.

The routines work in Z/p^k Z after clearing the unique cyclotomic pole.
They certify the displayed exceptional orders; the bounded scan at the end
is regression evidence, not an all-order nonvanishing theorem.
"""

from __future__ import annotations

from fractions import Fraction

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def valuation(value: int, prime: int) -> int:
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def rational_mod(value: Fraction, modulus: int, prime: int) -> int:
    assert value.denominator % prime
    return (
        value.numerator % modulus
        * pow(value.denominator % modulus, -1, modulus)
        % modulus
    )


def matmul(left, right, modulus: int):
    columns = list(zip(*right))
    return [
        [sum(x * y for x, y in zip(row, column)) % modulus for column in columns]
        for row in left
    ]


def inverse(matrix, modulus: int):
    size = len(matrix)
    work = [
        [entry % modulus for entry in matrix[i]]
        + [int(i == j) for j in range(size)]
        for i in range(size)
    ]
    for column in range(size):
        pivot = next(
            row
            for row in range(column, size)
            if sp.gcd(work[row][column], modulus) == 1
        )
        work[column], work[pivot] = work[pivot], work[column]
        unit = pow(work[column][column], -1, modulus)
        work[column] = [entry * unit % modulus for entry in work[column]]
        for row in range(size):
            if row == column:
                continue
            coefficient = work[row][column]
            work[row] = [
                (work[row][j] - coefficient * work[column][j]) % modulus
                for j in range(2 * size)
            ]
    return [row[size:] for row in work]


def schur(matrix, pivot_indices, residual_indices, modulus: int):
    pivot = [[matrix[i][j] for j in pivot_indices] for i in pivot_indices]
    upper = [[matrix[i][j] for j in residual_indices] for i in pivot_indices]
    lower = [[matrix[i][j] for j in pivot_indices] for i in residual_indices]
    corner = [[matrix[i][j] for j in residual_indices] for i in residual_indices]
    correction = matmul(matmul(lower, inverse(pivot, modulus), modulus), upper, modulus)
    return [
        [(corner[i][j] - correction[i][j]) % modulus for j in range(len(corner))]
        for i in range(len(corner))
    ]


def scaled_second_darboux(order: int, prime: int, precision: int):
    """Return p^e E_order modulo p^(e+precision), e=v_p(2^d-1).

    Here d=floor(order/2), and order is either 2d or 2d+1.  Scaling D and H
    before inversion avoids every large rational inverse.
    """

    d = order // 2
    exponent = valuation(2**d - 1, prime)
    scale = prime**exponent
    modulus = prime ** (exponent + precision)
    D = [[0] * order for _ in range(order)]
    H = [[0] * order for _ in range(order)]
    for i in range(order):
        diagonal = Fraction(0)
        for j in range(order):
            if i == j:
                continue
            denominator = Fraction(2) ** (i - j) - 1
            D[i][j] = rational_mod(
                scale * Fraction(i - j, 1) / denominator, modulus, prime
            )
            H[i][j] = rational_mod(scale / denominator, modulus, prime)
            diagonal += 1 / (1 - Fraction(2) ** (j - i))
        H[i][i] = rational_mod(scale * diagonal, modulus, prime)

    conjugate = matmul(matmul(D, H, modulus), inverse(D, modulus), modulus)
    kernel = [
        [(H[i][j] + conjugate[i][j]) % modulus for j in range(order)]
        for i in range(order)
    ]
    result = [
        [(i - j) * kernel[i][j] % modulus for j in range(order)]
        for i in range(order)
    ]
    return result, exponent, modulus


def domain_rank(matrix, prime: int) -> int:
    return DomainMatrix.from_list(matrix, sp.GF(prime)).rank()


def even_layers(d: int, prime: int, precision: int = 3):
    scaled, exponent, modulus = scaled_second_darboux(2 * d, prime, precision)
    scale = prime**exponent
    out_modulus = prime**precision
    assert all(entry % scale == 0 for row in scaled for entry in row)
    E = [[entry // scale % out_modulus for entry in row] for row in scaled]

    first = [row[:d] for row in E[:d]]
    second = [row[d:] for row in E[:d]]
    third = [row[:d] for row in E[d:]]
    fourth = [row[d:] for row in E[d:]]
    first_inverse = inverse(first, out_modulus)
    correction = matmul(matmul(third, first_inverse, out_modulus), second, out_modulus)
    residual = [
        [(fourth[i][j] - correction[i][j]) % out_modulus for j in range(d)]
        for i in range(d)
    ]
    assert all(entry % prime == 0 for row in residual for entry in row)
    effective = [[entry // prime % (prime ** (precision - 1)) for entry in row] for row in residual]
    return first, effective


def even_first_layer(d: int, prime: int):
    scaled, exponent, _ = scaled_second_darboux(2 * d, prime, 1)
    scale = prime**exponent
    assert all(entry % scale == 0 for row in scaled for entry in row)
    E = [[entry // scale % prime for entry in row] for row in scaled]
    return [row[:d] for row in E[:d]]


def odd_layers(d: int, prime: int, precision: int = 3):
    scaled, exponent, modulus = scaled_second_darboux(2 * d + 1, prime, precision)
    polar = [0, d, 2 * d]
    residual = [index for index in range(2 * d + 1) if index not in polar]
    first_schur = schur(scaled, polar, residual, modulus)
    scale = prime**exponent
    assert all(entry % scale == 0 for row in first_schur for entry in row)
    first_effective = [
        [entry // scale % (prime**precision) for entry in row] for row in first_schur
    ]

    half = d - 1
    second_schur = schur(
        first_effective,
        list(range(half)),
        list(range(half, 2 * half)),
        prime**precision,
    )
    assert all(entry % prime == 0 for row in second_schur for entry in row)
    second_effective = [
        [entry // prime % (prime ** (precision - 1)) for entry in row]
        for row in second_schur
    ]
    return first_effective, second_effective


def main() -> None:
    # The proposed all-d first-pivot statement already fails at d=2.
    first_2 = even_first_layer(2, 3)
    assert domain_rank(first_2, 3) < 2

    # The proposed all-d invertibility of Phi_d is false at the legal
    # primitive divisor (d,p)=(8,17).  Its corank is exactly one.
    first_8, effective_8 = even_layers(8, 17)
    assert domain_rank([[entry % 17 for entry in row] for row in first_8], 17) == 8
    reduced_8 = [[entry % 17 for entry in row] for row in effective_8]
    domain_8 = DomainMatrix.from_list(reduced_8, sp.GF(17))
    assert domain_8.rank() == 7
    right = [int(x) % 17 for x in domain_8.nullspace().to_Matrix().tolist()[0]]
    left = [
        int(x) % 17
        for x in domain_8.transpose().nullspace().to_Matrix().tolist()[0]
    ]
    next_scalar = sum(
        left[i] * effective_8[i][j] * right[j]
        for i in range(8)
        for j in range(8)
    ) % 17**2
    assert next_scalar % 17 == 0
    assert next_scalar // 17 % 17 == 11

    # Odd order: after the 3x3 polar pivot the constant layer always has a
    # forced half-rank in these samples, so a second Schur lift is essential.
    expected_second_ranks = {3: 0, 4: 3, 5: 4, 8: 7, 12: 10}
    primes = {3: 7, 4: 5, 5: 31, 8: 17, 12: 13}
    for d, expected_rank in expected_second_ranks.items():
        first, second = odd_layers(d, primes[d])
        prime = primes[d]
        half = d - 1
        assert all(
            (first[i][j] - first[i][j + half]) % prime == 0
            for i in range(2 * half)
            for j in range(half)
        )
        assert domain_rank([[x % prime for x in row] for row in first], prime) == d - 1
        assert domain_rank([[x % prime for x in row] for row in second], prime) == expected_rank

    # Both exceptional odd samples terminate one layer later.
    _, second_3 = odd_layers(3, 7)
    assert all(entry % 7 == 0 for row in second_3 for entry in row)
    third_3 = [[entry // 7 % 7 for entry in row] for row in second_3]
    assert third_3 == [[5, 3], [3, 3]]
    assert int(DomainMatrix.from_list(third_3, sp.GF(7)).det()) == 6

    _, second_12 = odd_layers(12, 13)
    reduced_12 = [[entry % 13 for entry in row] for row in second_12]
    domain_12 = DomainMatrix.from_list(reduced_12, sp.GF(13))
    right = [int(x) % 13 for x in domain_12.nullspace().to_Matrix().tolist()[0]]
    left = [
        int(x) % 13
        for x in domain_12.transpose().nullspace().to_Matrix().tolist()[0]
    ]
    next_scalar = sum(
        left[i] * second_12[i][j] * right[j]
        for i in range(11)
        for j in range(11)
    ) % 13**2
    assert next_scalar % 13 == 0
    assert next_scalar // 13 % 13 == 6

    # Bounded regression only: apart from d=8, these even second layers are
    # full rank.  This list is deliberately not presented as an all-d proof.
    for d, prime in ((3, 7), (4, 5), (5, 31), (7, 127), (9, 73), (10, 11), (12, 13)):
        first, effective = even_layers(d, prime, precision=2)
        assert domain_rank([[x % prime for x in row] for row in first], prime) == d
        assert domain_rank([[x % prime for x in row] for row in effective], prime) == d

    print(
        "A2 multilevel Darboux checks passed; Phi_8 is singular, "
        "finite exceptional lifts terminate, and all-order E remains open."
    )


if __name__ == "__main__":
    main()
