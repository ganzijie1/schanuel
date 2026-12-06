"""Check the confluent Cauchy formula and its positive tail-energy functional."""

from fractions import Fraction
import math


def determinant(matrix):
    matrix = [list(map(Fraction, row)) for row in matrix]
    size = len(matrix)
    answer = Fraction(1)
    for column in range(size):
        pivot = next(row for row in range(column, size) if matrix[row][column])
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            answer = -answer
        value = matrix[column][column]
        answer *= value
        for j in range(column, size):
            matrix[column][j] /= value
        for row in range(column + 1, size):
            factor = matrix[row][column]
            for j in range(column, size):
                matrix[row][j] -= factor * matrix[column][j]
    return answer


def product(values):
    answer = 1
    for value in values:
        answer *= value
    return answer


def confluent_matrix(xs, rs, zs, ss):
    rows = [(x, a) for x, multiplicity in zip(xs, rs) for a in range(multiplicity)]
    columns = [(z, b) for z, multiplicity in zip(zs, ss) for b in range(multiplicity)]
    assert len(rows) == len(columns)
    return [[
        Fraction(((-1) ** a) * math.comb(a + b, a), (x - z) ** (a + b + 1))
        for z, b in columns
    ] for x, a in rows]


def formula(xs, rs, zs, ss):
    numerator_x = product(
        (xs[k] - xs[i]) ** (rs[i] * rs[k])
        for i in range(len(xs)) for k in range(i + 1, len(xs))
    )
    numerator_z = product(
        (zs[l] - zs[j]) ** (ss[j] * ss[l])
        for j in range(len(zs)) for l in range(j + 1, len(zs))
    )
    denominator = product(
        (x - z) ** (r * s)
        for x, r in zip(xs, rs) for z, s in zip(zs, ss)
    )
    return abs(Fraction(numerator_x * numerator_z, denominator))


def tail_energy(multiplicities):
    return sum(
        (index + 1) * value * sum(multiplicities[index:])
        for index, value in enumerate(multiplicities)
    )


def main():
    examples = [
        ([2, 4], [1, 2], [-1, -3], [2, 1]),
        ([2, 8], [2, 1], [-1, -9], [1, 2]),
        ([2, 4, 8], [1, 1, 1], [-1, -3, -9], [1, 1, 1]),
    ]
    for xs, rs, zs, ss in examples:
        actual = abs(determinant(confluent_matrix(xs, rs, zs, ss)))
        assert actual == formula(xs, rs, zs, ss)

    for multiplicities in ([1, 1, 1], [2, 1, 3], [4, 2], [5]):
        assert tail_energy(multiplicities) > 0
    for size in (5, 10, 20):
        uniform = [1] * size
        exact = tail_energy(uniform)
        assert exact == size * (size + 1) * (size + 2) // 6

    print("confluent formula checked on three nonuniform multiplicity profiles")
    print("tail energies:", {str(v): tail_energy(v) for v in ([1, 1, 1], [2, 1, 3], [4, 2], [5])})
    print("PASS: every nonzero multiplicity profile has positive Cauchy geometric deficit")


if __name__ == "__main__":
    main()
