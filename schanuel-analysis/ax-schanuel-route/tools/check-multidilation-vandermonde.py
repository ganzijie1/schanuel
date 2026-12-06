"""Exact finite checks for the coordinatewise confluent determinant."""

from math import comb, factorial


def determinant_bareiss(matrix: list[list[int]]) -> int:
    a = [row[:] for row in matrix]
    n = len(a)
    sign = 1
    previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            for row in range(k + 1, n):
                if a[row][k] != 0:
                    a[k], a[row] = a[row], a[k]
                    sign = -sign
                    break
            else:
                return 0
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // previous
        previous = pivot
        for i in range(k + 1, n):
            a[i][k] = 0
    return sign * a[-1][-1]


def confluent_matrix(multiplicity: int, nodes: list[int]) -> list[list[int]]:
    size = multiplicity * len(nodes)
    return [
        [
            (k**order) * (node**k)
            for node in nodes
            for order in range(multiplicity)
        ]
        for k in range(size)
    ]


def determinant_formula(multiplicity: int, nodes: list[int]) -> int:
    value = 1
    exponent = multiplicity * (multiplicity - 1) // 2
    for node in nodes:
        value *= node**exponent
        for order in range(multiplicity):
            value *= factorial(order)
    for i, left in enumerate(nodes):
        for right in nodes[i + 1 :]:
            value *= (right - left) ** (multiplicity**2)
    return value


def divided_confluent_matrix(
    multiplicity: int, nodes: list[int]
) -> list[list[int]]:
    size = multiplicity * len(nodes)
    return [
        [
            comb(k, order) * (node**k)
            for node in nodes
            for order in range(multiplicity)
        ]
        for k in range(size)
    ]


def divided_determinant_formula(
    multiplicity: int, nodes: list[int]
) -> int:
    value = 1
    exponent = multiplicity * (multiplicity - 1) // 2
    for node in nodes:
        value *= node**exponent
    for i, left in enumerate(nodes):
        for right in nodes[i + 1 :]:
            value *= (right - left) ** (multiplicity**2)
    return value


def kronecker(left: list[list[int]], right: list[list[int]]) -> list[list[int]]:
    return [
        [entry * value for entry in left_row for value in right_row]
        for left_row in left
        for right_row in right
    ]


def main() -> None:
    for multiplicity in range(1, 4):
        for nodes in ([2], [2, 3], [2, 3, 5]):
            direct = determinant_bareiss(confluent_matrix(multiplicity, nodes))
            predicted = determinant_formula(multiplicity, nodes)
            assert direct == predicted != 0
            divided_direct = determinant_bareiss(
                divided_confluent_matrix(multiplicity, nodes)
            )
            divided_predicted = divided_determinant_formula(
                multiplicity, nodes
            )
            assert divided_direct == divided_predicted != 0
    for bound in range(1, 30):
        direct_sum = sum(nu * (bound - 1 - nu) for nu in range(bound - 1))
        assert direct_sum == bound * (bound - 1) * (bound - 2) // 6

    left = confluent_matrix(2, [1, 2])
    right = confluent_matrix(1, [1, 3])
    tensor = kronecker(left, right)
    assert determinant_bareiss(tensor) == (
        determinant_bareiss(left) ** len(right)
        * determinant_bareiss(right) ** len(left)
    )
    print("PASS: exact confluent Vandermonde determinant checks")
    print("PASS: divided-power normalization removes all factorial content")
    print("PASS: tensor determinant and metric exponent sum checks")


if __name__ == "__main__":
    main()