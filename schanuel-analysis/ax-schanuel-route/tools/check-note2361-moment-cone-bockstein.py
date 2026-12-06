"""Audit the first Bockstein lift in the companion/moment saddle cone."""

import sympy as sp


def difference(size):
    matrix = sp.zeros(size, size + 1)
    for i in range(size):
        matrix[i, i] = -1
        matrix[i, i + 1] = 1
    return matrix


def vandermonde(values):
    return sp.Matrix([[value**degree for degree in range(len(values))] for value in values])


def vp(integer, prime):
    integer = abs(int(integer))
    result = 0
    while integer and integer % prime == 0:
        integer //= prime
        result += 1
    return result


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


def main():
    size = 3
    delta = difference(size)
    mixed = sp.kronecker_product(delta, delta)
    values_two = [2**i for i in range(1, size + 2)]
    values_three = [3**j for j in range(1, size + 2)]
    evaluation = sp.kronecker_product(vandermonde(values_two), vandermonde(values_three))
    weights = [left * right - 1 for left in values_two for right in values_three]
    diagonal = sp.diag(*weights)
    zero = sp.zeros(size**2)

    node_cone = diagonal.row_join(mixed.T).col_join(mixed.row_join(zero))
    hermite = mixed * evaluation
    moment_cone = (evaluation.T * diagonal * evaluation).row_join(hermite.T).col_join(
        hermite.row_join(zero)
    )

    assert moment_cone.det(method="domain-ge") == evaluation.det() ** 2 * node_cone.det(method="domain-ge")

    records = []
    for prime in (7, 13):
        evaluation_depth = vp(evaluation.det(), prime)
        boundary_depth = vp(node_cone.det(), prime)
        total_depth = vp(moment_cone.det(), prime)
        evaluation_nullity = evaluation.rows - rank_mod_prime(evaluation, prime)
        moment_nullity = moment_cone.rows - rank_mod_prime(moment_cone, prime)
        assert (evaluation_depth, boundary_depth, total_depth) == (4, 1, 9)
        assert (evaluation_nullity, moment_nullity) == (4, 8)
        records.append((prime, evaluation_depth, boundary_depth, total_depth,
                        evaluation_nullity, moment_nullity))

    print("p, v_p(det V), boundary depth, moment depth, nullity(V), nullity(moment)")
    for record in records:
        print(*record)
    print("PASS: one collision invariant is promoted from p to p^2 inside the moment cone")


if __name__ == "__main__":
    main()
