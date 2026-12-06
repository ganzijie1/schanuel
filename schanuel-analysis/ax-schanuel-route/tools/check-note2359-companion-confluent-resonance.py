"""Check the universal companion-algebra realization of confluent resonances."""

from collections import Counter

import sympy as sp


def multiplication_matrix(values):
    x = sp.symbols("x")
    polynomial = sp.Poly(sp.prod(x - value for value in values), x)
    degree = len(values)
    low_coefficients = list(reversed(polynomial.all_coeffs()[1:]))
    matrix = sp.zeros(degree)
    for column in range(degree - 1):
        matrix[column + 1, column] = 1
    for row, coefficient in enumerate(low_coefficients):
        matrix[row, degree - 1] = -coefficient
    return matrix


def rank_mod_prime(matrix, prime):
    data = [[int(matrix[i, j]) % prime for j in range(matrix.cols)] for i in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((row for row in range(rank, matrix.rows) if data[row][column]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        inverse = pow(data[rank][column], -1, prime)
        data[rank] = [(entry * inverse) % prime for entry in data[rank]]
        for row in range(matrix.rows):
            if row != rank and data[row][column]:
                factor = data[row][column]
                data[row] = [(a - factor * b) % prime for a, b in zip(data[row], data[rank])]
        rank += 1
        if rank == matrix.rows:
            break
    return rank


def expected_nullity(prime, left_size, right_size):
    left = Counter(pow(2, m, prime) for m in range(1, left_size + 1))
    right = Counter(pow(3, n, prime) for n in range(1, right_size + 1))
    return sum(min(multiplicity, right.get(pow(root, -1, prime), 0))
               for root, multiplicity in left.items())


def audit(prime, left_size, right_size):
    left = multiplication_matrix([2**m for m in range(1, left_size + 1)])
    right = multiplication_matrix([3**n for n in range(1, right_size + 1)])
    resonance = sp.kronecker_product(left, right) - sp.eye(left_size * right_size)
    nullity = resonance.rows - rank_mod_prime(resonance, prime)
    expected = expected_nullity(prime, left_size, right_size)
    assert nullity == expected
    return prime, left_size, right_size, nullity


def main():
    # Characteristic-zero determinant is the full resonance product.
    left = multiplication_matrix([2, 4, 8])
    right = multiplication_matrix([3, 9, 27])
    resonance = sp.kronecker_product(left, right) - sp.eye(9)
    expected_determinant = sp.prod(2**m * 3**n - 1 for m in range(1, 4) for n in range(1, 4))
    assert resonance.det() == expected_determinant

    records = [audit(7, 5, 8), audit(11, 12, 6)]
    print("det(X tensor Y-I) equals the full product of resonance weights")
    print("p, number of 2-nodes, number of 3-nodes, mod-p nullity")
    for record in records:
        print(*record)
    print("PASS: companion lattices automatically turn modular node collisions into mixed jets")


if __name__ == "__main__":
    main()
