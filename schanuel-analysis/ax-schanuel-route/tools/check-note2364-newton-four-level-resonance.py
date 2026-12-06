"""Check the exact four-level Newton form of multiplication by XY-1."""

import sympy as sp


def newton_multiplication(nodes):
    size = len(nodes)
    matrix = sp.zeros(size)
    for i, node in enumerate(nodes):
        matrix[i, i] = node
        if i + 1 < size:
            matrix[i + 1, i] = 1
    return matrix


def newton_evaluation(nodes):
    size = len(nodes)
    matrix = sp.zeros(size)
    for row, node in enumerate(nodes):
        value = 1
        for column in range(size):
            matrix[row, column] = value
            value *= node - nodes[column]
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
        data[rank] = [entry * inverse % prime for entry in data[rank]]
        for row in range(matrix.rows):
            if row != rank and data[row][column]:
                factor = data[row][column]
                data[row] = [(a - factor * b) % prime for a, b in zip(data[row], data[rank])]
        rank += 1
    return rank


def expected_nullity(prime, left_nodes, right_nodes):
    from collections import Counter
    left = Counter(node % prime for node in left_nodes)
    right = Counter(node % prime for node in right_nodes)
    return sum(min(multiplicity, right.get(pow(root, -1, prime), 0))
               for root, multiplicity in left.items() if root)


def main():
    for base, size in ((2, 6), (3, 5)):
        nodes = [base**i for i in range(1, size + 1)]
        multiplication = newton_multiplication(nodes)
        evaluation = newton_evaluation(nodes)
        assert evaluation * multiplication == sp.diag(*nodes) * evaluation
        characteristic = multiplication.charpoly()
        assert sp.expand(characteristic.as_expr() - sp.prod(
            characteristic.gen - node for node in nodes
        )) == 0

    left_nodes = [2**i for i in range(1, 6)]
    right_nodes = [3**j for j in range(1, 9)]
    left = newton_multiplication(left_nodes)
    right = newton_multiplication(right_nodes)
    resonance = sp.kronecker_product(left, right) - sp.eye(len(left_nodes) * len(right_nodes))
    assert resonance.det() == sp.prod(x * y - 1 for x in left_nodes for y in right_nodes)

    # Audit the four coefficients of one interior Newton basis vector.
    i, j = 1, 2
    column = i * len(right_nodes) + j
    image = resonance[:, column]
    expected = {
        i * len(right_nodes) + j: left_nodes[i] * right_nodes[j] - 1,
        (i + 1) * len(right_nodes) + j: right_nodes[j],
        i * len(right_nodes) + (j + 1): left_nodes[i],
        (i + 1) * len(right_nodes) + (j + 1): 1,
    }
    assert {index: int(value) for index, value in enumerate(image) if value} == expected

    nullity = resonance.rows - rank_mod_prime(resonance, 7)
    assert nullity == expected_nullity(7, left_nodes, right_nodes) == 4

    print("Newton multiplication intertwines with diagonal node evaluation")
    print("interior XY-1 column coefficients:", expected)
    print("p=7 modular nullity:", nullity)
    print("PASS: one integral filtered operator contains vertex, two edges, and the unit mixed jet")


if __name__ == "__main__":
    main()
